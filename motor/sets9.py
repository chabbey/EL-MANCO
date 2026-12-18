import sys, re, json
sys.path.insert(0, '/home/claude/study/plus25')
from lib import *
P = '/home/claude/study/now9/'
x = open(P + 'now9.xml', encoding='utf-8').read()
w1 = re.search(r'<WeaponSet1 nodes="([^"]*)"', x).group(1).split(',')
w2 = re.search(r'<WeaponSet2 nodes="([^"]*)"', x).group(1).split(',')
def drop(xx, ids):
    def f(m): return 'nodes="%s"' % ','.join(n for n in m.group(1).split(',') if n not in ids)
    return re.sub(r'(?<=<Spec )(.*?)nodes="([^"]*)"', lambda m: m.group(1) + f(re.match(r'nodes="([^"]*)"', 'nodes="%s"' % m.group(2))), xx, count=1)
def setw(xx, w1id, w2id):
    xx = re.sub(r'(<Slot itemId=")\d+(" itemPbURL="" name="Weapon 1"/>)', r'\g<1>%s\2' % w1id, xx)
    return re.sub(r'(<Slot itemId=")\d+(" itemPbURL="" name="Weapon 2"/>)', r'\g<1>%s\2' % w2id, xx)
s1 = drop(x, set(w2))
s2 = setw(drop(x, set(w1)), slot_item(x, 'Weapon 1 Swap'), '0')
open(P + 'set1b.xml', 'w').write(s1); open(P + 'set2b.xml', 'w').write(s2)
out = {}
for k, xx in [('ambos (como lo lee PoB)', x), ('set1', s1), ('set2', s2)]:
    r = ev(xx, [["pinnacle", "Pinnacle"], ["mapping", "None"]]); p = r['pinnacle']; mp = r['mapping']
    d = {s['name']: round(s['dps']) for s in p['skills']}
    out[k] = dict(full=round(p['FullDPS']), mapping=round(mp['FullDPS']), ehp=round(p['TotalEHP']), life=p['Life'], es=p['EnergyShield'], mana=p['Mana'],
                  res=[p['FireResist'], p['ColdResist'], p['LightningResist'], p['ChaosResist']], spirit=p['SpiritUnreserved'], skills=d)
    print('R', k, json.dumps(out[k]))
json.dump(out, open(P + 'sets9.json', 'w'), indent=1)
