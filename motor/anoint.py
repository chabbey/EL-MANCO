# anoint.py xml main out.json
import sys, json, time
sys.path.insert(0, '/home/claude/study/plus25')
from sess import *
xmlp, main, outp = sys.argv[1], sys.argv[2], sys.argv[3]
S = Sess(); S.load(open(xmlp, encoding='utf-8').read())
key = 'full' if main == 'FULL' else 'main'
b = S.calc('' if main == 'FULL' else main); res = []
nts = S.notables(); t0 = time.time()
for k, n in enumerate(nts):
    S.alloc(n['id']); c = S.calc('' if main == 'FULL' else main); S.dealloc(n['id'])
    res.append((n['name'], (c[key] or 0) / b[key] - 1, c['ehp'] / b['ehp'] - 1))
    if k % 40 == 0: json.dump({'progress': '%d/%d' % (k, len(nts)), 'res': res}, open(outp, 'w'))
res.sort(key=lambda t: -t[1])
json.dump({'progress': 'done', 'base': b, 'res': res}, open(outp, 'w'), indent=0)
