#!/usr/bin/env python3
"""DÉDALO — motor de crafteo de Path of Exile 2 (1.0) · versión 2 (18/12/2026).

Comandos: bases, pool, paso, ruta, forja (Forgemark), sangre (Bloodvial), desecrar (huesos + Pozo de las Almas).

Datos:
  - Afijos, tiers, bases y esencias: Path of Building PoE2 0.26.0 (datos extraídos del juego, 1.0).
  - Pesos: Craft of Exile (poec_data.json). Son ESTIMACIONES de la comunidad: el juego no publica pesos.
    Sin ese archivo, el programa NO da probabilidades: solo muestra qué puede salir.

Comandos (ejemplos):
  python3 -I dedalo_craft.py bases --clase Boots --defensa energyshield
  python3 -I dedalo_craft.py pool --item item.txt --lado prefijo --nivel-min 50
  python3 -I dedalo_craft.py paso --item item.txt --accion exalt --omen sinistral --orbe perfect
  python3 -I dedalo_craft.py ruta --item item.txt --objetivo "maximum Mana" --lado prefijo
  python3 -I dedalo_craft.py forja --item item.txt --marcar 4 --material perfect --objetivo "Resistance"
  python3 -I dedalo_craft.py sangre --item item.txt --objetivo "Spellslinger"
  python3 -I dedalo_craft.py desecrar --item item.txt --hueso ancient --omen dextral --objetivo "Level of all Skills"
Reglas del parche y lo que está sin confirmar: data/reglas_crafteo_1.0.json y LEEME.md.
"""
import argparse, json, os, random, re, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')

# Nivel mínimo de modificador de las monedas Greater / Perfect (texto del objeto en 1.0)
MIN_LEVEL = {
    ('transmute', 'greater'): 44, ('transmute', 'perfect'): 70,
    ('augment', 'greater'): 44, ('augment', 'perfect'): 70,
    ('regal', 'greater'): 35, ('regal', 'perfect'): 50,
    ('exalt', 'greater'): 35, ('exalt', 'perfect'): 50,
    ('chaos', 'greater'): 35, ('chaos', 'perfect'): 50,
}

# Clases de objeto -> etiqueta de clase que usa el juego en los modificadores
CLASS_AFFIX_LIMIT = 3  # prefijos y sufijos por defecto en un raro


# ----------------------------------------------------------------- datos
class DB:
    def __init__(self, data_dir=DATA):
        j = lambda n: json.load(open(os.path.join(data_dir, n), encoding='utf-8'))
        self.mods = j('ModItem.json')
        self.bases = j('Bases.json')
        self.essences = j('Essence.json')
        self.desecrated = j('desecrated_1.0.json') if os.path.exists(os.path.join(data_dir, 'desecrated_1.0.json')) else {}
        self.base_by_name = {}
        for bid, b in self.bases.items():
            self.base_by_name.setdefault(b['name'].lower(), (bid, b))
        self.weights = None
        wpath = os.path.join(data_dir, 'coe_weights.json')
        if os.path.exists(wpath):
            self.weights = j('coe_weights.json')  # {mod_id: {id_base_CoE: weight}}
            self.basemap = j('coe_basemap.json')  # {nombre_base_PoB: id_base_CoE}

    def base(self, name):
        r = self.base_by_name.get(name.lower())
        if not r:
            raise SystemExit('Base desconocida: %s' % name)
        return r[1]

    @staticmethod
    def mod_text(m):
        return ' / '.join(x for x in m.get('_lines', []) if isinstance(x, str))

    def spawn_allowed(self, m, tags):
        """Primera etiqueta de weightKey que tenga el objeto decide (regla del juego)."""
        for k, v in zip(m.get('weightKey', []), m.get('weightVal', [])):
            if tags.get(k):
                return v > 0
        return False

    def weight(self, mod_id, base_name):
        if self.weights is None:
            return None
        w = self.weights.get(mod_id, {})
        return w.get(self.basemap.get(base_name, base_name))


