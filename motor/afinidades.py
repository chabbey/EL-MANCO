"""Afinidades de Pale Sovereign's Demand (PoE2 1.0.1). PoB 0.26 no las modela: se inyectan como mods.
Tabla completa (97) en afinidades_1.0.1.json, sacada de poe2db.tw/us/Pale_Sovereigns_Demand el 29/12/2026.
Bono n se concede con n objetos equipados con un mod de esa etiqueta (calibrado: Eryndraloom = juego).
Recuento: si se pasa `cuentas` (p. ej. affinityItems de poe.ninja) se usa tal cual; si no, HEURÍSTICO por texto
de mods explícitos (poe2db: cuentan mods corruptos; NO cuentan runas/aumentos, frascos ni charms)."""
import re, json, os
AFF = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'afinidades_1.0.1.json'), encoding='utf-8'))
TAGRE = {'Fire': r'Fire', 'Cold': r'Cold', 'Lightning': r'Lightning', 'Chaos': r'Chaos|Wither', 'Curse': r'Curse',
         'Physical': r'Physical', 'Minion': r'Minion', 'Life': r'maximum Life|Life Regen|Life Leech|Life per|of Life|Life Recovery',
         'Mana': r'Mana', 'Armour': r'Armour', 'Evasion': r'Evasion', 'Energy Shield': r'Energy Shield',
         'Critical': r'Critical', 'Speed': r'Speed', 'Aura': r'Aura|Presence', 'Attack': r'Attack',
         'Caster': r'Spell|Cast Speed', 'Resistance': r'Resistance', 'Ailment': r'Ailment|Ignite|Shock|Chill|Freeze|Poison|Bleed|Electrocut'}
def _active_items(x):
    items = dict(re.findall(r'<Item id="(\d+)"[^>]*>(.*?)</Item>', x, re.S))
    aid = re.search(r'activeItemSet="(\d+)"', x).group(1)
    act = re.search(r'<ItemSet id="%s"[^>]*>(.*?)</ItemSet>' % aid, x, re.S).group(1)
    out = []
    for iid, slot in re.findall(r'<Slot itemId="(\d+)"[^>]*name="([^"]+)"', act):
        if iid == '0' or 'Swap' in slot or 'Flask' in slot or 'Set 3' in slot or 'Charm' in slot: continue
        L = [l.strip() for l in items[iid].strip().split('\n')]
        k = [i for i, l in enumerate(L) if l.startswith('Implicits:')]
        if not k: continue
        n = int(L[k[0]].split(':')[1]); body = [l for l in L[k[0]+1:] if l and not l.startswith('<') and l != 'Corrupted']
        out.append((slot, [l for l in body[n:] if not l.startswith('{rune}') and not l.startswith('{enchant}')]))
    return out
def lineas(x, cuentas=None):
    """Líneas de mods a inyectar + informe. cuentas: {'fire':4,...} (claves en minúscula) si se conocen."""
    m = [t for t in re.findall(r'<Item id="\d+"[^>]*>(.*?)</Item>', x, re.S) if "Pale Sovereign" in t]
    if not m: return [], []
    used = set(i for i, n in re.findall(r'<Socket itemId="(\d+)" nodeId="(\d+)"/>', x) if i != '0')
    rep, lines = [], []
    its = None
    for t in m:
        for tier, name in re.findall(r'Grants (Lesser|Moderate|Greater) (\w+) Affinity', t):
            key = tier + ' ' + name
            if key not in AFF: rep.append('AFINIDAD DESCONOCIDA: ' + key); continue
            tag, bon = AFF[key]['tag'], AFF[key]['b']
            if cuentas is not None:
                n = cuentas.get(tag.lower(), cuentas.get(tag.lower().replace(' ', ''), 0)); src = 'ninja'
            else:
                its = its or _active_items(x)
                n = sum(1 for s, b in its if any(re.search(TAGRE[tag], l) for l in b)); src = 'heur'
            got = bon[:min(n, len(bon))]; lines += got
            rep.append('%s (%s): %d piezas[%s] -> %d/%d bonos' % (key, tag, n, src, len(got), len(bon)))
        break
    return lines, rep
