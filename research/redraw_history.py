"""从底稿坐标重绘图 03、05、07、08、10、11、12、24 的网页片段。

在项目根目录执行 python research/redraw_history.py <新目录>，依赖 NumPy、Pillow。
目录中生成的片段供 index.html 使用，样式来自 assets/figures.css。
横轴由原图绘图区的相对位置确定，纵轴由网格间距和刻度值标定。
只将线条中心映射成趋势。虚线、遮挡和重叠部分按相邻点近似处理。
图例、期末值、买卖日期和有标注的峰值沿用图中数字。图 11 按年度读点。
该方法得不到原始逐日行情，请勿用来回算交易收益、回撤或交易信号。
"""
from pathlib import Path
import argparse
from functools import lru_cache
import numpy as np
from PIL import Image
from html import escape
base=Path(__file__).resolve().parent
src=base/'figures'
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('output',type=Path,help='用于保存八个 HTML 片段的新目录')
dest=parser.parse_args().output
dest.mkdir(parents=True,exist_ok=False)
B='#155ec4'; T='#078681'; A='#bb6c19'; P='#7554b7'; G='#617f9b'; N='#102e55'; R='#c44d42'
@lru_cache(None)
def arr(n):return np.asarray(Image.open(src/f'fig-{n:02}.png').convert('RGB'))
def get(n,x,x2,y,y2,color,yzero,scale,start=None,end=None,remove=(),guide=None,same=None,zero=0):
 b=np.all(arr(n)[y:y2,x:x2+1]==list(bytes.fromhex(color)),axis=2)
 for a,c,d,e in remove:b[max(0,d-y):e-y,max(0,a-x):c-x]=False
 if guide is not None:
  g=np.interp(np.arange(x,x2+1),*zip(*guide))
  b[abs(np.arange(y,y2)[:,None]-g)>8]=False
 m=np.array([(yzero-np.median(np.flatnonzero(col))-y)/scale+zero if col.any() else np.nan for col in b.T])
 print(n,color,'found',np.isfinite(m).sum(),'/',len(m),np.round([np.nanmin(m),np.nanmax(m)],2), 'edges',np.flatnonzero(np.isfinite(m))[[0,-1]])
 if start!=None:m[0]=start
 if end!=None:m[-1]=end
 h=np.flatnonzero(np.isfinite(m));v=np.arange(len(m))
 # Where lines coincide, interpolate the difference from the visible series.
 if same is not None:return same+np.interp(v,h,m[h]-same[h])
 return np.interp(v,h,m[h])
def f(x):return ('%.1f'%x).removesuffix('.0')
def line(x,y,u,v,c='#dce6f0',w=1,d=''):
 return f'<path d="M{f(x)} {f(y)}L{f(u)} {f(v)}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{d or "none"}" fill="none"/>'
def text(x,y,s,c='#506a89',size=14,anchor='middle',weight='400',stroke=''):
 return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" fill="{c}" text-anchor="{anchor}" font-weight="{weight}" {stroke}>{escape(str(s))}</text>'
def box(x,y,w,h,c):
 return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{c}"/>'
def tag(s):return '<p class="fignote">'+s+'</p>'
def keys(*data):
 return '<div class="keys">'+''.join(f'<span style="--series:{c}"><i class="{kind}"></i>{s}</span>' for c,s,kind in data)+'</div>'
def svg(s,h,name,kind='history'):
 return f'<div class="chartwrap {kind}" tabindex="0" role="region" aria-label="{name}"><svg viewBox="0 0 780 {h}" role="img" aria-label="{name}" xmlns="http://www.w3.org/2000/svg">{s}</svg></div>'
def write(n,s,note='曲线据原图坐标近似还原，标注数值沿用原图。'):
 (dest/f'{n:02}.html').write_text(s+f'<p class="method">{note}</p>',encoding='utf8')
