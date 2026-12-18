"""Optimizador de árbol de Minos, con perfiles y con la capa de correcciones.

Perfiles:
  dano        -> máximo daño real (sapos), sin bajar la vida efectiva más de un 5%
  defensa     -> máxima vida efectiva (EHP), sin bajar el daño más de un 5%
  equilibrado -> máximo de raíz(daño x EHP), relativo a la build de partida

Restricciones siempre: resistencias elementales >= 75 (o las de partida), caos
no peor que la partida, requisitos de atributos cubiertos, Spirit >= 0,
mismo número de puntos. Los nodos de set de armas, la ascendencia y los huecos de joya
(su valor depende de la joya, que el motor no conoce) no se tocan.

Daño = Dark Consequences + Doom Blast + Power Siphon (sin «Culling»), sin
Despair, con «habilidad disparada hace poco» activado (los sapos se disparan
solos). Whispers of the Flesh no cambia entre variantes (es ascendencia), así
que no afecta a la comparación; se aplica al informar.

Búsqueda: intercambios. Quita k nodos hoja de menor valor (k = 1..4) y
rellena esos k puntos con lo que más rinde por punto; acepta si mejora.
Repite hasta que ningún intercambio mejore. Es reanudable: guarda el
estado tras cada mejora y se puede volver a lanzar con un tope de tiempo.

Uso: python3 optimizador.py PERFIL base.xml prefijo_salida segundos
"""
import sys, json, time, os, re, math
sys.path.insert(0, '/home/claude/study/plus25')
from sess import *

PERFIL, BASE, OUT, TLIM = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
T0 = time.time()
SAPOS = ('Dark Consequences', 'Doom Blast', 'Power Siphon')
BASEXML = open(BASE, encoding='utf-8').read()
LOCK = set(int(n) for m in re.finditer(r'<WeaponSet\d nodes="([^"]*)"', BASEXML) for n in m.group(1).split(',') if n)

eng.rt.execute(r'''
function o_grpOn(n,on) for _,g in ipairs(build.skillsTab.socketGroupList) do for _,gm in ipairs(g.gemList) do if gm.nameSpec==n then g.enabled=on end end end end
function o_cfg(k,v) build.configTab.input[k]=v; build.configTab:BuildModList() end
''')
S = Sess(); S.tinit()
G = eng.rt.globals()

def cargar(xml):
    S.load(xml); G.o_grpOn('Despair', False); G.o_cfg('conditionTriggeredSkillRecently', True)

def medir():
    c = S.calc(); o = G.build.calcsTab.mainOutput
    c['dps'] = sum((s.dps or 0) for s in o.SkillDPS.values() if s.name in SAPOS)
    return c

def deficit(c): return max(0, c['rdex'] - c['dex']) + max(0, c['rint'] - c['int']) + max(0, c['rstr'] - c['str'])

cargar(BASEXML); B = medir()
def valido(c):
    return (min(c['fr'], c['cr'], c['lr']) >= min(75, min(B['fr'], B['cr'], B['lr'])) and c['xr'] >= min(B['xr'], 75) - 0.1
            and deficit(c) <= deficit(B) and c['spirit'] >= 0
            and (PERFIL != 'dano' or c['ehp'] >= B['ehp'] * 0.95)
            and (PERFIL != 'defensa' or c['dps'] >= B['dps'] * 0.95))
def score(c):
    if PERFIL == 'dano': return c['dps']
    if PERFIL == 'defensa': return c['ehp']
    return math.sqrt((c['dps'] / B['dps']) * (c['ehp'] / B['ehp']))

# reanudar
st = {'base': {k: B[k] for k in ('dps', 'ehp', 'life', 'mana')}, 'cambios': [], 'fallidos': [], 'terminado': False}
if os.path.exists(OUT + '.xml') and os.path.exists(OUT + '.json'):
    cargar(open(OUT + '.xml', encoding='utf-8').read()); st = json.load(open(OUT + '.json'))
    if st.get('terminado'): print('ya terminado'); sys.exit()
BUDGET = S.count()
def nombre(i): n = G.build.spec.nodes[i]; return n.dn if n else str(i)

RANK = {}
def candidatos(room):
    fr = [o for o in S.frontier(4) if not o['attr'] and o['kind'] != 'Socket' and o['dist'] <= room
          and (o['dist'] == 1 or o['kind'] in ('Notable', 'Keystone'))]
    if RANK:
        top = set(sorted(RANK, key=lambda k: -RANK[k])[:50])
        fr = [o for o in fr if o['id'] in top or o['id'] not in RANK]
    return fr

def guardar():
    open(OUT + '.xml', 'w', encoding='utf-8').write(S.save()); json.dump(st, open(OUT + '.json', 'w'), indent=0, ensure_ascii=False)

def intento(k, salto):
    """quita k hojas (saltándose las 'salto' primeras opciones de la primera) y rellena k puntos."""
    c0 = medir(); s0 = score(c0); quitados = []
    for j in range(k):
        hojas = [l for l in S.leaves() if l['id'] not in LOCK and l['kind'] != 'Socket' and l['name'] != 'Jewel Socket']
        val = []
        for l in hojas:
            S.setmany([l['id']], False); val.append((s0 - score(medir()), l)); S.setmany([l['id']], True)
        val.sort(key=lambda x: x[0])
        idx = salto if j == 0 else 0
        if idx >= len(val): break
        l = val[idx][1]; S.setmany([l['id']], False); quitados.append(l['id'])
    puestos = []
    while S.count() < BUDGET and time.time() - T0 < TLIM:
        room = BUDGET - S.count(); cur = score(medir()); best = None
        for o in candidatos(room):
            if o['id'] in quitados and len(o['path']) == 1: continue
            S.setmany(o['path'], True); c = medir(); S.setmany(o['path'], False)
            g = (score(c) - cur) / max(abs(cur), 1e-9) / o['dist']; RANK[o['id']] = g
            if valido(c) and (not best or g > best[0]): best = (g, o)
        if not best: break
        S.setmany(best[1]['path'], True); puestos += best[1]['path']
    c1 = medir()
    if S.count() == BUDGET and valido(c1) and score(c1) > s0 * 1.0005:
        return True, quitados, puestos, c0, c1
    S.setmany(puestos, False); S.setmany(quitados, True)
    return False, quitados, puestos, c0, c1

while time.time() - T0 < TLIM:
    mejora = False
    for k in (1, 2, 3, 4):
        for salto in (0, 1, 2):
            if time.time() - T0 > TLIM: break
            ok, q, p, c0, c1 = intento(k, salto)
            if ok:
                st['cambios'].append({'quita': [nombre(i) for i in q], 'pone': [nombre(i) for i in p],
                                      'dps': round(c1['dps']), 'ehp': round(c1['ehp']), 'score': score(c1)})
                guardar(); mejora = True; print('mejora', k, salto, round(c1['dps']), round(c1['ehp']), flush=True); break
        if mejora: break
    if not mejora and time.time() - T0 < TLIM:
        st['terminado'] = True
        break
f = medir(); st['final'] = {k: f[k] for k in ('dps', 'ehp', 'life', 'mana', 'fr', 'cr', 'lr', 'xr', 'spirit')}
guardar(); print('fin', 'terminado' if st['terminado'] else 'pausa', st['final'])
