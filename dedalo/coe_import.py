#!/usr/bin/env python3
"""Convierte el archivo de Craft of Exile (poec_data.json) en los datos de pesos de dedalo_craft.py.

Versión 2 (18/12/2026). Genera en data/:
  - coe_weights.json   {mod_id_PoB: {id_base_CoE: peso}}        afijos normales (prefijo/sufijo)
  - coe_basemap.json   {nombre_base_PoB: id_base_CoE}           a qué grupo de Craft of Exile pertenece cada base
  - desecrated_1.0.json  afijos desecrados por grupo de base CoE (texto, lado, nivel, peso, valores)
  - coe_import_report.json  informe de emparejamiento

Uso: python3 -I coe_import.py poec_data.json

Emparejamiento (en este orden, siempre con el mismo lado y el mismo nivel de tier):
  1) grupo del modificador (modgroup) igual en PoB y en Craft of Exile;
  2) texto normalizado: números -> #, líneas ordenadas (CoE separa con «, » y PoB con « / »);
  3) mismo grupo y mismo número de tiers en esa base: se empareja por orden de tier.
Los pesos de Craft of Exile son ESTIMACIONES de la comunidad (el juego no los publica).
"""
import json, os, re, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')


def norm_line(t):
    t = re.sub(r'\{[^}]*\}', '', t or '')
    t = re.sub(r'[+-]?\(?-?[\d.]+(?:-[\d.]+)?\)?', '#', t)
    t = re.sub(r'[+-]#', '#', t)
    return re.sub(r'\s+', ' ', t).strip().lower()


def norm_pob(md):
    return ' | '.join(sorted(norm_line(x) for x in md.get('_lines', []) if isinstance(x, str)))


def norm_coe(name):
    # CoE: "#% increased Physical Damage, +# to Accuracy Rating" -> partes separadas por ", " antes de mayúscula/#/+
    parts = re.split(r',\s+(?=[#+A-Z])', name or '')
    return ' | '.join(sorted(norm_line(p) for p in parts))


def load_coe(path):
    raw = open(path, encoding='utf-8').read()
    raw = raw[raw.index('{'):]
    return json.loads(raw)


