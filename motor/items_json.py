# items_json.py build.xml main out.json build_name
import sys, json, re
sys.path.insert(0, '/home/claude/study/plus25')
from lib import *
from uniq import U
xmlp, main, outp, bname = sys.argv[1:5]
x = open(xmlp, encoding='utf-8').read()
def m(xx):
    r = ev(xx, [["pinnacle", "Pinnacle"]])['pinnacle']; d = {s['name']: s['dps'] for s in r['skills']}
    dmg = round(d.get(main, 0)) if main != 'FULL' else round(r['FullDPS'] or 0)
    return dict(dmg=dmg, ehp=r['TotalEHP'], res=min(r['FireResist'], r['ColdResist'], r['LightningResist']), chaos=r['ChaosResist'], life=r['Life'], es=r['EnergyShield'])
B = m(x)
its = items_of(x)
slots = {}
for mm in re.finditer(r'<Slot (?:active="true" )?itemId="(\d+)" itemPbURL="" name="([^"]+)"/>', x):
    if mm.group(1) != '0': slots[mm.group(2)] = mm.group(1)
for mm in re.finditer(r'<Socket (?:itemId="(\d+)" nodeId="(\d+)"|nodeId="(\d+)" itemId="(\d+)")', x):
    iid = mm.group(1) or mm.group(4)
    if iid and iid != '0': slots['Jewel (node %s)' % (mm.group(2) or mm.group(3))] = iid
SKIP = ('Energy Shield:', 'Evasion:', 'Armour:', 'Charm Slots', 'Has ', 'your Ailments on them', 'Rarity:', 'Unique ID', 'Item Level', 'Quality', 'Sockets', 'LevelReq', 'Implicits', 'Rune:', 'Corrupted', 'Mirrored', 'Variant', 'Selected Variant', 'Has Alt', 'Prefix:', 'Suffix:', 'Talisman', 'Radius', 'Limited')
def unique_range(name, line):
    found = None
    name = name.replace('&apos;', "'")
    if name not in U: return None
    core = re.sub(r'[\d.]+', '#', re.sub(r'\{[^}]*\}', '', line)).strip()
    for l in U[name]:
        l2 = re.sub(r'\{[^}]*\}', '', l)
        if re.sub(r'\(-?[\d.]+--?[\d.]+\)|-?[\d.]+', '#', l2).strip() == core and '(' in l2:
            found = re.findall(r'\((-?[\d.]+)-(-?[\d.]+)\)', l2)
    return found
out = {'build': bname, 'xml': xmlp.split('/')[-1], 'metric': 'Ice Shot DPS vs pinnacle boss' if main != 'FULL' else 'Full DPS vs pinnacle boss',
       'base': B, 'items': []}
for slot, iid in slots.items():
    raw = its[iid]; lines = [l.strip() for l in raw.strip().split('\n') if l.strip()]
    rarity = lines[0].replace('Rarity: ', ''); name = lines[1].replace('&apos;', "'"); base = lines[2] if rarity in ('RARE', 'UNIQUE') else lines[1]
    if rarity == 'MAGIC': base = name
    PRICES = {"Yoke of Suffering": "4-5 div (poe.ninja 4.6)", "Asphyxia's Wrath": "~7 ex", "Coward's Legacy": "~8 chaos", "Heart of the Well": "2.1 div", "Prism of Belief": "Pendiente (variante con +2 a la gema concreta)", "The Flame of Hope": "1.1 div", "Cadiro's Gambit": "4.2 div", "Kalandra's Touch": "34 div"}
    entry = {'slot': slot, 'price': PRICES.get(name, 'rare: ver horquillas' if rarity == 'RARE' else ''), 'rarity': rarity, 'name': name, 'base': base, 'stats': []}
    for idx, l in enumerate(lines):
        if idx < (3 if rarity in ('RARE', 'UNIQUE') else 2) or l.startswith(SKIP) or l.startswith('<'): continue
        clean = re.sub(r'\{[^}]*\}', '', l).strip()
        if not clean: continue
        tag = ','.join(re.findall(r'\{(enchant|rune|fractured|desecrated|crafted|implicit)\}', l))
        # ablate
        nl = [ll for k, ll in enumerate(raw.strip().split('\n')) if ll.strip() != l]
        if clean.startswith('Enemies take') and 'Elemental Ailment type among' in clean:
            nl = [ll for ll in nl if ll.strip() != 'your Ailments on them']; clean = clean + ' your Ailments on them'
        xx = x.replace(raw, '\n'.join(nl) + '\n', 1)
        r = m(xx)
        st = {'stat': clean, 'type': tag or 'explicit', 'dmg_loss_if_removed_pct': round(100 * (1 - r['dmg'] / max(B['dmg'], 1)), 1),
              'ehp_loss_if_removed_pct': round(100 * (1 - r['ehp'] / B['ehp']), 1), 'res_drop_if_removed': round(B['res'] - r['res'], 1)}
        nums = re.findall(r'-?\d+\.?\d*', clean)
        if rarity == 'UNIQUE':
            rg = unique_range(name, clean)
            if rg: st['roll_range'] = ['%s-%s' % t for t in rg]; st['acceptable'] = ['%g-%s' % ((float(a) + float(b)) / 2, b) for a, b in rg]
        elif nums and (st['dmg_loss_if_removed_pct'] > 0.5 or st['ehp_loss_if_removed_pct'] > 0.5 or st['res_drop_if_removed'] > 0):
            st['reference'] = nums; st['acceptable'] = ['%g-%g' % (round(float(n) * 0.85, 1), round(float(n) * 1.2, 1)) for n in nums]
        entry['stats'].append(st)
    entry['stats'].sort(key=lambda s: (-(s['dmg_loss_if_removed_pct'] + 0.7 * s['ehp_loss_if_removed_pct'] + 0.5 * s['res_drop_if_removed'])))
    for k, s in enumerate(entry['stats']): s['priority'] = k + 1
    out['items'].append(entry)
json.dump(out, open(outp, 'w'), indent=1, ensure_ascii=False)
print('done', len(out['items']))
