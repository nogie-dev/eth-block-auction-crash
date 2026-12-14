"""Run after deepen.py. macOS, Pillow."""
from PIL import Image, ImageDraw, ImageFont
from functools import lru_cache
import csv
def read(n):return list(csv.DictReader(open(n+'.csv')))
p=read('prices1s'); data=read('payments72')
navy='#102b45';muted='#415d70';gray='#dce5ed';teal='#007464';blue='#2657bc';orange='#b34713'
im=Image.new('RGB',(2880,2050),'white')
d=ImageDraw.Draw(im)
@lru_cache(None)
def font(s,b):return ImageFont.truetype('/System/Library/Fonts/AppleSDGothicNeo.ttc',s*2,index=b)
def txt(x,y,t,s=23,c=navy,k='lm',b=0):d.text((x*2,y*2),t,font=font(s,b),fill=c,anchor=k)
def line(pts,c=gray,w=1):d.line([(x*2,y*2)for x,y in pts],fill=c,width=2*w,joint='curve')
def box(x,y,x2,y2,c):d.rectangle((x*2,y*2,x2*2,y2*2),fill=c)
txt(65,66,'411.53 ETH 블록에서 눈에 띈 담보 자산은 LINK였다',44,b=1)
txt(65,119,'2025년 10월 10일  ·  이더리움 블록 #23,549,975  ·  바이낸스 현물 USDT 거래쌍',25,muted)
txt(65,186,'①   21시 10분 시가 대비 가격 변화',27,b=1)
X=lambda t:159+1206*t/1200
Y=lambda v:261-450*v
for v in [0,-.2,-.4,-.6]:
 line([(159,Y(v)),(1365,Y(v))])
 txt(135,Y(v),f'{round(v*100)}%',22,muted,'rm')
for j,(s,c) in enumerate([('BTC',blue),('ETH',teal),('LINK',orange)]):
 txt(990+j*130,186,'●  '+s,22,c,b=1)
 v=float(p[0][s+'_open'])
 line([(X(i+.5),Y(float(r[s+'_low'])/v-1))for i,r in enumerate(p)],c,2)
for i in range(0,21,5):txt(X(i*60),566,f'21:{10+i:02}',21,muted,'mm')
line([(X(683),244),(X(683),538)],navy,2)
txt(X(683)-12,226,'슬롯 시작 21:21:23 UTC',21,navy,'rm',1)
line([(X(692),526),(912,533),(952,533)],orange,2)
txt(966,533,'LINK 저점 21:21:32',22,orange)
txt(65,640,'②   블록 수수료 수취 주소로 직접 들어온 483.59 ETH의 구성',27,b=1)
def group(t):
 tags=t['event_tags']
 if 'LINK' in tags:return 0
 if 'AaveV3' in tags or 'AbsorbDebt' in tags:return 1
 return 2
groups=[[float(t['direct_to_fee_recipient_ETH'])for t in data if group(t)==i and float(t['direct_to_fee_recipient_ETH'])>0] for i in range(3)]
x=74
for k,g in enumerate(groups):
 color=[orange,teal,muted][k]
 v=sum(g);fraction=v/sum(map(sum,groups))
 end=x+1292*fraction
 box(x,694,end-3,767,color)
 txt((x+end)/2,732,f'{100*fraction:.1f}%',27,'white','mm',1)
 xx=[75,567,1033][k]
 txt(xx,815,['LINK 담보 청산·매입','그 외 청산 이벤트','나머지 직접 입금'][k],23,color,b=1)
 txt(xx,860,f'{len(g)}건   {v:,.2f} ETH',28,navy,b=1)
 x=end
line([(65,903),(1375,903)])
txt(65,938,'위 그래프는 거래쌍별 1초봉 저가를 표시했다. 아래는 Aave V3 Ethereum Core와 Compound III USDC·USDT 시장 기준이다.',21,muted)
txt(65,977,'직접 입금 합계에는 우선순위 수수료를 제외했다. 411.53 ETH는 제안자 측 지급액이다.     자료   Binance · Blockscout · Xatu',21,muted)
im.resize((1440,1025),Image.Resampling.LANCZOS).save('link.png')