# ----------------------------------------------------------------- objeto
class Item:
    def __init__(self, base_name, ilvl, rarity='Rare'):
        self.base_name = base_name
        self.ilvl = ilvl
        self.rarity = rarity
        self.mods = []  # dicts: id, side, level, group, text, flags(set)
        self.max_prefix = CLASS_AFFIX_LIMIT
        self.max_suffix = CLASS_AFFIX_LIMIT
        self.corrupted = False

    def side_mods(self, side):
        return [m for m in self.mods if m['side'] == side]

    def open(self, side):
        lim = self.max_prefix if side == 'Prefix' else self.max_suffix
        if self.rarity == 'Magic':
            lim = 1
        return lim - len(self.side_mods(side))

    def groups(self):
        return {m['group'] for m in self.mods}

    def has_desecrated(self):
        return any('desecrated' in m['flags'] for m in self.mods)

    def copy(self):
        it = Item(self.base_name, self.ilvl, self.rarity)
        it.mods = [dict(m, flags=set(m['flags'])) for m in self.mods]
        it.max_prefix, it.max_suffix, it.corrupted = self.max_prefix, self.max_suffix, self.corrupted
        return it

    def describe_numbered(self):
        out = ['%s  (ilvl %d, %s)' % (self.base_name, self.ilvl, self.rarity)]
        for i, m in enumerate(self.mods, 1):
            fl = (' [' + ','.join(sorted(m['flags'])) + ']') if m['flags'] else ''
            out.append('  %d) %-6s L%-3s %s%s' % (i, m['side'][:6], m['level'], m['text'], fl))
        out.append('  Huecos libres: %d prefijo(s), %d sufijo(s)' % (self.open('Prefix'), self.open('Suffix')))
        return '\n'.join(out)

    def describe(self):
        out = ['%s  (ilvl %d, %s)' % (self.base_name, self.ilvl, self.rarity)]
        for m in self.mods:
            fl = (' [' + ','.join(sorted(m['flags'])) + ']') if m['flags'] else ''
            out.append('  %-6s L%-3s %s%s' % (m['side'][:6], m['level'], m['text'], fl))
        out.append('  Huecos libres: %d prefijo(s), %d sufijo(s)' % (self.open('Prefix'), self.open('Suffix')))
        return '\n'.join(out)


HEADER_RE = re.compile(r'\{ (?P<kind>Crafted |Desecrated |Fractured )?(?P<side>Prefix|Suffix) Modifier "(?P<affix>[^"]+)"(?: \(Tier: (?P<tier>\d+)\))?')


def parse_item_text(db, text):
    """Lee el texto copiado del juego (Ctrl+Alt+C) y lo convierte en un Item."""
    lines = [l.rstrip() for l in text.splitlines()]
    rarity = next((l.split(':', 1)[1].strip() for l in lines if l.startswith('Rarity:')), 'Rare')
    ilvl = int(next((l.split(':', 1)[1] for l in lines if l.startswith('Item Level:')), '1'))
    # nombre de la base: la línea después del nombre del raro (o la primera tras Rarity en mágicos/normales)
    idx = next(i for i, l in enumerate(lines) if l.startswith('Rarity:'))
    cand = [l for l in lines[idx + 1:idx + 3] if l and not l.startswith('--')]
    base_name = None
    for c in reversed(cand):
        if c.lower() in db.base_by_name:
            base_name = c
            break
    if base_name is None:
        for c in cand:  # mágicos: el nombre contiene la base
            for bn in sorted(db.base_by_name, key=len, reverse=True):
                if bn in c.lower():
                    base_name = db.base_by_name[bn][1]['name']
                    break
            if base_name:
                break
    if base_name is None:
        raise SystemExit('No reconozco la base del objeto.')
    it = Item(base_name, ilvl, rarity.title())
    tags = db.base(base_name).get('tags', {})
    unknown = []
    for i, l in enumerate(lines):
        m = HEADER_RE.search(l)
        if not m:
            continue
        side = m.group('side')
        affix = m.group('affix')
        kind = (m.group('kind') or '').strip().lower()
        stat = lines[i + 1].strip() if i + 1 < len(lines) else ''
        cands = [(mid, md) for mid, md in db.mods.items() if md.get('affix') == affix and md.get('type') == side]
        best = None
        for mid, md in cands:
            if db.spawn_allowed(md, tags):
                best = (mid, md)
                break
        if best is None and cands:
            best = cands[0]
        flags = set()
        if kind == 'crafted':
            flags.add('crafted')
        if kind == 'desecrated':
            flags.add('desecrated')
        if kind == 'fractured':
            flags.add('fractured')
        if best:
            mid, md = best
            it.mods.append({'id': mid, 'side': side, 'level': md.get('level'), 'group': md.get('group'),
                            'text': stat or db.mod_text(md), 'flags': flags})
        else:
            unknown.append(affix)
            it.mods.append({'id': None, 'side': side, 'level': None, 'group': 'DESCONOCIDO:' + affix,
                            'text': stat, 'flags': flags | {'sin_datos'}})
    for l in lines:
        if l.strip() == 'Corrupted':
            it.corrupted = True
    return it, unknown


