"""Python 3.12, DuckDB CLI. python3 reproduce.py [cache_dir] [--bids]
UTC timestamps. Run in the desired output folder. Uses public daily files only.
"""
import csv, datetime as dt, io, sys, subprocess, zipfile, statistics as st
from pathlib import Path
from collections import defaultdict
import argparse
p=argparse.ArgumentParser()
p.add_argument('cache',nargs='?',default='cache')
p.add_argument('--bids', action='store_true')
args=p.parse_args()
root=Path(args.cache).resolve()
root.mkdir(parents=True,exist_ok=True)
xatu='https://data.ethpandaops.io/xatu/mainnet/databases/default/'
def get(url,name):
    f=root/name
    if not f.exists():
        subprocess.run(['curl','-fsSL','--retry','3',url,'-o',str(f)+'.part'],check=True)
        Path(str(f)+'.part').replace(f)
    return f
def db(sql):
    return csv.reader(io.StringIO(subprocess.check_output(['duckdb','-csv','-noheader','-c',sql],cwd=root,text=True)))
def iso(t):
    return dt.datetime.fromtimestamp(t,dt.timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
def eth(h):
    return int.from_bytes(bytes.fromhex(h),'little')/1e18
def save(file,cols,rows):
    with open(file,'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(cols.split())
        w.writerows(rows)
def prices(day,s):
    name=f'{s}USDT-1m-2025-10-{day:02d}'
    if not (root/(name+'.csv')).exists():
        z=get(f'https://data.binance.vision/data/spot/daily/klines/{s}USDT/1m/{name}.zip',name+'.zip')
        (root/(name+'.csv')).write_bytes(zipfile.ZipFile(z).read(name+'.csv'))
    with open(root/(name+'.csv')) as f:
        a={int(r[0])//1000000:tuple(map(float,r[1:5])) for r in csv.reader(f)}
    assert len(a)==1440
    return a
records,mins=[],[]
base=1760131200 # 2025-10-10 21:20 UTC
for day in (3,10,17):
    prefix='' if day==10 else f'{day:02d}-'
    for table in ['canonical_beacon_block','mev_relay_proposer_payload_delivered']:
        get(f'{xatu}{table}/2025/10/{day}.parquet',prefix+table+'.parquet')
    series=[prices(day,s) for s in ['BTC','ETH']]
    rows=db(f"""select distinct c.slot_start_date_time,c.slot,c.execution_payload_block_number,c.execution_payload_block_hash,hex(d.value)
    from '{prefix}canonical_beacon_block.parquet' c
    left join '{prefix}mev_relay_proposer_payload_delivered.parquet' d
      on c.slot=d.slot and c.execution_payload_block_hash=d.block_hash
    order by 1""")
    blocks=defaultdict(set)
    for t,s,n,h,v in rows:
        vs=blocks[int(t),int(s),int(n),h]
        if v and v!='NULL' and eth(v)>0: vs.add(eth(v))
    m=defaultdict(list)
    for (t,s,n,h),vs in blocks.items():
        v=next(iter(vs)) if len(vs)==1 else None
        m[t//60*60].append(v)
        records.append([iso(t),t,s,n,h,v,len(vs)])
    print(day,'conflicts',sum(len(x)>1 for x in blocks.values()))
    for t in sorted(series[0]):
        val=[v for v in m[t] if v]
        mins.append([iso(t),t,*series[0][t],*series[1][t],len(m[t]),len(val),st.median(val) if val else None])
    t0=base+(day-10)*86400
    for l,r in [(-40,-10),(-30,-10),(-20,-10),(-10,0),(0,10),(10,20),(20,30)]:
        a,b=t0+60*l,t0+60*r
        vs=[x[5] for x in records if a<=x[1]<b]
        val=[v for v in vs if v]
        print(iso(a),len(vs),len(val), 'med/max/sum',*(round(y,5) for y in [st.median(val),max(val),sum(val)]),'returns',*[round(100*(q[b-60][3]/q[a][0]-1),3) for q in series])
save('blocks.csv','utc unix slot block hash bid_eth positive_distinct_values',records)
save('prices.csv','utc unix btc_open btc_high btc_low btc_close eth_open eth_high eth_low eth_close canonical_n matched_n median_eth',mins)
if args.bids:
    src=xatu+'mev_relay_bid_trace/2025/10/10.parquet'
    if not (root/'one.parquet').exists():
        list(db(f"""set threads=4; copy (select distinct slot,slot_start_date_time as sec,relay_name, builder_pubkey,parent_hash,block_hash,timestamp_ms,hex(value) as bid from read_parquet('{src}') where slot_start_date_time=1760131283) to 'one.tmp.parquet' (format parquet);"""))
        (root/'one.tmp.parquet').replace(root/'one.parquet')
    detail=list(db("""select distinct b.timestamp_ms-1760131283000,b.bid,b.builder_pubkey,b.block_hash,
    b.block_hash=c.execution_payload_block_hash as canonical
    from 'one.parquet' b join 'canonical_beacon_block.parquet' c on b.slot=c.slot and b.parent_hash=c.execution_payload_parent_hash
    where b.relay_name='Flashbots' and b.slot=12775605 order by 1,2"""))
    detail=[[int(t),eth(v),builder,h,match] for t,v,builder,h,match in detail]
    save('flashbots-12775605.csv','slot_offset_ms bid_eth builder_pubkey block_hash canonical',detail)
    print('Flashbots',len(detail),len(set(x[3] for x in detail)),len(set(x[2] for x in detail)))
    print('canonical',[(r[0],r[1]) for r in detail if r[-1]=='true'])
    print('peak',max(detail,key=lambda r:r[1])[:2])
    for offset in [-2000,-1000,0,916,966]:
        print(offset,max(x[1] for x in detail if x[0]<=offset))
def window(day,offset,minutes=10):
    t=base+(day-10)*86400+offset*60
    prices=[r[5] for r in records if t<=r[1]<t+60*minutes]
    bids=[v for v in prices if v]
    return [iso(t),minutes,len(prices),len(bids),st.median(bids),max(bids),sum(bids)]
save('windows.csv','start_utc minutes canonical_n matched_n median_eth max_eth sum_eth',
     [window(d,-n//2,n) for d in (3,10,17) for n in (10,20)]+
     [window(10,offset) for offset in (-20,-11,-10,-9,-1,0,1,10)])