class Ax:
 def __init__(self,y,h,lo,hi,ticks,years=None,suff='',x=56,r=760,bands=()):
  self.x=x;self.y=y;self.w=r-x;self.h=h;self.lo=lo;self.hi=hi;self.s=''
  for l,u,c in bands:self.s+=box(self.X(l),y,(u-l)*self.w,h,c)
  for k in ticks:
   self.s+=line(x,self.Y(k),r,self.Y(k),'#9db0c5' if k==0 else '#dbe5f0')
   self.s+=text(x-9,self.Y(k)+5,f(k).replace('-','−')+suff,anchor='end')
  for j,(k,label) in enumerate(years or []):self.s+=text(self.X(k),y+h+22,label,stroke='class="xtick'+(' less' if j%2 else '')+'"')
 def X(self,k):return self.x+self.w*k
 def Y(self,v):return self.y+self.h*(self.hi-v)/(self.hi-self.lo)
 def plot(self,m,c,w=2,d='',l=0,r=1,fill=False,markers=False):
  xx=self.X(np.linspace(l,r,len(m)));yy=self.Y(np.clip(np.array(m),self.lo,self.hi))
  # Retain every turning point outside a sub-pixel tolerance.
  keep=np.ones(len(m),bool)
  if len(m)>100:
   keep[1:-1]=False
   queue=[(0,len(m)-1)]
   while queue:
    i,j=queue.pop()
    if i+1>=j:continue
    dist=abs(yy[i+1:j]-(yy[i]+(yy[j]-yy[i])*(xx[i+1:j]-xx[i])/(xx[j]-xx[i])))
    a=dist.argmax()
    if dist[a]>.36:
     a+=i+1;keep[a]=True;queue.extend([(i,a),(a,j)])
  path='M'+' '.join(f'{f(a)} {f(b)}' for a,b in zip(xx[keep],yy[keep]))
  if fill:self.s+=f'<path d="{path}V{f(self.Y(0))}H{f(xx[0])}Z" fill="{c}" fill-opacity=".12"/>'
  self.s+=f'<path d="{path}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none" stroke-dasharray="{d or "none"}"/>'
  if markers:
   for a,b in zip(xx,yy):self.s+=f'<circle cx="{f(a)}" cy="{f(b)}" r="{markers}" fill="{c}"/>'
 def tri(self,k,v,color=R,s=1):
  a,b=self.X(k),self.Y(v)
  self.s+=f'<path d="M{f(a)} {f(b)}l-5 {-9*s}h10Z" stroke="white" stroke-width=".9" fill="{color}"/>'
def label(s):return '<h5>'+s+'</h5>'
# get 按图中 RGB 值识别各条线，去除图例文字所在的范围。
# yzero 是基准水平线所在的像素行，scale 是每个单位对应的像素数。
# 坐标区间仅适用于本仓库留存的原图尺寸。
def three():
 ax=Ax(12,268,0,6,range(7),[(.056+.1*i,str(2008+2*i)) for i in range(10)])
 legend=[]
 for c,color,end,name in [('086c70',B,5,'中美大盘股 · 年化 8.37%'),('a85526',A,4.70,'中美 60/40 · 年化 8.04%'),('6158a6',P,3.56,'中美永久组合 · 年化 6.56%')]:
  v=get(3,108,1318,195,675,c,673,77.65,1,end)
  ax.plot(v,color,2.25);legend.append((color,f'{name} · <b>{end:.2f} 倍</b>',''))
 s=tag('2006.11.17 至 2026.11.19　｜　人民币名义总回报，起始净值 1.00')+keys(*legend)+svg(ax.s,312,'三种中美资产组合的净值')+tag('年化收益按起讫净值与实际持有天数复合计算。')
 for n in (3,24):write(n,s)
