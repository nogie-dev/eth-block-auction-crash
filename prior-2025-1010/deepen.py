"""Run after reproduce.py. python3 deepen.py [cache_dir]. Python 3.12, DuckDB CLI.
Blockscout rate limits apply. Cached files are only reused if present.
"""
import collections,csv,json,sys,subprocess,zipfile,statistics as st,datetime as dt,time,io
from pathlib import Path
from decimal import Decimal
root=Path(sys.argv[1] if len(sys.argv)>1 else 'cache').resolve()
def read(name,url):
    f=root/name
    if not f.exists():
        b=subprocess.check_output(['curl','-fsSL','--retry','2',url])
        if name.endswith('zip'): assert zipfile.is_zipfile(io.BytesIO(b))
        else:
            d=json.loads(b)
            if d.get('status')=='0' or 'message' in d and 'result' not in d:raise ValueError(d.get('message'))
        f.write_bytes(b)
        time.sleep(1)
    return f
def data(name,path):
    return json.loads(read(name,'https://eth.blockscout.com/api'+path).read_bytes())
def save(name,cols,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f);w.writerow(cols.split());w.writerows(rows)
def iso(t):return dt.datetime.fromtimestamp(t,dt.timezone.utc).strftime('%H:%M:%S')
def eth(wei):return Decimal(wei)/10**18
n=23549975
a,b=23549919,23550018
blocks={int(x['block']):x for x in csv.DictReader(open('blocks.csv')) if a<=int(x['block'])<=b}
assert len(blocks)==100
base='/v2/blocks/'+str(n)
block=data('block',base)
assert block['hash']==blocks[n]['hash']
fee=block['miner']['hash'].lower()
ts=data('txs',base+'/transactions')
t2=data('tx2',base+'/transactions?index=49&block_number=23549975')
assert not t2.get('next_page_params')
tx=sorted(ts['items']+t2['items'],key=lambda t:t['position'])
assert [t['position'] for t in tx]==list(range(72)) and len(tx)==block['transactions_count']
assert all(t['block_number']==n for t in tx)
it=data('intapi',f'?module=account&action=txlistinternal&startblock={n}&endblock={n}&sort=asc')['result']
assert len(it)==block['internal_transactions_count']==len({(i['transactionHash'],i['index']) for i in it})
fi=collections.Counter()
for i in it:
    if i['to']==fee and i['isError']=='0':fi[i['transactionHash']]+=int(i['value'])
assert set(fi)<={t['hash'] for t in tx if t['status']=='ok'}
A='0x87870bca3f3fd6335c3f4ce8392d69350b4fa4e2'
C={'0x3afdc9bca9213a35503b077a6072f3d0d5ab0840','0xc3d688b66703497daa19211eedff47f25384cdc3'}
LINK='514910771af9ca656af840dff83e8264ecf986ca'
events={'av':'0xe413a321e8681d831f4dbccbca790d2952b56f977908e45be37335533e005286',
        'AbsorbDebt':'0x1547a878dc89ad3c367b6338b4be6a65a5dd74fb77ae044da1e8747ef1f4f62f',
        'BuyCollateral':'0xf891b2a411b0e66a5f0a6ff1368670fefa287a13f541eb633a386a1a9cc7046b'}
byblock=collections.defaultdict(set);flags=collections.defaultdict(set);num=collections.Counter()
for k,topic in events.items():
    logs=data(k+'100',f'?module=logs&action=getLogs&fromBlock={a}&toBlock={b}&topic0={topic}&page=1&offset=1000')['result']
    assert len(logs)<1000
    for l in logs:
        h=l['transactionHash'];idx=int(l['blockNumber'],16)
        assert l['topics'][0]==topic and idx in blocks
        if l['address'] not in ({A} if k=='av' else C):continue
        if idx==n:assert h in {x['hash'] for x in tx}
        num[idx,k]+=1
        byblock[idx].add(h);flags[h].add('AaveV3' if k=='av' else k)
        if k in ('av','BuyCollateral') and l['topics'][1 if k=='av' else 2].endswith(LINK):
            flags[h].add('LINK')
