"""Fase 3: daño propio. v0: daño local de armas, crítico y velocidad base."""
import re,math,collections
from . import datos
from .calc import resolver,tr,base_de,calcular
TIPOS=('physical','fire','cold','lightning','chaos')
def arma(it):
    b=base_de(it.base); p=b['properties']
    L=collections.Counter(); add=collections.Counter()
    for l in it.lines:
        t,fl=resolver(l)
        r=tr().linea(t,local=True)
        if not r: continue
        for k,v in r[0].items(): L[k]+=v
    q=it.quality/100
    pmin=(p['physical_damage_min']+L['local_minimum_added_physical_damage'])*(1+L['local_physical_damage_+%']/100)*(1+q)
    pmax=(p['physical_damage_max']+L['local_maximum_added_physical_damage'])*(1+L['local_physical_damage_+%']/100)*(1+q)
    d={'physical':(round(pmin),round(pmax))}
    for t in TIPOS[1:]:
        d[t]=(L['local_minimum_added_%s_damage'%t],L['local_maximum_added_%s_damage'%t])
    crit=(p['critical_strike_chance']+L['local_critical_strike_chance']+L['local_base_critical_strike_chance'])/100
    crit*= (1+L['local_critical_strike_chance_+%']/100)
    aps=1000/p['attack_time']*(1+L['local_attack_speed_+%']/100)
    return dict(dano=d,crit=crit,aps=aps,L=L,clase=b['item_class'])
def resumen(b):
    O,R=calcular(b)
    ws=[s for s in b.items if s.startswith('Weapon') and (('Swap' in s)==(b.set_armas==2))]
    return {s:arma(b.items[s]) for s in ws},O,R
DUAL_MORE=30   # 'dual_wield_inherent_attack_speed_+%_final': valor deducido del oráculo (PoB); sin confirmar en datos del juego
def velocidad(b,W,R,cond=None):
    S=R.st; cond=cond or {}
    inc=S['attack_speed_+%']+S['skill_speed_+%']
    if cond.get('frenzy_consumida',True): inc+=S['skill_speed_+%_if_consumed_frenzy_charge_in_past_8_seconds']
    dual=len(W)==2 and all(w['clase'] not in('Shield','Buckler','Focus','Quiver') for w in W.values())
    out={}
    for s,w in W.items():
        out[s]=w['aps']*(1+inc/100)*(1+(DUAL_MORE+S['attack_speed_while_dual_wielding_+%']*0)/100 if dual else 1)
    return out,inc,dual