# ----------------------------------------------------------------- reglas
def pool(db, item, side=None, min_level=0, homogenising=False):
    """Modificadores que pueden salir en el objeto. Devuelve [(mod_id, mod, peso o None)]."""
    tags = db.base(item.base_name).get('tags', {})
    have = item.groups()
    have_tags = set()
    for m in item.mods:
        if m['id']:
            have_tags |= set(db.mods[m['id']].get('modTags', []))
    out = []
    for mid, md in db.mods.items():
        s = md.get('type')
        if s not in ('Prefix', 'Suffix'):
            continue
        if side and s != side:
            continue
        if item.open(s) <= 0:
            continue
        lvl = md.get('level', 1)
        if lvl > item.ilvl or lvl < min_level:
            continue
        if md.get('group') in have:
            continue
        if not db.spawn_allowed(md, tags):
            continue
        if homogenising and not (set(md.get('modTags', [])) & have_tags):
            continue
        out.append((mid, md, db.weight(mid, item.base_name)))
    return out


def distribution(entries):
    """Probabilidad exacta de cada resultado si hay pesos. None si falta algún peso."""
    if any(w is None for _, _, w in entries):
        return None
    tot = sum(w for _, _, w in entries)
    return [(mid, md, w / tot if tot else 0) for mid, md, w in entries]


def removable(item, side=None, only_desecrated=False):
    return [m for m in item.mods
            if 'fractured' not in m['flags']
            and (side is None or m['side'] == side)
            and (not only_desecrated or 'desecrated' in m['flags'])]


def lowest_level(item):
    mods = removable(item)
    if not mods:
        return []
    lo = min(m['level'] or 0 for m in mods)
    return [m for m in mods if (m['level'] or 0) == lo]


# ----------------------------------------------------------------- presentación
def group_by_family(entries):
    fam = defaultdict(list)
    for mid, md, w in entries:
        fam[(md.get('type'), md.get('group'))].append((mid, md, w))
    return fam


def print_pool(db, item, entries, title):
    print(title)
    dist = distribution(entries)
    fam = group_by_family(dist if dist else entries)
    rows = []
    for (s, g), lst in fam.items():
        lst.sort(key=lambda x: -(x[1].get('level') or 0))
        top = lst[0][1]
        p = sum(x[2] for x in lst) if dist else None
        rows.append((p, s, g, len(lst), top))
    rows.sort(key=lambda r: (-(r[0] or 0), r[1], r[2]))
    for p, s, g, n, top in rows:
        ptxt = ('%6.2f%%' % (100 * p)) if p is not None else '   ---'
        print('  %s  %-6s %-38s %d tier(s); mejor: %s (L%s)' % (ptxt, s, g[:38], n, db.mod_text(top), top.get('level')))
    if dist is None:
        print('\n  SIN PESOS: falta coe_weights.json (Craft of Exile). No se calculan probabilidades.')
    print('  Familias posibles: %d · tiers posibles: %d' % (len(rows), len(entries)))


# ----------------------------------------------------------------- comandos
def cmd_bases(db, a):
    rows = []
    for bid, b in db.bases.items():
        if a.clase and b.get('type', '').lower() != a.clase.lower():
            continue
        arm = b.get('armour', {}) or {}
        val = arm.get({'energyshield': 'EnergyShield', 'armour': 'Armour', 'evasion': 'Evasion', 'ward': 'Ward'}.get(a.defensa, ''), 0) if a.defensa else 0
        if a.defensa and not val:
            continue
        req = b.get('req', {}) or {}
        rows.append((val, b['name'], req.get('level', 0), {k: v for k, v in req.items() if k != 'level'}, b.get('implicit', '')))
    rows.sort(key=lambda r: (-r[0], -r[2]))
    for r in rows[:a.top]:
        print('%5s  %-34s nivel %-3s %-22s %s' % (r[0] or '', r[1], r[2], r[3] or '', r[4] or ''))


def load_item(db, a):
    if a.item:
        it, unk = parse_item_text(db, open(a.item, encoding='utf-8').read())
        if unk:
            print('AVISO: afijos sin datos en PoB2:', ', '.join(unk))
        return it
    it = Item(a.base, a.ilvl)
    return it


