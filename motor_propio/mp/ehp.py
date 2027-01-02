"""EHP propio: nº medio de golpes hasta morir contra un golpe mixto (físico/fuego/frío/rayo/caos), como el TotalEHP de PoB.
Modelo (observado contra PoB, no copiado): recursos Guard → Ward → ES → (maná por MoM / vida). El caos quita el ES doble,
la parte que salta el ES va a la vida (salvo Eternal Life), «life loss over 4 s» alarga la vida."""
import re, math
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

def golpes(rec,D,byp=0.0,eternal=False,mom=0.0,dif=0.0,chaos_es=True,max_golpes=10000):
    """Simulación golpe a golpe (observado contra PoB): en cada golpe el caos se aplica primero y quita el ES doble;
    después el resto. Orden de recursos: Guard → ES → Ward → maná (MoM) / vida (life loss over 4 s).
    El último golpe cuenta como fracción = daño absorbido / daño del golpe (minos-demo 1478.9/5563.6 = 0.2658, Duelist 1220/5667)."""
    r=dict(rec); tot=sum(D.values())
    if tot<=0: return float('inf')
    orden=[('chaos',D.get('chaos',0))]+[(t,D[t]) for t in D if t!='chaos']
    def aplicar(t,x):
        """aplica x de daño de tipo t; devuelve lo que se ha podido absorber sin morir"""
        abs_=0.0
        if x>0 and r['guard']>0:
            u=min(r['guard'],x); r['guard']-=u; x-=u; abs_+=u
        if x<=0: return abs_
        if r['es']>0:
            f=2.0 if (t=='chaos' and chaos_es) else 1.0
            a_es=x*(1-byp); pas=x*byp
            u=min(a_es, r['es']/f); r['es']-=u*f; a_es-=u; abs_+=u
            x=a_es+(pas if not eternal or r['es']<=0 else 0.0)
            if eternal and r['es']>0: abs_+=pas
        if x<=0: return abs_
        if r['ward']>0:   # el Ward va después del ES (desnudo: 294+15.5+1399+73.6+103+417.9 = 2303 = PoB)
            u=min(r['ward'],x); r['ward']-=u; x-=u; abs_+=u
        if x<=0: return abs_
        # maná por MoM: fracción mom del daño mientras quede maná; la vida toma el resto (× (1−dif))
        m_=mom if r['mana']>0 else 0.0
        por_vida=(1-m_)*(1-dif)   # vida perdida por punto de daño
        cap=r['life']/por_vida if por_vida>0 else float('inf')
        if m_>0: cap=min(cap, r['mana']/m_ + 0) if r['mana']/m_<cap else cap
        u=min(x,cap)
        r['mana']-=u*m_; r['life']-=u*por_vida; abs_+=u; x-=u
        if x>1e-9:
            if r['life']>1e-9 and r['mana']<=1e-9:   # se acabó el maná: el resto va a la vida
                u2=min(x, r['life']/(1-dif)); r['life']-=u2*(1-dif); abs_+=u2; x-=u2
            if x>1e-9: r['life']=-1
        return abs_
    n=0
    while n<max_golpes:
        absorbido=0.0
        for t,x in orden:
            if x<=0: continue
            absorbido+=aplicar(t,x)
            if r['life']<0: return n+absorbido/tot
        if r['life']<=1e-9: return n+1
        n+=1
    return float(n)

def dr_fisica(b,S,A,dano):
    """armadura + reducción física plana"""
    plana=min(90,S['base_physical_damage_reduction_%']+S['physical_damage_reduction_%'])
    return min(0.9, defensa.dr_armadura(A,dano)+plana/100)

def ehp(b,O=None,R=None,D=None):
    if O is None: O,R=calcular(b)
    S=R.st; pp=defensa.pools(b,O,R)
    E=dano_enemigo(b)
    if D is None:
        m=defensa.multiplicadores(b,O,R); em=defensa.dano_enemigo_mult(b,O,R)
        A=defensa.armadura_aplicada(b,O,R)
        rep=defensa.reparto(S)
        entr={t:0.0 for t in TIPOS}   # daño que entra por tipo después de «taken as»
        for o in TIPOS:
            for d_,w in rep[o].items(): entr[d_]+=E[o]*w
        D={}
        for t in TIPOS:
            x=entr[t]*(1-dr_fisica(b,S,A,entr[t]) if t=='physical' else m[t])*em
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

PREC_ENEMIGA={82:2114}   # precisión media del enemigo a nivel 82 (PoB, observado)
def prob_evadir(rating,prec=2114):
    """Ajuste a PoB (55/71 exactos, el resto ±1): evade = 1 − 0.9987·A/(A + (0.3406·E)^0.9508), tope 95%.
    [Calculado; la fórmula publicada 1 − 1.25A/(A+0.3E) (mobalytics) no cuadra con PoB 1.0.1]"""
    if rating<=0: return 0.0
    hit=0.99865577*prec/(prec+(0.34061964*rating)**0.95082773)
    return min(0.95,max(0.0,1-hit))

def prob_deflect(rating):
    """Ajuste a PoB (nivel 82): deflect = 1 − exp(−(R/12397)^0.976), redondeado al %; ±2 puntos en 14 puntos medidos
    (2041→16, 7917→47, 20252→80). [Calculado, pendiente de confirmar en el juego]"""
    if rating<=0: return 0.0
    return round(100*(1-math.exp(-(rating/12396.85)**0.975998)))/100

def total(b,O=None,R=None,D=None):
    """TotalEHP como PoB: golpes con daño reducido por deflect, ÷ (1 − bloqueo), ÷ (1 − evasión) × daño entrante."""
    if O is None: O,R=calcular(b)
    S=R.st; r=ehp(b,O,R,D)
    ev=math.floor(prob_evadir(O.get('Evasion',0))*100)/100
    drat=O.get('Evasion',0)*S['base_deflection_rating_%_of_evasion_rating']/100+S['base_deflection_rating']
    dc=prob_deflect(drat)
    de=0.40+S['deflection_damage_prevented_+%']/100 if 'deflection_damage_prevented_+%' in S else 0.40
    blk=O.get('BlockChance',0)/100
    Dd={t:x*(1-dc*de) for t,x in r['dano_por_golpe'].items()}
    mit=ehp(b,O,R,Dd)['golpes']/(1-min(0.95,blk)) if blk<1 else float('inf')
    tot=mit/(1-ev) if ev<1 else float('inf')
    return dict(TotalEHP=tot*r['entrante'],TotalNumberOfHits=tot,NumberOfMitigatedDamagingHits=mit,NumberOfDamagingHits=r['golpes'],EvadeChance=ev*100,DeflectChance=dc*100,BlockChance=blk*100)
