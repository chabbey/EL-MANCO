"""EHP propio: nº medio de golpes hasta morir contra un golpe mixto (físico/fuego/frío/rayo/caos), como el TotalEHP de PoB.
Modelo (observado contra PoB, no copiado): recursos Guard → Ward → ES → (maná por MoM / vida). El caos quita el ES doble,
la parte que salta el ES va a la vida (salvo Eternal Life), «life loss over 4 s» alarga la vida."""
import re
from . import defensa
from .calc import calcular, resolver

TIPOS=('physical','fire','cold','lightning','chaos')

def dano_enemigo(b):
    """Daño enemigo por tipo: config enemyXDamage (PoB por defecto nivel 82: 965 y 386 de caos) × crítico medio del enemigo."""
    cfg=b.config; out={}
    cc=float(cfg.get('enemyCritChance',5))/100; cd=float(cfg.get('enemyCritDamage',30))/100
    fc=1+cc*cd   # [observado: PoB da 974.55–979.5 para 965; varía ±0.5% con la build, pendiente]
    for t in TIPOS:
        base=float(cfg.get('enemy%sDamage'%t.capitalize(), 386 if t=='chaos' else 965))
        out[t]=base*fc
    return out

def golpes(rec,D,byp=0.0,eternal=False,mom=0.0,dif=0.0,chaos_es=True):
    """rec: dict guard, ward, es, mana, life. D: daño recibido por golpe y tipo (ya mitigado). Devuelve golpes (fraccional)."""
    g,w,es,mana,life=rec['guard'],rec['ward'],rec['es'],rec['mana'],rec['life']
    tot=sum(D.values()); ch=D.get('chaos',0); n=0.0
    for _ in range(50):
        if tot<=0: return float('inf')
        if g>0:
            k=g/tot; n+=k; g=0; continue
        if w>0:
            k=w/tot; n+=k; w=0; continue
        # drenajes por golpe
        if es>0:
            d_es=(tot-ch)*(1-byp)+(2 if chaos_es else 1)*ch*(1-byp)
            resto=tot*byp if not eternal else 0.0
        else:
            d_es=0; resto=tot
        d_mana=resto*mom if mana>0 else 0
        d_life=(resto-d_mana)*(1-dif)
        ks=[]
        if d_es>0: ks.append(es/d_es)
        if d_mana>0: ks.append(mana/d_mana)
        if d_life>0: ks.append(life/d_life)
        if not ks: return float('inf')
        k=min(ks)
        if d_life>0 and abs(k-life/d_life)<1e-12:
            return n+k
        n+=k; es-=d_es*k; mana-=d_mana*k; life-=d_life*k
        if es<1e-9: es=0
        if mana<1e-9: mana=0
    return n

def ehp(b,O=None,R=None,D=None):
    if O is None: O,R=calcular(b)
    S=R.st; pp=defensa.pools(b,O,R)
    E=dano_enemigo(b)
    if D is None:
        m=defensa.multiplicadores(b,O,R); em=defensa.dano_enemigo_mult(b,O,R)
        A=O.get('Armour',0)
        D={}
        for t in TIPOS:
            x=E[t]*m[t]*em
            if t=='physical' and A>0: x*=1-min(0.9,A/(A+10*E[t]))
            D[t]=x
    gs=[int(mm.group(1)) for s_,it in b.items.items() if s_.startswith('Charm') and int(s_.split()[1])<=O.get('CharmSlots',0) for l in it.lines for mm in [re.search(r'grants (\d+) Guard',resolver(l)[0])] if mm]
    rec=dict(guard=max(gs) if gs else 0, ward=O.get('Ward',0) if b.config.get('_ehp_ward')!='no' else 0, es=O['EnergyShield'], mana=O['Mana'], life=pp['life_unreserved'])
    if b.config.get('conditionLowLife')=='true' or S['you_count_as_low_life']: rec['life']=min(rec['life'],O['Life']*0.35)   # PoB: con Low Life solo cuenta el 35% de la vida
    byp=min(99,S['base_all_damage_bypass_energy_shield_%'])/100
    eternal=bool(S['your_life_cannot_change_while_you_have_energy_shield'])
    dif=min(99,S['lose_%_of_life_loss_over_4_seconds_instead'])/100
    ces=not S['chaos_damage_does_not_bypass_energy_shield'] and b.config.get('_ehp_caos')!='simple'
    n=golpes(rec,D,byp,eternal,pp['mom'],dif,ces)
    return dict(golpes=n,dano_por_golpe=D,entrante=sum(E.values()),dano_enemigo=E)