def cmd_pool(db, a):
    it = load_item(db, a)
    print(it.describe())
    side = {'prefijo': 'Prefix', 'sufijo': 'Suffix'}.get(a.lado)
    entries = pool(db, it, side, a.nivel_min, a.homogenising)
    print_pool(db, it, entries, '\nPueden salir (%s, nivel mínimo %d):' % (a.lado or 'ambos', a.nivel_min))


def cmd_paso(db, a):
    it = load_item(db, a)
    print(it.describe())
    side = {'sinistral': 'Prefix', 'dextral': 'Suffix'}.get(a.omen)
    minl = MIN_LEVEL.get((a.accion, a.orbe), 0)
    if a.accion in ('exalt', 'regal', 'augment'):
        entries = pool(db, it, side, minl, a.omen == 'homogenising')
        print_pool(db, it, entries, '\n%s %s%s añade uno de:' % (a.orbe or 'normal', a.accion, (' + Omen ' + a.omen) if a.omen else ''))
        print('\n  Riesgo para lo actual: ninguno (solo añade).')
    elif a.accion in ('chaos', 'annul'):
        if a.omen == 'whittling':
            rem = lowest_level(it)
            print('\nQuita (Omen of Whittling, el de menor nivel):', [m['text'] for m in rem],
                  '(si hay empate, el juego elige entre ellos; no verificado cómo)' if len(rem) > 1 else '')
        else:
            rem = removable(it, side)
            print('\nQuita UNO al azar entre %d (probabilidad igual para cada uno; regla del juego):' % len(rem))
            for m in rem:
                print('   %5.1f%%  %s' % (100 / len(rem), m['text']))
        if a.accion == 'chaos':
            print('\nDespués añade un modificador nuevo (de cualquier lado con hueco, nivel mínimo %d).' % minl)
    else:
        print('Acción no soportada en «paso»:', a.accion)


def cmd_ruta(db, a):
    """Evalúa rutas estándar para conseguir un modificador objetivo sin quitar lo que hay."""
    it = load_item(db, a)
    print(it.describe())
    pat = re.compile(a.objetivo, re.I)
    side = {'prefijo': 'Prefix', 'sufijo': 'Suffix'}.get(a.lado)
    routes = []
    for orbe in ('normal', 'greater', 'perfect'):
        minl = MIN_LEVEL.get(('exalt', orbe), 0)
        omen = {'Prefix': 'sinistral', 'Suffix': 'dextral'}.get(side)
        ent = pool(db, it, side, minl)
        dist = distribution(ent)
        hits = [e for e in ent if pat.search(db.mod_text(e[1]))]
        if not hits:
            routes.append(('Exalted %s%s' % (orbe, (' + Omen of %s Exaltation' % omen.title()) if omen else ''), 'no puede salir', None))
            continue
        if dist is None:
            routes.append(('Exalted %s%s' % (orbe, (' + Omen of %s Exaltation' % omen.title()) if omen else ''),
                           '%d de %d tiers posibles cumplen' % (len(hits), len(ent)), None))
        else:
            p = sum(pr for mid, md, pr in dist if pat.search(db.mod_text(md)))
            routes.append(('Exalted %s%s' % (orbe, (' + Omen of %s Exaltation' % omen.title()) if omen else ''),
                           'un solo intento (no se deshace)', p))
    print('\nRutas evaluadas para «%s»:' % a.objetivo)
    for name, note, p in routes:
        ptxt = ('%.2f%%' % (100 * p)) if p is not None else 'sin pesos'
        print('  - %-55s %-12s %s' % (name, ptxt, note))
    print('\n  Otras rutas: «forja» (Forgemark, deja el afijo fracturado) y «desecrar» (3 opciones en el Pozo; '
          'pesos no publicados, se dan escenarios).')


# ----------------------------------------------------------------- 1.0: clases poe2db, Forgemarks, Bloodmarks, desecración
TYPE_CLASS = {'Amulet': 'Amulets', 'Ring': 'Rings', 'Belt': 'Belts', 'Staff': 'Staves', 'Wand': 'Wands',
              'Focus': 'Foci', 'Sceptre': 'Sceptres', 'Quiver': 'Quivers', 'Bow': 'Bows', 'Crossbow': 'Crossbows',
              'Claw': 'Claws', 'Dagger': 'Daggers', 'Flail': 'Flails', 'Spear': 'Spears', 'Talisman': 'Talismans',
              'Trap': 'Traps', 'One Hand Axe': 'One_Hand_Axes', 'Two Hand Axe': 'Two_Hand_Axes',
              'One Hand Mace': 'One_Hand_Maces', 'Two Hand Mace': 'Two_Hand_Maces',
              'One Hand Sword': 'One_Hand_Swords', 'Two Hand Sword': 'Two_Hand_Swords',
              'Body Armour': 'Body_Armours', 'Boots': 'Boots', 'Gloves': 'Gloves', 'Helmet': 'Helmets'}