def main(path):
    coe = load_coe(path)
    seq = lambda s: coe[s]['seq'] if isinstance(coe.get(s), dict) and 'seq' in coe[s] else (coe.get(s) or [])
    mgroups = {g['id_mgroup']: g['name_mgroup'] for g in seq('mgroups')}
    cmods = {m['id_modifier']: m for m in seq('modifiers')}
    cbases = {b['id_base']: b['name_base'] for b in seq('bases')}
    tiers = coe['tiers']
    pob = json.load(open(os.path.join(DATA, 'ModItem.json'), encoding='utf-8'))
    pbases = json.load(open(os.path.join(DATA, 'Bases.json'), encoding='utf-8'))

    # --- bases: PoB -> CoE
    basemap = {}
    for bi in seq('bitems'):
        basemap.setdefault(bi['name_bitem'], bi['id_base'])
    pob_names = {b['name'] for b in pbases.values()}

    # --- índice CoE por base: (lado, clave) -> [(ilvl, peso)]
    by_group = defaultdict(list)   # (id_base, side, group) -> [(ilvl, w, id_mod)]
    by_text = defaultdict(list)    # (id_base, side, text) -> [(ilvl, w, id_mod)]
    desecrated = defaultdict(list)
    for id_mod, per_base in tiers.items():
        m = cmods.get(id_mod)
        if not m:
            continue
        side = m.get('affix')
        grp = mgroups.get(m.get('id_mgroup'), '?')
        groups = json.loads(m.get('modgroups') or '[]') or []
        txt = norm_coe(m.get('name_modifier'))
        for id_base, tl in per_base.items():
            for t in tl:
                lv, w = int(t.get('ilvl', 0)), float(t.get('weighting', 0))
                if grp == 'Desecrated':
                    desecrated[id_base].append({'id_coe': id_mod, 'side': side, 'text': m.get('name_modifier'),
                                                'groups': groups, 'level': lv, 'weight': w,
                                                'values': t.get('nvalues'), 'tags': m.get('mtypes')})
                    continue
                if grp != 'Base' or side not in ('prefix', 'suffix'):
                    continue
                for g in groups:
                    by_group[(id_base, side, g)].append((lv, w, id_mod))
                by_text[(id_base, side, txt)].append((lv, w, id_mod))

    # --- emparejar cada afijo de PoB con cada base CoE donde exista
    pob_by_group = defaultdict(list)
    for mid, md in pob.items():
        if md.get('type') in ('Prefix', 'Suffix'):
            pob_by_group[(md['type'].lower(), md.get('group'))].append((md.get('level', 1), mid))
    out = defaultdict(dict)
    stats = defaultdict(int)
    used = set()
    for id_base in cbases:
        for (side, g), lst in pob_by_group.items():
            lst = sorted(lst)
            txt = norm_pob(pob[lst[0][1]])
            cand = by_text.get((id_base, side, txt))
            how = 'texto'
            if not cand:
                # por grupo, solo si en esa base el grupo tiene un único modificador de CoE
                cg = by_group.get((id_base, side, g)) or []
                if len({x[2] for x in cg}) == 1:
                    cand, how = cg, 'grupo'
            if not cand:
                continue
            clv = {}
            for lv, w, idm in cand:
                clv.setdefault(lv, (w, idm))
            matched_here = 0
            for lv, mid in lst:
                if lv in clv:
                    out[mid][id_base] = clv[lv][0]; used.add((clv[lv][1], id_base, lv)); matched_here += 1
            if matched_here < len(lst) and len(set(clv)) == len(lst):
                # mismo número de tiers: por orden
                for (lv, mid), clvl in zip(lst, sorted(clv)):
                    if id_base not in out[mid]:
                        out[mid][id_base] = clv[clvl][0]; used.add((clv[clvl][1], id_base, clvl))
                        stats['por_orden'] += 1
            stats[how] += matched_here

    # --- informe: tiers CoE (Base, prefijo/sufijo) que no se han usado
    unused = defaultdict(int)
    for id_mod, per_base in tiers.items():
        m = cmods.get(id_mod) or {}
        if mgroups.get(m.get('id_mgroup')) != 'Base' or m.get('affix') not in ('prefix', 'suffix'):
            continue
        for id_base, tl in per_base.items():
            for t in tl:
                if (id_mod, id_base, int(t.get('ilvl', 0))) not in used:
                    unused[(cbases.get(id_base, id_base), m.get('name_modifier'))] += 1
    report = {'emparejados': dict(stats), 'tiers_coe_sin_usar': sum(unused.values()),
              'bases_pob_sin_grupo_coe': len([n for n in pob_names if n not in basemap]),
              'ejemplos_sin_usar': sorted(['%s · %s ×%d' % (b, t, n) for (b, t), n in unused.items()])[:300]}
    json.dump(out, open(os.path.join(DATA, 'coe_weights.json'), 'w', encoding='utf-8'))
    json.dump(basemap, open(os.path.join(DATA, 'coe_basemap.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump({'_fuente': 'Craft of Exile poec_data.json (pesos estimados por la comunidad)',
               '_bases': cbases, 'por_base': desecrated},
              open(os.path.join(DATA, 'desecrated_1.0.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(report, open(os.path.join(DATA, 'coe_import_report.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=1)
    print('Afijos PoB con peso: %d · emparejes %s' % (len(out), dict(stats)))
    print('Tiers CoE (afijos normales) sin usar: %d' % report['tiers_coe_sin_usar'])
    print('Afijos desecrados guardados: %d en %d grupos de base' % (sum(map(len, desecrated.values())), len(desecrated)))


if __name__ == '__main__':
    main(sys.argv[1])
