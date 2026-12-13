"""行业 ETF 动量复算。Python 3.10+ 标准库，无网络请求。"""
from datetime import date
from pathlib import Path
from functools import lru_cache
from statistics import mean, stdev
from math import sqrt
import csv

ROOT = Path(__file__).resolve().parent
if not (ROOT / 'daily.csv').is_file():
    raise SystemExit('复算早期 ETF 研究需先放入课程核验包中的 history/daily.csv，或按 history/README.md 从获准使用的底稿生成。知乎主项目请用 python analyze.py。')
with (ROOT/'daily.csv').open(encoding='utf-8') as f:
    fields, *raw = csv.reader(f)
codes = fields[2:-2]
days = [date.fromisoformat(row[0]) for row in raw]
assert days[-1] == date(2026,11,23) and days == sorted(set(days))
mask = [int(row[1],16) for row in raw]
returns = [[float(x or 0) for x in row[2:]] for row in raw]
n = len(codes)
assert n == 22 and fields[-2:] == ['defense','CSI300']
levels = []
v = [1.]*(n+1)
for row, r in zip(raw, returns):
    v = [a*(1+b) if s else 1. for a,b,s in zip(v,r,row[2:])]
    levels.append(v)
warm = next(i for i,d in enumerate(days) if d.year>=2019)

def slots(t,h,skip):
    a,b = t-skip-h,t-skip
    assert a>=0
    rel = [j/i for i,j in zip(levels[a],levels[b])]
    pool = [k for k in range(n) if mask[t]>>k&1 and raw[a][k+2] and rel[k]>rel[-1]]
    picks = sorted(pool,key=lambda k: -rel[k])[:3]
    return picks + [n]*(3-len(picks))

@lru_cache(None)
def target(t,w,skip):
    if w=='EW':
        picks = [k for k in range(n) if mask[t]>>k&1] or [n]
    else:
        picks = [k for h in w.split('+') for k in slots(t,int(h),skip)]
    return tuple(picks.count(k)/len(picks) for k in range(n+1))

# 观察日以周五、月末、季末对应的最后交易日为准，最后一个未结束周期排除。
def key(d,f):
    if f=='W': return d.isocalendar()[:2]
    return (d.year,d.month if f=='M' else (d.month-1)//3)
calendar = {f:[i for i in range(warm,len(days)-1)
               if key(days[i],f)!=key(days[i+1],f)] for f in 'WMQ'}

def simulate(w,f,fee=10,shift=0,skip=0):
    if w=='CSI300': return [r[-1] for r in returns]
    order = {i+shift+1 for i in calendar[f] if i+shift>=warm}
    output = [0.]*warm
    holdings = [0.]*n+[1.]
    for i in range(warm,len(days)):
        # 收盘成交前记旧仓损益，之后才扣双边成本并换仓。
        moved = [a*(1+b) for a,b in zip(holdings,returns[i])]
        gross = sum(moved)
        holdings = [x/gross for x in moved]
        if i in order:
            new = target(i-1,w,skip)
            moved_weight = sum(abs(a-b) for a,b in zip(holdings,new))
            gross *= 1-moved_weight*fee/10000
            holdings = new
        output.append(gross-1)
    return output

segments = {'train':('2020-01-01','2024-12-31'),
            'test':('2025-01-01','2026-11-23'),
            'all':('2020-01-01','2026-11-23'),
            'listed':('2022-10-31','2026-11-23')}

def stats(r,period):
    a,b=segments[period]
    start=next(i for i,d in enumerate(days) if d.isoformat()>=a)
    end=max(i for i,d in enumerate(days) if d.isoformat()<=b)
    years=(days[end]-days[start-1]).days/365.25
    block=r[start:end+1]
    nav, high, dd=1.,1.,0.
    highdate=peak=trough=days[start-1]
    for i,e in enumerate(block,start):
        nav *= 1+e
        if nav>high: high,highdate=nav,days[i]
        if nav/high-1<dd: dd,peak,trough=nav/high-1,highdate,days[i]
    return [len(block),nav-1,nav**(1/years)-1,dd,
            (mean(block)-(1.02**(1/252)-1))/stdev(block)*sqrt(252),peak,trough]

def write(name,header,rows):
    with (ROOT/name).open('w',encoding='utf-8-sig',newline='') as f:
        z=csv.writer(f,lineterminator='\n')
        z.writerow(header)
        for row in rows:z.writerow([f'{x:.10f}' if isinstance(x,float) else x for x in row])

def run():
    params={f'{w}_{f}':(w,f) for w in ['63','126','252','126+252'] for f in 'WMQ'}
    daily={name:simulate(*par) for name,par in params.items()}
    selected=max(params,key=lambda name:stats(daily[name],'train')[4])
    daily['CSI300']=simulate('CSI300','M')
    daily['EW']=simulate('EW','M')
    header=['n_days','total_return','cagr','mdd','sharpe','peak_date','trough_date']
    output=[[p,name,*stats(r,p)] for p in segments for name,r in daily.items()]
    write('metrics.csv',['period','strategy']+header,output)
    checks=[]
    for fee,shift,skip in [(10,0,0),(5,0,0),(20,0,0),(10,-2,0),(10,2,0),(10,0,21)]:
        r=simulate(*params[selected],fee,shift,skip)
        checks.append([selected,fee,shift,skip,*stats(r,'test')])
    write('sensitivity.csv',['strategy','bps_per_side','signal_shift','skip']+header,checks)
    # 只用训练期选出一个配置，再与两个原有基准同日起算，便于绘图。
    order=[selected,'CSI300','EW']
    series=[]
    for p in ('train','test'):
        start,end=segments[p]
        ix=[i for i,d in enumerate(days) if start<=d.isoformat()<=end]
        nav=[1.]*3
        series.append([p,days[ix[0]-1],*nav])
        for i in ix:
            nav=[v*(1+daily[k][i]) for v,k in zip(nav,order)]
            series.append([p,days[i],*nav])
    write('curves.csv',['period','date',*order],series)
    print('Training winner:',selected)
    for row in output:
        if row[1] in order and row[0]!='listed':
            print(row[0],row[1],row[2],*[f'{a:.5f}' for a in row[3:7]],*row[7:])
    return daily

if __name__=='__main__':
    run()