strict={'AaveV3','AbsorbDebt'}
rows=[]
for i,r in blocks.items():
    group=byblock[i]
    rows.append([i,r['utc'],r['bid_eth'],num[i,'av'],num[i,'AbsorbDebt'],num[i,'BuyCollateral'],
                 sum(bool(flags[h]&strict) for h in group),sum('LINK'in flags[h] for h in group)])
save('cohort100','block utc bid_eth aave_events absorb_events buy_events liquidation_tx link_tx',rows)
print('events',rows[n-a], 'max LINK tx', max(x[-1]for x in rows))
for group in [rows,[r for r in rows if r[0]!=n],sorted([r for r in rows if r[2]],key=lambda x:-float(x[2]))[:10]]:
    print(len(group),'LINK blocks',sum(r[-1]>0 for r in group),'LINK tx',sum(r[-1] for r in group),'liquidation tx',sum(r[-2]for r in group))
priority=sum(int(t['gas_used'])*(int(t['gas_price'])-int(block['base_fee_per_gas'])) for t in tx)
assert priority==int(block['priority_fee'])
assert not any(t['to']['hash'].lower()==fee and int(t['value']) for t in tx)
assert not any(i['from']==fee and int(i['value']) for i in it)
assert [t['position'] for t in tx if t['from']['hash'].lower()==fee]==[71]
payout=tx[-1];assert payout['status']=='ok'
dest=payout['to']['hash'].lower()
relay_rows=subprocess.check_output(['duckdb','-csv','-noheader','-c',f"""select distinct lower(proposer_fee_recipient::varchar),hex(value) from 'mev_relay_proposer_payload_delivered.parquet' where slot=12775605 and block_hash='{block["hash"]}'"""],text=True,cwd=root)
receivers={(addr,int.from_bytes(bytes.fromhex(w),'little')) for addr,w in csv.reader(io.StringIO(relay_rows)) if int(w,16)}
assert len(receivers)==1
recipient,amount=receivers.pop()
assert int(payout['value'])==amount==sum(int(i['value']) for i in it if i['from']==dest and i['to']==recipient and i['transactionHash']==payout['hash'] and i['isError']=='0')
print('forwarded',recipient,eth(amount),'tips',eth(priority),'gas',eth(int(payout['gas_used'])*int(payout['gas_price'])))
save('payments72','index tx_hash entry_contract status direct_to_fee_recipient_ETH event_tags',
     [[t['position'],t['hash'],t['to']['hash'],t['status'],eth(fi[t['hash']]),'+'.join(sorted(flags[t['hash']]))]for t in tx])
for label,cond in [('all',lambda s:True),('strict',lambda s:s&strict),('LINK',lambda s:'LINK'in s),('LINK strict',lambda s:'LINK'in s and s&strict),('any',lambda s:bool(s))]:
    g=[h for h in fi if cond(flags[h])]
    val=sum(fi[h]for h in g)
    print(label,len(g),eth(val),100*val/sum(fi.values()))
t0=int(blocks[a]['unix'])-11
prices={}
for symbol in ['BTC','ETH','LINK']:
    f=symbol+'USDT-1s-2025-10-10.zip'
    z=zipfile.ZipFile(read(symbol+'1s.zip',f'https://data.binance.vision/data/spot/daily/klines/{symbol}USDT/1s/{f}'))
    o={int(r[0])//10**6:tuple(map(float,r[1:5]))for r in csv.reader(z.read(z.namelist()[0]).decode().splitlines())}
    assert len(o)==86400
    low,t=min((p[2],t)for t,p in o.items())
    print(symbol,low,iso(t),o[t0][0],o[t0+683])
    prices[symbol]=o
save('prices1s','utc unix '+' '.join(s+'_'+p for s in prices for p in ('open','high','low','close')),
     [[iso(t),t,*[v for series in prices.values()for v in series[t]]]for t in range(t0,t0+1200)])
