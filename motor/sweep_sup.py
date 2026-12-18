# usage: sweep_sup.py xml main_skill_or_FULL group_index out.json
import sys, json, time
sys.path.insert(0, '/home/claude/study/plus25')
from sess import *
xmlp, main, gi, outp = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
S = Sess(); S.load(open(xmlp, encoding='utf-8').read())
key = 'full' if main == 'FULL' else 'main'
def val(): c = S.calc('' if main == 'FULL' else main); return (c[key] or 0), c
base, bc = val()
grp = S.groups()[gi - 1]; slots = [j + 1 for j, g in enumerate(grp['gems']) if g['support']]
cur = [g['name'] for g in grp['gems']]
log = {'xml': xmlp, 'group': gi, 'gems': cur, 'base': base, 'slot_loss': {}, 'screen': [], 'best': []}
# slot value: replace with Clarity I (aura support, no effect on attacks)
for j in slots:
    old = S.setgem(gi, j, 'Clarity I'); v, _ = val(); S.setgem(gi, j, old)
    log['slot_loss'][cur[j-1]] = (base - v) / base
worst = min(slots, key=lambda j: log['slot_loss'][cur[j-1]])
cands = [c for c in S.supports() if c not in cur]
t0 = time.time()
for k, c in enumerate(cands):
    old = S.setgem(gi, worst, c); v, _ = val(); S.setgem(gi, worst, old)
    if v > 0: log['screen'].append((c, (v - base) / base))
    if k % 50 == 0:
        log['progress'] = '%d/%d %.0fs' % (k, len(cands), time.time() - t0); json.dump(log, open(outp, 'w'), indent=0)
log['screen'].sort(key=lambda t: -t[1])
# greedy: try top 12 in every slot, apply best improving swap, repeat up to 4 times
for it in range(4):
    base, _ = val(); cur = [g['name'] for g in S.groups()[gi - 1]['gems']]
    best = None
    for c, _ in log['screen'][:12]:
        if c in cur: continue
        for j in slots:
            old = S.setgem(gi, j, c); v, _ = val(); S.setgem(gi, j, old)
            if v > base * 1.002 and (not best or v > best[0]): best = (v, j, c, old)
    if not best: break
    S.setgem(gi, best[1], best[2]); log['best'].append({'replace': best[3], 'with': best[2], 'gain': best[0] / base - 1})
    json.dump(log, open(outp, 'w'), indent=0)
fv, fc = val(); log['final'] = {'value': fv, 'gain_total': fv / log['base'] - 1, 'gems': [g['name'] for g in S.groups()[gi - 1]['gems']], 'calc': fc}
log['progress'] = 'done'
json.dump(log, open(outp, 'w'), indent=0)
