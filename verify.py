"""独立核验交付基线，Python 3.10+，只读，不访问网络。"""
import csv
import hashlib
import json
from math import isclose
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check(condition, label):
    if not condition:
        raise ValueError('核验未通过 ' + str(label))


def rows(path):
    with (ROOT / path).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def same(a, b):
    return isclose(float(a), float(b), abs_tol=5.1e-9, rel_tol=0)


def main():
    p = json.loads((ROOT / 'inputs.json').read_text(encoding='utf8'))
    data = json.loads((ROOT / 'metadata/datasets.json').read_text(encoding='utf8'))
    n = 0
    for item in data['datasets']:
        if not item['path'].startswith('results/'):
            continue
        path = ROOT / item['path']
        check(len(rows(path)) == item['rows'], path.name)
        normalized = path.read_bytes().replace(b'\r', b'')
        signature = hashlib.sha256(normalized).hexdigest()
        check(signature == data['public_result_lf_sha256'][item['path']], path.name)
        n += 1
    check(n == 9, '九张结果表')
    print('通过：九张结果表与交付基线一致。')
    price = p['price']
    year = p['years']
    growth = (1 + p['required_return']) ** year
    free = p['cash'] - p['liabilities'] - p['commitment']
    cutoff = price * growth - free + p['annual_burn'] * year
    summary = {x['项目']: float(x['数值']) for x in rows('results/summary.csv')}
    check(same(cutoff, summary['达到目标所需净回款']), '临界净回款')
    check(same((free - year*p['annual_burn'] + p['net_fund']) / growth,
               summary['最高市值']), '最高市值')
    signals = rows('results/factor_signal.csv')
    for s in signals:
        f, share, shock = (float(s[k]) for k in ('回款基准','受影响份额','政策冲击'))
        changed = f + f*share*shock
        check(same(changed, s['调整回款']), s)
        check(s['选择'] == ('ZH' if changed >= cutoff else 'SGOV'), s)
    print(f'通过：独立核算回款门槛 {cutoff:.6f} 亿元与 {len(signals)} 条持仓选择。')
    series = rows('market_index.csv')
    dates = [d['date'] for d in series]
    check(len(dates) == 18 and dates == sorted(set(dates)), '交易日')
    replay = rows('results/replay.csv')
    for record in replay:
        window = [d for d in series if record['入场'] <= d['date'] <= record['结束']]
        check(window[0]['date'] == record['入场'] and window[-1]['date'] == record['结束'], record)
        check(len(window) - 1 == int(record['收益观察数']), record)
        col = record['持有']
        nav = 1 - float(record['单边建仓成本'])
        values = [1., nav]
        for a, b in zip(window, window[1:]):
            nav *= float(b[col]) / float(a[col])
            values.append(nav)
        fall = min(v / max(values[:k+1]) - 1 for k, v in enumerate(values))
        check(same(nav-1, record['收益']) and same(fall, record['最大回撤']), record)
    print(f'通过：{len(replay)} 条区间收益和最大回撤，含建仓损失。')


if __name__ == '__main__':
    main()

