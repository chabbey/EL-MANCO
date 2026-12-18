# greedy_sup.py xml main gi screen.json exclude_csv out.json [extra_groups_json]
import sys, json
sys.path.insert(0, '/home/claude/study/plus25')
from sess import *
xmlp, main, gi, scr, excl, outp = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], sys.argv[5].split(','), sys.argv[6]
S = Sess(); S.load(open(xmlp, encoding='utf-8').read())
key = 'full' if main == 'FULL' else 'main'
def val(): c = S.calc('' if main == 'FULL' else main); return (c[key] or 0), c
screen = [c for c, g in sorted(json.load(open(scr))['screen'], key=lambda t: -t[1]) if c not in excl]
b0, c0 = val(); log = {'base': b0, 'steps': []}
slots = [j + 1 for j, g in enumerate(S.groups()[gi - 1]['gems']) if g['support']]
keep = set(sys.argv[7].split(',')) if len(sys.argv) > 7 else set()
for it in range(5):
    base, _ = val(); cur = [g['name'] for g in S.groups()[gi - 1]['gems']]
    best = None
    for c in screen[:15]:
        if c in cur: continue
        for j in slots:
            if cur[j-1] in keep: continue
            old = S.setgem(gi, j, c); v, cc = val(); S.setgem(gi, j, old)
            if v > base * 1.002 and (not best or v > best[0]): best = (v, j, c, old, cc)
    if not best: break
    S.setgem(gi, best[1], best[2]); log['steps'].append({'replace': best[3], 'with': best[2], 'gain': best[0] / base - 1, 'ehp': best[4]['ehp']})
fv, fc = val(); log['final'] = {'gain_total': fv / b0 - 1, 'gems': [g['name'] for g in S.groups()[gi - 1]['gems']], 'calc': fc}
open(outp.replace('.json', '.xml'), 'w', encoding='utf-8').write(S.save())
json.dump(log, open(outp, 'w'), indent=1); print(json.dumps(log['final']))