def five():
 s=tag('2021.07.05 — 2026.12.07　｜　每个账户初始 300 万元，人民币计价，无提款')+keys((B,'PB + 159650',''),(N,'PB + 0–1 年国债','dash'),(A,'股票买入持有',''),(T,'买入成交','up'),(R,'清仓成交','down'))+keys(('#fff','未持股','block'),('#f0f6ff','第一档　1/3','block'),('#dfeeff','第二档　2/3','block'),('#c1dcf8','第三档　满仓','block'))
 for i,(title,dates,xs,end) in enumerate([('创业板指','2022.05.05　/　2023.06.01　/　2023.09.01　　清仓　2026.07.01',[364,619,679,1351],.63),('科创50','2022.06.01　/　2022.09.01　/　2022.10.10　　清仓　2026.07.01',[382,441,467,1351],1.27),('双创50','2024.04.01　/　2024.05.06　/　2024.06.03　　清仓　2025.10.09',[817,840,858,1178],4.81)]):
  Y=432*i
  v=get(5,166,1453,476+Y,745+Y,'087564',744+Y,.366,300)
  et=get(5,166,1453,476+Y,745+Y,'a55c2b',744+Y,.366,300)
  diff=get(5,1603,2298,476+Y,745+Y,'087564',660+Y,30.25,0,end)
  adj=v-np.interp(np.linspace(0,1,len(v)),np.linspace(0,1,len(diff)),diff)
  frac=[(j-166)/1287 for j in xs]
  years=[(.092+.184*k,str(2022+k)) for k in range(5)]
  a=Ax(35,127,0,740,range(0,701,200),years,x=42,r=476,bands=list(zip(frac,frac[1:],['#f0f6ff','#dfeeff','#c1dcf8'])))
  b=Ax(35,127,-2.8,6,[-2.5,0,2.5,5],years,x=535,r=762)
  a.plot(et,A,1.5);a.plot(v,B,2.4);a.plot(adj,N,1.4,'5 5')
  for idx,t in enumerate(frac):
   buy=idx!=3;col=T if buy else R
   a.s+=line(a.X(t),a.y,a.X(t),a.y+a.h,col,1.2,'3 3' if buy else '')
   a.tri(t,v[round(t*(len(v)-1))],col,-1 if buy else 1)
  b.s+=line(b.X(.241),b.y,b.X(.241),b.y+b.h,'#819cb8',1,'3 3')
  b.plot(diff,T,1.9,fill=True)
  a.s+=text(42,20,'账户余额（万元）',N,15,'start','600')
  b.s+=text(535,20,'159650 方案减原方案',N,14,'start','600')+text(763,20,f'+{end} 万',T,15,'end','600')
  s+=label(title)+tag('买入　'+dates)+f'<div class="chartpair"><svg viewBox="0 0 488 198" role="img" aria-label="{title}账户余额">{a.s}</svg><svg viewBox="488 0 292 198" role="img" aria-label="{title}两种 PB 方案的差额">{b.s}</svg></div>'
 s+=tag('底色按成交后的目标股票仓位划分，实际权重随市值波动。右栏灰色竖虚线为 159650 上市日（2022.10.28）。')
 write(5,s)
three();five()
years=[(.0957+.121*k,str(2012+2*k)) for k in range(8)]
palette=[(B,'整体法 PB 策略　<b>39.77 万</b>',''),(A,'ETF 上市后买入持有　<b>29.52 万</b>',''),(G,'创业板全收益指数　<b>26.48 万</b>','dash')]
pb,etf,idx=[get(7,137,1887,208,724,c,775.5,9.96,10,end,[(130,305,200,315)]) for c,end in [('087565',39.77),('d48d3e',29.52),('73899e',26.48)]]
# 高点有注释和标记遮挡时，局部极大值使用原图标注。
def peak(a,x,value):
 center=round((len(a)-1)*x);i=center-10+a[center-10:center+11].argmax();a[i]=value