SLOT_GROUP = {'weapon': 'arma', 'jewellery': 'joyería', 'armour': 'armadura', 'offhand': 'mano secundaria'}


def poe2db_class(db, base_name):
    """Clase de poe2db (datos v1.1) que corresponde a una base de PoB."""
    b = db.base(base_name)
    t, tags = b.get('type'), b.get('tags', {})
    if t == 'Staff' and 'quarterstaff' in base_name.lower():
        return 'Quarterstaves'
    if t == 'Shield':
        for tag, cls in (('buckler', 'Bucklers'), ('str_dex_shield', 'Targes'), ('str_int_shield', 'Crest_Shields'),
                         ('str_shield', 'Tower_Shields')):
            if tags.get(tag):
                return cls
    cls = TYPE_CLASS.get(t)
    if cls in ('Body_Armours', 'Boots', 'Gloves', 'Helmets'):
        for k in ('str_dex_int', 'str_dex', 'str_int', 'dex_int', 'str', 'dex', 'int'):
            if tags.get(k + '_armour'):
                return '%s_%s' % (cls, k)
    return cls


def load_poe2db(db):
    if getattr(db, 'p2', None) is None:
        cands = [os.path.join(DATA, 'poe2db_1.0.json')] + sorted(
            os.path.join(DATA, f) for f in os.listdir(DATA) if f.startswith('poe2_craft_data_v1.1'))
        path = next((c for c in cands if os.path.exists(c)), None)
        db.p2 = json.load(open(path, encoding='utf-8')) if path else {}
    return db.p2


def class_mods(db, base_name, domain):
    p2 = load_poe2db(db)
    c = (p2.get('classes') or {}).get(poe2db_class(db, base_name) or '', {})
    return c, [m for m in c.get('mods', []) if m.get('domain') == domain]


def pick_mods(item, spec):
    """--marcar acepta números de línea (1,2) o un texto/regex del afijo."""
    out = []
    for part in [x.strip() for x in spec.split(',') if x.strip()]:
        if part.isdigit():
            out.append(item.mods[int(part) - 1])
        else:
            rx = re.compile(part, re.I)
            hit = [m for m in item.mods if rx.search(m['text'] or '')]
            if not hit:
                raise SystemExit('No encuentro en el objeto un afijo que case con «%s».' % part)
            out.append(hit[0])
    return out


def fill_one(db, item, side, minl, rng):
    ent = pool(db, item, side, minl)
    if not ent:
        return None
    if any(w is None for _, _, w in ent):
        ws = [1.0] * len(ent)  # sin pesos: uniforme (solo para la simulación, se avisa)
    else:
        ws = [w for _, _, w in ent]
    mid, md, _ = rng.choices(ent, weights=ws)[0]
    return {'id': mid, 'side': md['type'], 'level': md.get('level'), 'group': md.get('group'),
            'text': db.mod_text(md), 'flags': {'fractured'}}


