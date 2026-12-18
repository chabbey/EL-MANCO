# tree_realloc.py in.xml main maxfree out_prefix level_points_delta
import sys, json, time
sys.path.insert(0, '/home/claude/study/plus25')
from sess import *
xmlp, main, maxfree, outp = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
delta = int(sys.argv[5]) if len(sys.argv) > 5 else 0
LOCKW = [w for w in (sys.argv[6].split(',') if len(sys.argv) > 6 else []) if w]
import re as _re
XML = open(xmlp, encoding='utf-8').read()
LOCKID = set(int(n) for m in _re.finditer(r'<WeaponSet\d nodes="([^"]*)"', XML) for n in m.group(1).split(',') if n)
S = Sess(); S.tinit(); S.load(open(xmlp, encoding='utf-8').read())
key = 'full' if main == 'FULL' else 'main'
def C(): return S.calc('' if main == 'FULL' else main)
B = C(); budget = S.count() + delta
def deficit(c): return max(0, c['rdex'] - c['dex']) + max(0, c['rint'] - c['int']) + max(0, c['rstr'] - c['str'])
def ok(c, ref):
    return (c['ehp'] >= B['ehp'] * 0.998 and min(c['fr'], c['cr'], c['lr']) >= min(75, min(B['fr'], B['cr'], B['lr'])) and c['xr'] >= min(B['xr'], 75) - 0.1
            and deficit(c) <= deficit(B) and c['phys'] >= B['phys'] * 0.98 and c['spirit'] >= 0 and c['mana'] >= B['mana'] * 0.8)
log = {'base': B, 'removed': [], 'added': []}
# 1) free zero-value points
freed = 0
while freed < maxfree:
    cur = C(); best = None
    for l in S.leaves():
        if l['id'] in LOCKID or any(w.lower() in (l['name'] or '').lower() for w in LOCKW): continue
        S.setmany([l['id']], False); c = C(); S.setmany([l['id']], True)
        loss = (cur[key] - c[key]) / cur[key]
        if not ok(c, cur): continue
        if loss < 0.002 and (not best or loss < best[0]): best = (loss, l)
    if not best: break
    S.setmany([best[1]['id']], False); freed += 1; log['removed'].append({'name': best[1]['name'], 'loss': best[0]})
    json.dump(log, open(outp + '.json', 'w'), indent=0)
# 2) re-add best per point
RANK = {}
def cands():
    return [o for o in S.frontier(4) if not o['attr'] and (o['dist'] == 1 or (o['kind'] in ('Notable', 'Keystone', 'Socket') and o['dist'] <= 4))]
while S.count() < budget:
    cur = C(); base = cur[key]; room = budget - S.count(); best = None
    cl = cands()
    if RANK:
        top = set(sorted(RANK, key=lambda k: -RANK[k])[:40]); cl = [o for o in cl if o['id'] in top or o['id'] not in RANK]
    for o in cl:
        if o['dist'] > room: continue
        S.setmany(o['path'], True); c = C(); S.setmany(o['path'], False)
        g = (c[key] - base) / base / o['dist']; RANK[o['id']] = g
        if not ok(c, cur): continue
        if g > 0 and (not best or g > best[0]): best = (g, o, c)
    if not best: break
    S.setmany(best[1]['path'], True); log['added'].append({'name': best[1]['name'], 'dist': best[1]['dist'], 'gain_per_pt': best[0]})
    json.dump(log, open(outp + '.json', 'w'), indent=0)
f = C(); log['final'] = f; log['gain'] = f[key] / B[key] - 1; log['count'] = S.count(); log['budget'] = budget
open(outp + '.xml', 'w', encoding='utf-8').write(S.save()); json.dump(log, open(outp + '.json', 'w'), indent=0); print('done', log['gain'])