peak(etf,.284,48.22);peak(etf,.674,43.95)
weight=get(8,109,2299,1352,1495,'007766',1490,1.33,0).clip(0,100)
def asset(n):
 bands=[((a-109)/2190,(b-109)/2190,'#fdf1da') for a,b in [(529,772),(1402,1585)]] if n==8 else []
 a=Ax(10,242,4,60,range(10,61,10),years,bands=bands)
 a.plot(idx,G,1.5,'4 3');a.plot(etf,A,1.65);a.plot(pb,B,2.2)
 for t in [.191,.590,.974]:a.tri(t,pb[round(t*(len(pb)-1))])
 b=Ax(10,85,0,100,[0,50,100],years,'%',bands=bands)
 b.plot(weight,T,1.6,fill=True)
 s=tag('2010.06.01 — 2026.12.09　｜　'+('人民币，不追加、不提款　｜　两个模拟账户均扣除交易成本' if n==7 else '初始 10 万元，不追加、不提款　｜　淡金色时段从原策略清仓日到 ETF 本轮收盘最高日'))+label('账户资产（万元）')+keys(*palette)+svg(a.s,288,'创业板三种策略的账户资产')
 if n==8:
  ratio=get(8,109,2299,836,1224,'554786',1208.5,24.27,remove=[(780,995,810,914),(1600,1800,815,1000)],zero=2)
  peak(ratio,.284,14.89);peak(ratio,.674,9.35)
  guide=[(253,1125),(497,1142),(583,1135),(755,1115),(926,1097),(1355,1109),(1613,1096),(1699,1086),(1956,1097),(2214,1103),(2299,1104)]
  sell=get(8,253,2299,1080,1148,'ae4b3b',1208.5,24.27,guide=guide,zero=2)
  buy=get(8,253,2299,1095,1195,'007766',1208.5,24.27,zero=2)
  c=Ax(12,211,1.5,17,[2,5,8,11,14,17],years,bands=bands)
  c.plot(ratio,P,1.7);c.plot(sell,R,1.8,'6 4',l=144/2190);c.plot(buy,T,1.8,'1 4',l=144/2190)
  for t,m in [(.191,4.84),(.589,6.35),(.974,7.32)]:c.tri(t,m)
  s+=label('指数市净率（倍）')+keys((P,'每日整体法 PB',''),(R,'月末清仓线（历史 P75）','dash'),(T,'月末买入线（已确认谷底）','dot'))+svg(c.s,258,'每日市净率、清仓线与买入线')
  s+='''<div class="tablewrap" tabindex="0"><table class="data-table"><thead><tr><th>清仓信号</th><th>PB ≥ 清仓线</th><th>ETF 峰顶日</th><th>账户资产</th><th>峰顶日 PB</th></tr></thead><tbody>
<tr><td>2013.07.31</td><td>4.84 ≥ 4.74</td><td>2015.06.03</td><td>48.22 万</td><td>14.89</td></tr>
<tr><td>2020.02.28</td><td>6.35 ≥ 6.12</td><td>2021.07.21</td><td>43.95 万</td><td>9.35</td></tr>
<tr><td>2026.06.30</td><td>7.32 ≥ 6.36</td><td>—</td><td>—</td><td>—</td></tr></tbody></table></div>'''
 s+=label('原策略实际股票仓位' if n==8 else '股票仓位')+svg(b.s,132,'PB 策略的实际股票仓位')
 s+=tag('倒三角标记三次清仓。ETF 上市前，两组模拟账户都持有短债代理。全收益指数假设股息再投资，供发布日起对照。' if n==7 else '月末阈值在图上延续至次月末。倒三角在估值图上标记月末信号，在资产图上标记次月首个交易日的清仓成交。峰顶按两段上涨中持有 ETF 的每日收盘资产确定。ETF 上市前两账户使用短债代理，全收益指数为不扣费对照。')
 write(n,s)
asset(7);asset(8)
def ten():
 a=Ax(12,244,5,60,range(10,61,10),years)
 reb=get(10,101,2308,294,866,'00745f',822.5,11.18,10,27.84,zero=10)
 hold=get(10,101,2308,294,866,'627b88',822.5,11.18,10,23.71,same=reb,zero=10)
 a.plot(pb,P,1.4,'1 3');a.plot(etf,A,1.5);a.plot(hold,G,1.7,'4 3');a.plot(reb,B,2.1)
 w=get(10,304,2308,1038,1271,'00745f',1154.5,8.39,60,zero=60)
 b=Ax(10,128,46,74,[50,60,70],years,'%',bands=[(0,.092,'#edf2f7')])
 b.s+=box(b.X(.092),b.Y(70),.908*b.w,b.Y(50)-b.Y(70),'#e6f5f4')
 for v in [50,60,70]:b.s+=line(b.X(.092),b.Y(v),b.X(1),b.Y(v),'#7ab3ad',1,'4 3')
 b.plot(w,T,1.5,l=.092)
 for i in [780,1054,1879]:b.tri((i-101)/2207,50,T,-1)
 for i in [546,744,770,1450,2148]:b.tri((i-101)/2207,70)
 b.s+='<g class="early">'+text(88,54,'ETF',G,13)+text(88,82,'上市前',G,13)+text(88,110,'0%',G,13)+'</g>'
 s=tag('2010.06.01 — 2026.12.09　｜　初始 10 万元，人民币计价　｜　股票仓位达到 50% 或 70% 后调回 60%')+label('账户资产（万元）')+keys((B,'60/40 区间再平衡　<b>27.84 万</b>',''),(G,'60/40 买入后持有　<b>23.71 万</b>','dash'),palette[1],(P,'原 PB 策略　<b>39.77 万</b>','dot'))+svg(a.s,291,'创业板与短债的四种配置')+label('区间组合的每日股票仓位')+keys((T,'触及下限，加股票　3 次','up'),(R,'触及上限，减股票　5 次','down'))+svg(b.s,174,'区间组合的每日股票仓位')+tag('三角标出触及边界的收盘日，下一交易日 10 点起成交。账户资产已扣除交易费用和滑点。159915 上市前持有短债代理。159650 上市前，防守部分用中债 0–1 年国债财富指数估算。')
 write(10,s)