def cmd_forja(db, a):
    """Forgemark + Mesa del Maestro Forjador (liga Conquerors of Wraeclast, 1.0)."""
    it = load_item(db, a)
    print(it.describe_numbered())
    if any('fractured' in m['flags'] for m in it.mods):
        raise SystemExit('\nNo se puede poner Forgemark: el objeto ya tiene un modificador fracturado (regla del juego).')
    marks = pick_mods(it, a.marcar)
    minl = {'normal': 0, 'greater': 35, 'perfect': 50}.get(a.material, 0)
    if a.material == 'mejora':
        if it.ilvl > 35:
            raise SystemExit('Upgrading Forgemark (Sanguar Resin/Thread/Oil): solo objetos de nivel 35 o menos.')
        print('\nUpgrading Forgemark: cada afijo marcado sube 1 tier (no cambia de familia):')
        for m in marks:
            same = sorted((md.get('level', 0), mid) for mid, md in db.mods.items()
                          if md.get('group') == m['group'] and md.get('type') == m['side'] and md.get('level', 0) <= it.ilvl)
            nxt = [x for x in same if x[0] > (m['level'] or 0)]
            print('  %s  ->  %s' % (m['text'], db.mod_text(db.mods[nxt[0][1]]) if nxt else 'ya es el tier más alto posible a este nivel'))
        return
    base = it.copy()
    base.mods = [m for m in it.mods if m not in marks]
    sides = [m['side'] for m in marks]
    pat = re.compile(a.objetivo, re.I) if a.objetivo else None
    print('\nForgemark %s en %d afijo(s): %s' % (a.material, len(marks), ' | '.join(m['text'] for m in marks)))
    print('Nivel mínimo del modificador nuevo: %d. Cada nuevo afijo queda FRACTURADO.' % minl)
    print('Lado del afijo nuevo: %s (poe2crafting.com 15/12: conserva el lado).' %
          ('el mismo que el marcado' if a.lado_forja == 'igual' else 'cualquier lado con hueco'))
    if len(marks) == 1 and a.lado_forja == 'igual':
        ent = pool(db, base, sides[0], minl)
        print_pool(db, base, ent, '\nPuede salir (%s):' % sides[0])
        dist = distribution(ent)
        if pat and dist:
            p = sum(pr for _, md, pr in dist if pat.search(db.mod_text(md)))
            print('\n  P(«%s») en un intento: %.2f%%  ->  intentos esperados: %s' % (a.objetivo, 100 * p, ('%.0f' % (1 / p)) if p else 'imposible'))
        return
    rng = random.Random(a.semilla)
    hits, n = 0, a.simulaciones
    fam = defaultdict(int)
    for _ in range(n):
        cur = base.copy()
        order = list(sides)
        rng.shuffle(order)
        for s in order:
            side = s if a.lado_forja == 'igual' else None
            nm = fill_one(db, cur, side, minl, rng)
            if nm:
                cur.mods.append(nm)
                fam[nm['group']] += 1
        if pat and any(pat.search(m['text']) for m in cur.mods if 'fractured' in m['flags']):
            hits += 1
    print('\nSimulación (%d repeticiones). Familias nuevas más frecuentes:' % n)
    for g, c in sorted(fam.items(), key=lambda x: -x[1])[:15]:
        print('  %6.2f%%  %s' % (100 * c / n, g))
    if pat:
        p = hits / n
        print('\n  P(al menos un «%s» fracturado): %.2f%%  ->  intentos esperados: %s' % (a.objetivo, 100 * p, ('%.0f' % (1 / p)) if p else '>%d' % n))


def cmd_sangre(db, a):
    """Bloodvial: Bloodmark en un sufijo; al reforjar sale un modificador Bloodforged de la clase."""
    it = load_item(db, a)
    c, pool_b = class_mods(db, it.base_name, 'bloodmark')
    vial = {'weapon': 'Bloodvial of Komaki', 'armour': 'Bloodvial of Eldra',
            'jewellery': 'Bloodvial of Rithva (amuleto/anillo) o Bloodvial of Sevira (amuleto/cinturón)'}.get(c.get('slot'), '—')
    print('Bloodvial para esta base: %s. Solo sustituye un SUFIJO; máximo 1 Bloodmark por objeto.' % vial)
    if not pool_b:
        print('Sin datos de modificadores Bloodforged para esta clase (%s).' % poe2db_class(db, it.base_name))
        return
    pat = re.compile(a.objetivo, re.I) if a.objetivo else None
    print('Modificadores Bloodforged posibles (%d). Pesos NO publicados: se asume igual probabilidad (CONDICIONAL):' % len(pool_b))
    print('(Parche 1.0.0c: el de «Opening Blows Leech» vale 30%, no 1%; los datos de poe2db del 17/12 son anteriores.)')
    for m in pool_b:
        print('  %5.1f%%  %s' % (100 / len(pool_b), m['tiers'][0]['text'] if m.get('tiers') else m['text_pattern']))
    if pat:
        h = sum(1 for m in pool_b if pat.search(' '.join(t['text'] for t in m.get('tiers', [])) or m['text_pattern']))
        print('\n  P(«%s»): %.1f%% (supuesto de pesos iguales)' % (a.objetivo, 100 * h / len(pool_b)))


