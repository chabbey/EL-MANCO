# usage: tree_opt.py in.xml main|FULL extra_points out_prefix [swaps]
import sys, json, time
sys.path.insert(0, '/home/claude/study/plus25')
from sess import *
xmlp, main, extra, outp = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
swaps = int(sys.argv[5]) if len(sys.argv) > 5 else 6
S = Sess(); S.tinit(); S.load(open(xmlp, encoding='utf-8').read())
key = 'full' if main == 'FULL' else 'main'
def C(): return S.calc('' if main == 'FULL' else main)
b = C(); B = dict(b)
budget = S.count() + extra
log = {'base': b, 'budget': budget, 'adds': [], 'swaps': []}
def ok(c):
    return (c['ehp'] >= B['ehp'] * 0.995 and min(c['fr'], c['cr'], c['lr']) >= min(75, min(B['fr'], B['cr'], B['lr'])) and c['xr'] >= min(B['xr'], 75) - 0.1
            and deficit(c) <= deficit(STATE['cur']) and c['phys'] >= B['phys'] * 0.97)
def deficit(c): return max(0, c['rdex'] - c['dex']) + max(0, c['rint'] - c['int']) + max(0, c['rstr'] - c['str'])
STATE = {}
def cands():
    out = []
    for o in S.frontier(4):
        if o['attr']: continue
        if o['dist'] == 1 or (o['kind'] in ('Notable', 'Keystone', 'Socket') and o['dist'] <= 3):
            out.append(o)
    return out
RANK = {}
def best_add(room, full=False):
    cur = C(); STATE['cur'] = cur; base = cur[key]; best = None
    cl = cands()
    if RANK and not full:
        top = sorted(RANK, key=lambda k: -RANK[k])[:30]
        cl = [o for o in cl if o['id'] in top or o['id'] not in RANK]
    for o in cl:
        if o['dist'] > room: continue
        S.setmany(o['path'], True); c = C(); S.setmany(o['path'], False)
        if not ok(c): continue
        g = (c[key] - base) / base / o['dist'] + (deficit(cur) - deficit(c)) * 0.05 / o['dist']
        RANK[o['id']] = g
        if (c[key] > base or deficit(c) < deficit(cur)) and (not best or g > best[0]): best = (g, o, c)
    return best
t0 = time.time()
while S.count() < budget:
    r = best_add(budget - S.count())
    if not r: break
    g, o, c = r; S.setmany(o['path'], True)
    log['adds'].append({'name': o['name'], 'dist': o['dist'], 'gain_per_pt': g, key: c[key], 'ehp': c['ehp']})
    json.dump(log, open(outp + '.json', 'w'), indent=0)
# swap phase: remove cheapest leaf, re-add best, keep if better
for it in range(swaps):
    cur = C(); base = cur[key]
    leaves = S.leaves(); worst = None
    for l in leaves:
        S.setmany([l['id']], False); c = C(); S.setmany([l['id']], True)
        loss = (base - c[key]) / base
        if not worst or loss < worst[0]: worst = (loss, l)
    if not worst: break
    S.setmany([worst[1]['id']], False)
    if deficit(C()) > deficit(cur): S.setmany([worst[1]['id']], True); break
    r = best_add(budget - S.count())
    after = C()
    if r and r[2][key] > base * 1.003:
        S.setmany(r[1]['path'], True)
        log['swaps'].append({'out': worst[1]['name'], 'in': r[1]['name'], 'gain': r[2][key] / base - 1})
    else:
        S.setmany([worst[1]['id']], True); break
    json.dump(log, open(outp + '.json', 'w'), indent=0)
f = C(); log['final'] = f; log['gain'] = f[key] / B[key] - 1; log['secs'] = time.time() - t0
open(outp + '.xml', 'w', encoding='utf-8').write(S.save())
json.dump(log, open(outp + '.json', 'w'), indent=0)
print('done', log['gain'])
