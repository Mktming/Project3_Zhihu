"""Python 3.9+ 标准库。输入及解释见 README.md。无外部请求。"""
import csv, json, math
from pathlib import Path
root=Path(__file__).resolve().parent
D=root/'results'
D.mkdir(exist_ok=True)
def save(name,cols,rows):
    with (D/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as out:
        w=csv.writer(out)
        w.writerow(cols)
        w.writerows([[round(x,8) if type(x) is float else x for x in row] for row in rows])
def read(file):
    with (root/file).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
cfg=json.loads((root/'inputs.json').read_text(encoding='utf-8'))
p=cfg['price'];r=cfg['required_return'];b=cfg['annual_burn'];h=cfg['years'];f=cfg['net_fund']
a=cfg['cash']-cfg['liabilities']-cfg['commitment']
assert p>0 and r>=0 and b>0 and h>0 and f>=0
def recovered(t,F=f,B=b):return max(0,a+F-B*t)
def cross(F=f,B=b,R=r):
    lo,hi=0,max(0,(a+F)/B)
    if a+F<p:return None
    for i in range(80):
        mid=(lo+hi)/2
        if recovered(mid,F,B)>p*(1+R)**mid:lo=mid
        else:hi=mid
    return (lo+hi)/2
def threshold(t,F=f,B=b,R=r):return recovered(t,F,B)/(1+R)**t
def need(t):return p*(1+r)**t+b*t-a
ref=threshold(h)
def case(t,F,B,R):
    v=threshold(t,F,B,R)
    return [t,F,B,R,recovered(t,F,B),p*(1+R)**t,v,v/p-1,cross(F,B,R),v>=p]
cols=['兑现年','基金净回款_亿元','年消耗_亿元','目标年化','期末资产_亿元','替代终值_亿元','最高买入市值_亿元','每元净现值','追平年限','达到要求']
save('cases',cols,[case(t,F,b,r) for t in (1,2,3,4,5,7) for F in (0,.5*f,.8*f,f,1.2*f,need(h),cfg['commitment'])])
save('path',['年','剩余资产','替代终值','本金','最低回款'],[[i/12,recovered(i/12),p*(1+r)**(i/12),p,need(i/12)] for i in range(85)])
sens=[]
for name,index in [('年限',0),('回款',1),('消耗',2),('年化',3)]:
    for mult in [.8,1,1.2]:
        args=[h,f,b,r];args[index]*=mult
        sens.append([name,mult]+case(*args))
save('sensitivity',['变量','倍数']+cols,sens)
save('geopolitical',['影响份额假设','回款冲击','总回款','基准市值损益占比_现值','最高买入市值'],[[w,shock,f*(1+w*shock), (threshold(h,f*(1+w*shock))-ref)/p,threshold(h,f*(1+w*shock))] for w in [0,.25,.5,.75,1] for shock in [-1,-.5,-.2,0,.2,.5,1]])
save('factor_signal',['回款基准','受影响份额','政策冲击','调整回款','现值','选择'],[[F,w,s,F*(1+w*s),threshold(h,F*(1+w*s)),'ZH' if threshold(h,F*(1+w*s))>=p else 'SGOV'] for F in [cfg['commitment'],f] for w in [0,.25,.5,.75,1] for s in [-1,-.5,-.2,0,.2,.5,1]])
def mdd(v):
    high=v[0];dd=0
    for x in v:
        high=max(high,x);dd=min(dd,x/high-1)
    return dd
# 默认采用首日为 100 的序列。单列等比变换不影响区间收益和回撤。
source = 'market.csv' if (root / 'market.csv').is_file() else 'market_index.csv'
raw = read(source)
print('使用行情文件', source)
prices={x['date']:{k:float(x[k]) for k in ('ZH','KWEB','SGOV')} for x in raw}
assert len(prices)==len(raw) and list(prices)==sorted(prices)
assert all(v>0 for t in prices.values() for v in t.values())
# 公告可见后的假设决策。相同情景市值，仅按一次入场并持有计算，未把 13 亿元伪装成实时股本数据。
stats=[]; paths=[]
for start in cfg['entry_dates']:
    dates=[d for d in prices if d>=start]
    assert dates[0]==start
    for fee in [0,0.0013,0.003]:
        for strategy,key in [('按认缴面值估计','ZH' if threshold(h,cfg['commitment'])>=p else 'SGOV'),('按情景回款估计','ZH' if ref>=p else 'SGOV'),('面值组全额受影响且回款下降50%','ZH' if threshold(h,cfg['commitment']*.5)>=p else 'SGOV'),('情景组全额受影响且回款上升50%','ZH' if threshold(h,f*1.5)>=p else 'SGOV'),('中概互联网','KWEB'),('知乎持有','ZH')]:
            nav=[1]+[prices[d][key]/prices[start][key]*(1-fee) for d in dates]
            stats.append([start,dates[-1],len(dates)-1,fee,strategy,key,nav[-1]-1,mdd(nav)])
            if start==cfg['entry_dates'][0] and fee==0:
                for d,v in zip(dates,nav[1:]):paths.append([d,strategy,key,v])
save('replay',['入场','结束','收益观察数','单边建仓成本','规则','持有','收益','最大回撤'],stats)
save('replay_path',['日期','规则','标的','净值'],paths)
q=cfg['financials'];sales=sum(q['mix']);assert sales==658609
save('accounts',['项目','数值','单位'],[
 ['营业收入',sales/1e5,'亿元'],['营销服务占比',q['mix'][0]/sales,'比率'],['付费内容及IP占比',q['mix'][1]/sales,'比率'],['其他占比',q['mix'][2]/sales,'比率'],['毛利率',1-q['cost']/sales,'比率'],['上年同期毛利率',1-255288/658929,'比率'],['经营利润率',(sales-q['cost']-q['expenses'])/sales,'比率'],['经营盈亏平衡收入',q['expenses']/(1-q['cost']/sales)/1e5,'亿元'],['达到经营平衡的收入增幅',q['expenses']/(sales-q['cost'])-1,'比率'],['广义现金合计',sum(q['cash_parts'])/1e5,'亿元'],['精确口径回款假设下现值',((sum(q['cash_parts'])-q['liability'])/1e5-cfg['commitment']+f-2*q['burn_H1']/1e5*h)/(1+r)**h,'亿元']])
summary={'交点_年':cross(),'零要求回本_年':cross(R=0),'三年终值':recovered(h),'三年替代终值':p*(1+r)**h,'最高市值':ref,'每元净现值':ref/p-1,'达到目标所需净回款':need(h),'最高年消耗':(a+f-p*(1+r)**h)/h,'回款暴露比_折现':f/p/(1+r)**h,'七年最低净回款':need(7),'七年最高市值':threshold(7),'七年按面值回款的最高市值':threshold(7,cfg['commitment']),'停止消耗且等到三年兑现的最迟时点':(a+f-p*(1+r)**h)/b}
save('summary',['项目','数值'],list(summary.items()))
print(json.dumps(summary,ensure_ascii=False,indent=2))
for row in stats:
    if not row[3]:print(row)
assert abs(recovered(cross())-p*(1+r)**cross())<1e-6 if cross() is not None else a+f<p
assert math.isclose(threshold(h,need(h)),p,abs_tol=1e-8)

