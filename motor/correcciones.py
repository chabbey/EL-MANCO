"""Capa de correcciones de Minos sobre PoB2 0.26 (headless).

El motor (PoB) se equivoca de forma conocida en varios puntos. En vez de
acordarse a mano en cada comparación, este módulo:
  1. Activa las condiciones que el motor deja apagadas pero que en la build
     se cumplen siempre (p. ej. «has disparado una habilidad hace poco»,
     porque los sapos se disparan solos).
  2. Aplica multiplicadores para efectos que el motor no modela
     (p. ej. Whispers of the Flesh).
  3. Lista lo que NO se puede medir, para que nunca se presente como medido.

Cada regla deja constancia en `aplicadas` o `no_medido`. Si una regla nueva
se descubre jugando, se añade aquí y se apunta en BITACORA.md.

Uso:
    from correcciones import evaluar
    r = evaluar(xml_text)
    r['jefe_real']        # sin Despair, con correcciones
    r['jefe_despair']     # con Despair, con correcciones
    r['motor_crudo']      # lo que da PoB sin tocar nada
"""
import re, sys, json
sys.path.insert(0, '/home/claude/study/plus25')
from sess import Sess, eng

SAPOS = ('Dark Consequences', 'Doom Blast', 'Power Siphon')  # daño real (sin Culling)

WHISPERS_NODE = 27667      # Blood Mage: Whispers of the Flesh
WHISPERS_RESERVA = 0.15    # el enemigo maldito tiene al menos un 15% de vida reservada

LUA = r'''
function cx_grpOn(n,on) for _,g in ipairs(build.skillsTab.socketGroupList) do for _,gm in ipairs(g.gemList) do if gm.nameSpec==n then g.enabled=on end end end end
function cx_cfg(k,v) build.configTab.input[k]=v; build.configTab:BuildModList() end
function cx_hasNode(id) local n=build.spec.nodes[id]; return n and n.alloc or false end
function cx_hasCurse()
  for _,g in ipairs(build.skillsTab.socketGroupList) do
    if g.enabled ~= false then for _,gm in ipairs(g.gemList) do
      local ge = gm.gemData and gm.gemData.grantedEffect
      if ge and ge.skillTypes and ge.skillTypes[SkillType.AppliesCurse] then return true end
    end end
  end
  return false
end
'''

# Texto de objetos o gemas que el motor no calcula bien: se avisa, no se inventa.
NO_MODELADO = [
    (r'Bonded:', 'Líneas «Bonded» de runas: el motor las ignora'),
    (r'Withered', 'Withered: el motor lo trata como más daño en el tiempo; en PoE2 es +5% de daño de caos recibido por carga (máx. 10)'),
    (r'Exsanguinate', 'Corrupted Blood de Exsanguinate: no modelado'),
    (r"Cadiro", "Cadiro's Gambit: no modelado"),
    (r'Spellslinger', 'Spellslinger: Spirit y disparo no modelados'),
    (r'Life Remnants|Mana Remnants', 'Remanentes (orbes de vida/maná): recuperación no contada en EHP'),
]


def _dps(G):
    o = G.build.calcsTab.mainOutput
    return sum((s.dps or 0) for s in o.SkillDPS.values() if s.name in SAPOS)


def evaluar(xml):
    eng.rt.execute(LUA)
    S = Sess(); S.load(xml); G = eng.rt.globals()
    aplicadas, no_medido = [], []

    # Motor crudo, sin Despair (Despair no está siempre puesto)
    G.cx_grpOn('Despair', False)
    c = S.calc(); crudo = _dps(G)

    # Regla 1: los sapos son habilidades disparadas -> «Triggered a Skill Recently» siempre activo
    G.cx_cfg('conditionTriggeredSkillRecently', True)
    S.calc(); con_trig = _dps(G)
    if con_trig != crudo:
        aplicadas.append(f'Habilidad disparada hace poco (Dynamism y similares): {100*(con_trig/crudo-1):+.1f}%')

    # Regla 2: Whispers of the Flesh -> vida reservada = menos vida que quitar
    mult = 1.0
    if G.cx_hasNode(WHISPERS_NODE) and G.cx_hasCurse():
        mult = 1 / (1 - WHISPERS_RESERVA)
        aplicadas.append(f'Whispers of the Flesh: x{mult:.3f} (+{100*(mult-1):.1f}%) contra enemigos malditos')

    jefe_real = con_trig * mult
    G.cx_grpOn('Despair', True); c2 = S.calc(); jefe_desp = _dps(G) * mult

    for pat, txt in NO_MODELADO:
        if re.search(pat, xml):
            no_medido.append(txt)

    return {
        'motor_crudo': round(crudo), 'jefe_real': round(jefe_real), 'jefe_despair': round(jefe_desp),
        'ehp': round(c['ehp']), 'vida': round(c['life']), 'mana': round(c['mana']),
        'res': [c['fr'], c['cr'], c['lr'], c['xr']], 'spirit_libre': c['spirit'],
        'int': [c['int'], c['rint']],
        'aplicadas': aplicadas, 'no_medido': no_medido,
    }


if __name__ == '__main__':
    for p in sys.argv[1:]:
        print(p); print(json.dumps(evaluar(open(p).read()), ensure_ascii=False, indent=1))