def cmd_desecrar(db, a):
    """Hueso abisal + revelado en el Pozo de las Almas (3 opciones, eliges 1)."""
    it = load_item(db, a)
    print(it.describe_numbered())
    if it.has_desecrated():
        raise SystemExit('\nYa tiene un modificador desecrado: no se puede desecrar otra vez (regla del juego).')
    c, exclusive = class_mods(db, it.base_name, 'desecrated')
    if a.hueso == 'gnawed' and it.ilvl > 64:
        raise SystemExit('Gnawed: solo objetos de nivel 64 o menos.')
    minl = 40 if a.hueso == 'ancient' else 0
    side = {'sinistral': 'Prefix', 'dextral': 'Suffix'}.get(a.omen)
    if side is None:
        opens = [s for s in ('Prefix', 'Suffix') if it.open(s) > 0]
        if len(opens) == 1:
            side = opens[0]
    faction = {'liege': 'amanamu', 'sovereign': 'ulaman', 'blackblooded': 'kurgal'}.get(a.omen)
    print('\nHueso: %s (nivel mínimo de modificador %d). Lado: %s.' % (a.hueso, minl, side or 'sin fijar (usa Omen de Necromancy)'))
    if it.open('Prefix') <= 0 and it.open('Suffix') <= 0:
        print('Objeto lleno: el hueso QUITA un afijo al azar (probabilidad igual) antes de añadir el desecrado.')
    pat = re.compile(a.objetivo, re.I) if a.objetivo else None
    sides = [side] if side else ['Prefix', 'Suffix']
    exc = [m for m in exclusive if m['side'].title() in sides and (not faction or m.get('faction') == faction)]
    norm = [] if faction else [(md, w) for _, md, w in pool(db, it, side, minl)]
    n_opts = 6 if a.echoes else 3
    print('\nEl juego enseña 3 opciones y eliges una%s. Lo que NO está publicado (ni GGG, ni poe2db, ni Craft of Exile):' %
          (' (Omen of Abyssal Echoes: una segunda tanda, puedes elegir de las dos)' if a.echoes else ''))
    print('  qué peso tiene cada opción y en qué proporción mezcla afijos normales con los exclusivos (Amanamu/Kurgal/Ulaman).')
    print('  Por eso se dan DOS escenarios (CONDICIONAL):')
    def p_any(items, k):
        # probabilidad de que al menos una de k opciones distintas (sin repetir) cumpla, pesos dados
        tot = sum(w for _, w in items)
        good = sum(w for t, w in items if pat and pat.search(t))
        if not tot or not good:
            return 0.0
        # aproximación por muestreo sin reemplazo
        rng = random.Random(1)
        hit = 0
        for _ in range(20000):
            pool_ = list(items)
            got = False
            for _ in range(min(k, len(pool_))):
                i = rng.choices(range(len(pool_)), weights=[w for _, w in pool_])[0]
                if pat.search(pool_[i][0]):
                    got = True
                    break
                pool_.pop(i)
            hit += got
        return hit / 20000
    exc_items = [(' '.join(t['text'] for t in m.get('tiers', [])) or m['text_pattern'], 1.0) for m in exc]
    fam_norm = defaultdict(float)
    for md, w in norm:
        fam_norm[db.mod_text(md)] += (w if w is not None else 1.0)
    avg = (sum(fam_norm.values()) / len(fam_norm)) if fam_norm else 1.0
    mix = [(t, w) for t, w in fam_norm.items()] + [(t, avg) for t, _ in exc_items]
    print('\n  A) Solo exclusivos de facción (%d posibles, pesos iguales):' % len(exc_items))
    if pat:
        print('     P(«%s» entre las %d opciones) = %.1f%%' % (a.objetivo, n_opts, 100 * p_any(exc_items, n_opts)))
    else:
        for t, _ in exc_items[:40]:
            print('     - %s' % t)
    if not faction:
        print('  B) Afijos normales de la base (pesos de Craft of Exile) + exclusivos (peso medio): %d opciones posibles' % len(mix))
        if pat:
            print('     P(«%s» entre las %d opciones) = %.1f%%' % (a.objetivo, n_opts, 100 * p_any(mix, n_opts)))
    else:
        print('  Omen de facción (%s): fuerza un afijo de %s; la mezcla normal no aplica.' % (a.omen, faction.title()))
    print('\n  El desecrado NO se puede fracturar. Omen of Light: el siguiente Annulment solo quita desecrados (para repetir).')


