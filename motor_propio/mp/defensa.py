"""Defensa propia: reservas de vida, pools por tipo de daño y golpe máximo recibido.
Reglas (juego): el ES absorbe antes que la vida; el daño de caos quita el doble de ES (PoE2 1.0: «Chaos Damage removes twice as much Energy Shield»);
«X% of Damage is taken from Mana before Life» usa el maná sin reservar; el Runic Ward absorbe primero."""
import math
from .calc import calcular
from . import dano

def pools(b,O=None,R=None):
    if O is None: O,R=calcular(b)
    S=R.st
    life=O['Life']; pct=dano.vida_reservada_pct(b,S)
    life_res=round(life*pct/100); L=life-life_res
    ES=O['EnergyShield']; M=O['Mana']; W=O.get('Ward',0)
    mom=min(100,S['base_damage_removed_from_mana_before_life_%']+S['damage_removed_from_mana_before_life_%'])/100
    if S['keystone_mana_shield']: mom=1.0   # Mind Over Matter (keywords.json): todo el daño va al maná antes que a la vida
    out={}
    for t in ('physical','fire','cold','lightning','chaos'):
        es=ES/2 if t=='chaos' and not S['chaos_damage_does_not_bypass_energy_shield'] else ES
        # maná usado: la fracción mom del daño que entra después del ES va al maná mientras quede
        mana=min(M,L*mom/(1-mom)) if mom<1 else M
        out[t]=L+es+mana+W
    return dict(pool=out,life_unreserved=L,life_reserved=life_res,mom=mom)
