"""Modelo a mano para la Ritualist de Queen's Procession + Shadow Illusion.

Hace falta porque PoB 0.26 no tiene Queen's Procession. Además, a la explosión de
Shadow Illusion (ExplodeShadowIllusionPlayer) le pone como «Speed» la velocidad de
ataque del arma, que no es su ritmo real. El ritmo real es el del enjambre:
  - golpea cada 0,3 s de base, y la recuperación de cooldown (CDR) acelera ese ritmo
    (vídeo de Dreamcore, 18/12/2026);
  - cada pulso que golpea te hace daño a ti mismo, y ese golpe dispara una explosión
    sin cooldown.
Cálculo:
  daño por explosión = TotalDPS / Speed (lo que da PoB)
  intervalo          = 0,3 / (1 + CDR)
  DPS                = daño por explosión / intervalo × tiempo que pasas corriendo
Etiqueta: Calculado (modelo), SIN VALIDAR con daño visto en el juego.
IMPORTANTE: Queen's Procession no existe en PoB, así que su grupo desaparece del
XML y la CDR de sus soportes no llega al modDB. Hay que pasarla a mano
(Cooldown Recovery II = +40, Cooldown Recovery I = +30), mirando las gemas del
personaje en poe.ninja.
Uso: python3 queens_procession.py pob.xml [tiempo_corriendo=1.0] [cdr_soportes=0]
"""
import sys
sys.path.insert(0, '/home/claude/study/plus25')
from sess import Sess, eng

BASE_INTERVAL = 0.3
LUA = r'''
function qp_scan()
 local best, bestg = 0, 0
 local res = {}
 for i,g in ipairs(build.skillsTab.socketGroupList) do
  if g.gemList[1] and g.gemList[1].nameSpec=="Shadow Illusion" then
   for a=1,4 do
    build.mainSocketGroup=i; g.mainActiveSkill=a; g.mainActiveSkillCalcs=a
    build.calcsTab:BuildOutput()
    local env=build.calcsTab.mainEnv; local as=env.player.mainSkill; local o=build.calcsTab.mainOutput
    local id=as and as.activeEffect and as.activeEffect.grantedEffect.id or ''
    if id=="ExplodeShadowIllusionPlayer" and (o.Speed or 0)>0 then
      local hit=(o.TotalDPS or 0)/o.Speed
      if hit>best then best=hit; bestg=i end
    end
   end
  end
 end
 local cdr=build.calcsTab.mainEnv.player.modDB:Sum("INC",nil,"CooldownRecovery")
 return best, bestg, cdr
end'''

def medir(xml, uptime=1.0, cdr_soportes=0):
    # Shadow Illusion usa el set de armas que llevas al correr: probamos los dos y nos quedamos con el mejor
    import re
    best = None
    for ws in ('1', '2'):
        x2 = re.sub(r'(<ItemSet [^>]*?)weaponSet="\d"', r'\1weaponSet="%s"' % ws, xml)
        r = _medir(x2, uptime, cdr_soportes); r['set_armas'] = ws
        if best is None or r['dps'] > best['dps']: best = r
    return best

def _medir(xml, uptime=1.0, cdr_soportes=0):
    S = Sess(); S.load(xml); c = S.calc()
    eng.rt.execute(LUA); hit, grp, cdr = eng.rt.globals().qp_scan()
    cdr = cdr + cdr_soportes
    interval = BASE_INTERVAL / (1 + cdr / 100)
    return {'golpe_explosion': round(hit), 'grupo': grp, 'cdr_pct': cdr,
            'intervalo_s': round(interval, 3), 'explosiones_s': round(1 / interval, 2),
            'dps': round(hit / interval * uptime), 'ehp': round(c['ehp']), 'vida': round(c['life'])}

if __name__ == '__main__':
    up = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0
    cs = float(sys.argv[3]) if len(sys.argv) > 3 else 0
    print(medir(open(sys.argv[1]).read(), up, cs))