def cmd_bucle(db, a):
    """Repetir un desecrado: tapar el malo con una marca (Lolcohol, 18/12) frente a Omen of Light + Annulment."""
    ph = a.p / 100.0
    if not 0 < ph <= 1:
        raise SystemExit('--p es la probabilidad (en %) de que el afijo buscado salga entre las opciones de UN revelado.')
    base = a.precio_hueso + a.precio_omen          # hueso + Omen de Necromancy por revelado
    marca = base + a.precio_marca                  # cada repetición: marca encima del malo + nuevo hueso/omen
    luz = base + a.precio_light + a.precio_annul   # cada repetición: Light + Annulment + nuevo hueso/omen
    n = 1 / ph
    print('Probabilidad por revelado: %.1f%% -> revelados esperados: %.1f' % (100 * ph, n))
    for k in (1, 3, 5, 10):
        print('  P(acertar en %2d revelados): %.0f%%' % (k, 100 * (1 - (1 - ph) ** k)))
    print('\nCoste esperado (en la moneda que uses para los precios):')
    print('  Con marcas (Komaki/Sanguine encima del malo): %.2f' % (base + (n - 1) * marca))
    print('  Con Omen of Light + Annulment:               %.2f' % (base + (n - 1) * luz))
    print('\nReglas (CONOCIMIENTO.md): las marcas ocupan el hueco; con el objeto lleno, el hueso quita un afijo al azar')
    print('del lado de la Necromancy (CONDICIONAL; puede llevarse una marca o un afijo bueno). Las marcas que queden se revelan')
    print('FRACTURADAS en la mesa (Bloodforged con Bloodvial; afijo normal de nivel 35+/50+ con Greater/Perfect).')
    print('El desecrado no se puede fracturar. Una sola reforja por objeto: después ya no admite marcas.')


def main():
    ap = argparse.ArgumentParser(description='Dédalo — motor de crafteo PoE2 1.0')
    sp = ap.add_subparsers(dest='cmd', required=True)
    b = sp.add_parser('bases'); b.add_argument('--clase'); b.add_argument('--defensa'); b.add_argument('--top', type=int, default=15)
    pb = sp.add_parser('bucle')
    pb.add_argument('--p', type=float, required=True, help='%% de que salga lo buscado en un revelado (ver «desecrar»)')
    pb.add_argument('--precio-marca', type=float, default=1.0); pb.add_argument('--precio-hueso', type=float, default=0.2)
    pb.add_argument('--precio-omen', type=float, default=0.3); pb.add_argument('--precio-light', type=float, default=2.0)
    pb.add_argument('--precio-annul', type=float, default=0.27)
    for name in ('pool', 'paso', 'ruta', 'forja', 'sangre', 'desecrar'):
        p = sp.add_parser(name)
        p.add_argument('--item', help='archivo con el texto del objeto copiado del juego')
        p.add_argument('--base'); p.add_argument('--ilvl', type=int, default=82)
        p.add_argument('--lado', choices=['prefijo', 'sufijo'])
        p.add_argument('--nivel-min', type=int, default=0)
        p.add_argument('--homogenising', action='store_true')
        if name == 'paso':
            p.add_argument('--accion', required=True, choices=['exalt', 'regal', 'augment', 'chaos', 'annul'])
            p.add_argument('--omen', choices=['sinistral', 'dextral', 'whittling', 'homogenising'])
            p.add_argument('--orbe', choices=['normal', 'greater', 'perfect'], default='normal')
        if name == 'ruta':
            p.add_argument('--objetivo', required=True, help='texto o regex del modificador buscado')
        if name == 'forja':
            p.add_argument('--marcar', required=True, help='afijos a marcar: números de línea (1,3) o texto')
            p.add_argument('--material', choices=['normal', 'greater', 'perfect', 'mejora'], default='normal',
                           help='normal=Crimson Iron/Scarlet Hide/Vermilion Gold; greater=Sanguine/Incurable/Auric; '
                                'perfect=Sovereign/Undying/Eternal; mejora=Sanguar (sube 1 tier, ilvl<=35)')
            p.add_argument('--lado-forja', choices=['igual', 'libre'], default='igual')
            p.add_argument('--objetivo'); p.add_argument('--simulaciones', type=int, default=20000)
            p.add_argument('--semilla', type=int, default=7)
        if name == 'sangre':
            p.add_argument('--objetivo')
        if name == 'desecrar':
            p.add_argument('--hueso', choices=['gnawed', 'preserved', 'ancient'], default='preserved')
            p.add_argument('--omen', choices=['sinistral', 'dextral', 'liege', 'sovereign', 'blackblooded'])
            p.add_argument('--echoes', action='store_true', help='Omen of Abyssal Echoes (segunda tanda de 3)')
            p.add_argument('--objetivo')
    a = ap.parse_args()
    db = DB()
    {'bases': cmd_bases, 'pool': cmd_pool, 'paso': cmd_paso, 'ruta': cmd_ruta, 'forja': cmd_forja,
     'sangre': cmd_sangre, 'desecrar': cmd_desecrar, 'bucle': cmd_bucle}[a.cmd](db, a)


if __name__ == '__main__':
    main()
