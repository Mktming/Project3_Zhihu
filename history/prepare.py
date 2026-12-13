"""Optional: regenerate daily returns and eligibility from the team's local research archive."""
import csv
from collections import deque
from io import TextIOWrapper
import sys
from pathlib import Path
from zipfile import ZipFile
import math

def prepare(archive):
    with ZipFile(archive) as z:
        def rows(name):
            with z.open('repro/'+name+'.csv') as f:
                yield from csv.DictReader(TextIOWrapper(f, encoding='utf-8-sig'))
        daily=list(rows('tr'))
        codes=list(daily[0])[1:23]
        assert len(codes)==22 and codes[-1]=='512980'
        aum=sorted(rows('aum_quarterly_publications'),key=lambda r: (r['public_date'],r['report_end']), reverse=True)
        bond={r['date']:r['close'] for r in rows('defense_spliced')}
        amount={r['date']:r for r in rows('daily_amount_wide')}
        hist={c:deque(maxlen=20) for c in codes}
        assets={}; prev={}
        fields=codes+['defense','CSI300']
        with (Path(__file__).parent/'daily.csv').open('w',newline='',encoding='utf-8') as f:
            out=csv.writer(f,lineterminator='\n')
            out.writerow(['date','eligible_mask']+fields)
            for row in daily:
                date=row['date']
                while aum and aum[-1]['public_date']<=date:
                    a=aum.pop()
                    assets[a['code']]=float(a['aum_yuan'])
                mask=0
                row['defense']=bond.get(date,'');row['CSI300']=row['H00300']
                returns=[]
                for i,c in enumerate(fields):
                    if c in hist:
                        hist[c].append(float(amount.get(date,{}).get(c) or 'nan'))
                        if (len(hist[c])==20 and sum(hist[c])>=200_000_000 and
                           assets.get(c,0)>=100_000_000 and (row[c] or c in prev)):
                            mask |= 1<<i
                    x=float(row[c]) if row[c] else prev.get(c)
                    if x is None:
                        returns.append('')
                    else:
                        returns.append(f'{x/prev.get(c,x)-1:.13g}')
                        prev[c]=x
                if date>='2017-12-01':
                    out.writerow([date,format(mask,'x')]+returns)
if __name__=='__main__':
    prepare(sys.argv[1])