ten()
# PB 按点旁标注抄录。ETF 与 60/40 使用对话中列明的数字，其余按坐标估读。
def eleven():
 pb=[.3,3.3,.4,62.2,3.9,3,2.1,-10.9,-27.4,44.9,17.5,2.5,4.6,-19.2,14.1,51.5,30.6]
 etf=[.3,-7.6,-2.3,78.5,12.9,77.53,-26,-12.9,-27.4,44.9,65.5,12.28,-29,-19.2,14.1,51.5,-27.18]
 reb=[.3,-3.2,.4,46.2,3.9,54.8,-15.1,-5.7,-15.3,24.7,39.7,8.4,-18,-9.9,9.7,31.6,-15.68]
 a=Ax(15,268,-40,85,range(-40,81,20),[(i/16,str(i+2010)+('*' if i%16==0 else '')) for i in range(17)],'%',x=66,r=750,bands=[(0,.028,'#eff4fa'),(.972,1,'#eff4fa')])
 a.plot(etf,A,1.6,'5 4',markers=2.3);a.plot(reb,G,2,'1 4',markers=2.5);a.plot(pb,B,2.6,markers=3.6)
 for i,v in enumerate(pb):
  a.s+=text(a.X(i/16),a.Y(v)+(21 if i in [5,8,11,13] else -11),f'{v:+.1f}%'.replace('-','−'),N,12.6,weight='600',stroke='style="paint-order:stroke;stroke:white;stroke-width:4"')
 s=tag('2010—2026　｜　人民币账户，初始 10 万元　｜　每个点为该年实际扣费收益率')+keys((B,'整体法 PB 策略',''),(A,'创业板 ETF 上市后持有','dash'),(G,'60/40 区间再平衡','dot'))+svg(a.s,321,'创业板 PB 策略和两种基准的逐年收益率','annual')+tag('* 2010 年从 6 月 1 日起算，2026 年截至 12 月 9 日。两端均按实际区间计算，未折算成年化。股票 ETF 上市前账户持有短债代理。60/40 组合每日检查股票仓位，触及 50% 或 70% 后调回 60%。')
 write(11,s,'PB 策略逐年收益率按图中标注重绘，另两条曲线据原图坐标近似还原。')
eleven()
def twelve():
 yrs=[(0,'2010.06')]+[(.101+.1284*i,2012+2*i) for i in range(7)]+[(1,'2025.12')]
 a=Ax(10,236,5,52,[10,20,30,40,50],yrs,r=749)
 pb=get(12,95,1729,250,780,'006f63',737,11.65,10,30.44,zero=10)
 et=get(12,95,1729,250,780,'ad6422',737,11.65,10,40.53,zero=10)
 peak(et,.321,48.22);peak(et,.711,43.95)
 a.plot(et,A,1.9);a.plot(pb,B,2.2)
 b=Ax(10,120,-65,30,[-60,-30,0,30],yrs,'%',r=749)
 gap=get(12,95,1729,875,1064,'517875',947.5,1.8,0,-24.9)
 b.plot(gap,T,1.7,fill=True)
 s=tag('2010.06.01 — 2025.12.31　｜　初始 10 万元　｜　每日收盘账户资产，已扣交易费用和滑点')+label('账户资产（万元）')+keys((A,'ETF 买入持有　<b>40.53 万元</b>　扣费年化 9.40%',''),(B,'PB 策略　<b>30.44 万元</b>　扣费年化 7.40%',''))+svg(a.s,285,'截至 2025 年底的两种账户资产')+label('PB 账户比买入持有高出或落后多少（%）　<span>落后 24.90%</span>')+svg(b.s,170,'PB 账户相对买入持有的差额比率')+tag('创业板 ETF（159915）于 2011 年 12 月 9 日上市。此前两账户均持有短债代理。期末按收盘市值计价。')
 write(12,s)
twelve()
