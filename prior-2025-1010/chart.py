"""macOS, Pillow, Python 3. Run after reproduce.py --bids."""
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import csv,math,statistics as st
S=2
fg='#15283D'; dim='#415870'; gray='#DDE5EA'; teal='#007663'; blue='#214FA7'; orange='#BB4408'
@lru_cache(None)
def font(sz,b):
 return ImageFont.truetype('/System/Library/Fonts/AppleSDGothicNeo.ttc',sz*S,index=1 if b else 0)
def text(x,y,t,sz=24,c=fg,b=0,k='lm'):
 d.text((x*S,y*S),t,font=font(sz,b),fill=c,anchor=k)
def line(pts,c=gray,w=1):d.line([(x*S,y*S) for x,y in pts],c,w*S,joint='curve')
def dot(x,y,r,c):
 d.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),c)
def page(title,sub):
 global im,d
 im=Image.new('RGB',(1440*S,1000*S),'white');d=ImageDraw.Draw(im)
 text(64,63,title,44,fg,1);text(65,119,sub,26,dim)
def done(name):
 im.resize((1440,1000),Image.Resampling.LANCZOS).save(name+'.png')
def read(f):
 with open(f+'.csv') as stream:return list(csv.DictReader(stream))
page('비트코인과 이더리움이 저점을 찍을 때 블록 입찰가는 급등했다','2025년 10월 10일 UTC    /    한국 시간은 10월 11일 오전 6시부터 6시 40분까지')
t0=1760130000
m=[r for r in read('prices') if 0<=int(r['unix'])-t0<2400]
v=[(int(r['unix'])-t0,float(r['bid_eth'])) for r in read('blocks') if 0<=int(r['unix'])-t0<2400 and r['bid_eth']]
X=lambda minute:144+minute*30.5
for a,y in [(10,440),(20,440)]:
 d.rectangle((X(a)*S,213*S,X(a+10)*S,818*S),fill=('#FFF3EB' if a==10 else '#E7F6F2'))
for a,t in enumerate(['직전 10분','급락 구간','저점 포함 · 반등','이후 10분']):
 text(X(5+10*a),187,t,25,[dim,orange,teal,dim][a],1,'mm')
for z in [0,-4,-8,-12]:
 y=245-z*15
 line([(144,y),(1364,y)]);text(124,y,f'{z}%',21,dim,0,'rm')
for key,c in [('btc',blue),('eth',orange)]:
 ref=float(m[0][key+'_open'])
 line([(X(0),245)]+[(X(i+1),245-1500*(float(r[key+'_close'])/ref-1)) for i,r in enumerate(m)],c,4)
text(145,470,'현물 가격 변동률    21:00 시가 기준',22,dim)
text(984,470,'●  BTC/USDT',22,blue,1);text(1185,470,'●  ETH/USDT',22,orange,1)
Y=lambda a:811-50*(math.log10(a)+2)
for a in [.01,.1,1,10,100]:
 y=Y(a);line([(144,y),(1364,y)]);text(124,y,str(a),21,dim,0,'rm')
for t,a in v:dot(X(t/60),Y(a),4,'#86A3B8')
for i in range(4):
 a=st.median(z for t,z in v if 600*i<=t<600*(i+1))
 line([(X(i*10),Y(a)),(X(i*10+10),Y(a))],teal,4)
 text(X(5+i*10),520,f'{a:.3f} ETH',25,teal,1,'mm')
for i in range(0,41,5):text(X(i),849,f'21:{i:02}',21,dim,0,'mm')
text(65,900,'●  정규 블록과 일치하는 릴레이 입찰가 (ETH, 로그 축)',23,dim)
text(842,900,'━  10분 구간별 중앙값',23,teal,1)
text(65,956,'자료   Binance 현물 1분봉 · ethPandaOps Xatu     |     입찰가는 양수만 집계했다. 점의 시각은 슬롯 시작 기준이다.',21,dim)
done('market')
page('채택 블록의 입찰 기록보다 50ms 뒤, 더 높은 입찰이 들어왔다','이더리움 블록 #23,549,975    /    슬롯 12,775,605    /    Xatu가 수집한 Flashbots 릴레이 기록')
a=[(int(r['slot_offset_ms']),float(r['bid_eth'])) for r in read('flashbots-12775605')]
X=lambda ms:125+(ms+3000)*.245
Y=lambda v:790-v*1.19
for p in range(0,501,100):
 line([(125,Y(p)),(1350,Y(p))]);text(104,Y(p),str(p),21,dim,0,'rm')
text(68,160,'ETH',20,dim)
line([(X(0),184),(X(0),790)],dim,2)
for i in range(-3000,2001,1000):
 text(X(i),824,'슬롯 시작' if i==0 else f'{i/1000:+.0f}초',23,dim,0,'mm')
mx=0;pts=[]
for t,v in a:
 if t>=-3000:
  dot(X(t),Y(v),4,'#A3B7C8')
  pts.append((X(t),Y(mx)))
 mx=max(v,mx)
 if t>=-3000:pts.append((X(t),Y(mx)))
line(pts,blue,3)
for t,v,c,ex,ey,tx,ty,s in [(916,411.53,teal,960,186,940,177,'+916ms   채택 411.53 ETH'),(966,423.21,orange,1198,415,1000,451,'+966ms   423.21 ETH')]:
 x,y=X(t),Y(v)
 line([(x,y),(ex,ey)],c,2);dot(x,y,8,'white');dot(x,y,6,c)
 text(tx,ty,s,24,c,1,'rm' if c==teal else 'lm')
text(191,291,'슬롯 시작 2초 전',23,dim);text(191,329,'누적 최고 13.20 ETH',27,blue,1)
text(66,887,'●  개별 입찰',24,dim);text(300,887,'━  해당 시각까지 기록된 최고 입찰가',24,blue,1)
text(65,945,'시각은 2025년 10월 10일 21:21:23 UTC 기준이다. 릴레이 기록만으로 제안자의 선택 시각이나 선택 가능했던 입찰은 알 수 없다.',21,dim)
done('auction')
