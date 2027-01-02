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
    # PoB: si cuentas como Low Life (you_count_as_low_life o config), la vida recuperable del pool es solo el umbral de Low Life (35%).
    # En el juego «count as Low Life» no baja tu vida; es un supuesto de PoB → opción _lowlife_pool='pob' [observado: limbo 1334→466.9]
    if b.config.get('_lowlife_pool')=='pob' and (S['you_count_as_low_life'] or b.config.get('conditionLowLife')=='true'):
        L=min(L,life*0.35)
    ES=O['EnergyShield']; M=O['Mana']; W=O.get('Ward',0)
    mom=min(100,S['base_damage_removed_from_mana_before_life_%']+S['damage_removed_from_mana_before_life_%'])/100
    if S['keystone_mana_shield']: mom=1.0   # Mind Over Matter (keywords.json): todo el daño va al maná antes que a la vida
    # «X% of Life Loss is lost over 4 seconds instead» (Blood Mage): para un golpe máximo, esa parte de la vida no cuenta como perdida
    dif=min(99,S['lose_%_of_life_loss_over_4_seconds_instead'])/100
    extra_golpe=L*dif/(1-dif)   # solo para el golpe máximo (el pool de PoB no lo incluye)
    # Guard de charm: absorbe daño; no se acumula entre charms (PoB «Shared Guard charge» = el mayor; now3: 243 y 367 → 367)
    import re as _re
    from .calc import resolver as _resolver
    gs=[int(m_.group(1)) for s_,it in b.items.items() if s_.startswith('Charm') and int(s_.split()[1])<=O.get('CharmSlots',0) for l in it.lines for m_ in [_re.search(r'grants (\d+) Guard',_resolver(l)[0])] if m_]
    extra_golpe+=max(gs) if gs else S['charm_gain_X_guard_for_duration']
    out={}
    for t in ('physical','fire','cold','lightning','chaos'):
        es=ES/2 if t=='chaos' and not S['chaos_damage_does_not_bypass_energy_shield'] else ES
        byp=min(99,S['base_all_damage_bypass_energy_shield_%'])/100
        if S['your_life_cannot_change_while_you_have_energy_shield'] and byp:
            # Eternal Life (Lich): la parte que salta el ES no puede quitar vida mientras quede ES → el ES aguanta ES/(1−bypass) de daño
            es=es/(1-byp)
        # maná usado: la fracción mom del daño que entra después del ES va al maná mientras quede
        mana=min(M,L*mom/(1-mom)) if mom<1 else M
        out[t]=L+es+mana+W
    return dict(pool=out,life_unreserved=L,life_reserved=life_res,mom=mom,extra_golpe=extra_golpe)

PEN_ENEMIGA=3   # (solo si se fuerza con _pen_enemiga) PoB resta 3 puntos a tus resistencias elementales al calcular el golpe recibido (observado: 65→0.38, 61→0.42, 55→0.48) [Sin confirmar en juego]
def multiplicadores(b,O=None,R=None):
    if O is None: O,R=calcular(b)
    S=R.st; pen=float(b.config.get('_pen_enemiga',PEN_ENEMIGA))
    m={}
    for t,k in (('fire','FireResistTotal'),('cold','ColdResistTotal'),('lightning','LightningResistTotal')):
        mx=75+S['base_maximum_%s_damage_resistance_%%'%t]+S['additional_maximum_all_elemental_resistances_%']
        pe=float(b.config.get('enemy%sPen'%t.capitalize(),0)) if '_pen_enemiga' not in b.config else pen   # PoB: penetración del enemigo = config enemyXPen (0 si no está; 170/223 builds la tienen a 3)
        m[t]=1-(min(O.get(k,0),mx)-pe)/100
    mxc=75+S['base_maximum_chaos_damage_resistance_%']
    m['chaos']=1-min(O.get('ChaosResistTotal',0),mxc)/100
    m['physical']=1-min(90,S['base_physical_damage_reduction_%']+S['physical_damage_reduction_%'])/100
    return m

def armadura_aplicada(b,O,R):
    """Armadura con la que defiendes: «defend with X% of Armour while not on Low ES» (si tienes ES) y charms de armadura doble.
    [observado: eviscerate 10921×1.2=13105; lich/ref 1140×2]"""
    S=R.st; A=O.get('Armour',0); f=1.0
    if O.get('EnergyShield',0)>0 and S['defend_with_%_of_armour_while_not_on_low_energy_shield']: f=max(f,S['defend_with_%_of_armour_while_not_on_low_energy_shield']/100)
    if S['charm_defend_with_double_armour_during_effect']: f*=2
    return A*f

def dr_armadura(A,dano):
    """PoE2 (PoB): DR = A/(A+10·daño), redondeada al %, tope 90% [t87: 1227/(1227+1130) = 52%]"""
    if A<=0 or dano<=0: return 0.0
    return min(90,round(100*A/(A+10*dano)))/100

def reparto(S):
    """«X% of <tipo> damage taken as <otro>»: rep[origen][destino] = fracción."""
    ELE=('fire','cold','lightning')
    rep={t:{t:1.0} for t in ('physical','fire','cold','lightning','chaos')}
    def mover(o,dst,pc):
        if pc<=0: return
        pc=min(pc,rep[o][o]*100)/100; rep[o][o]-=pc
        for d_,w in (dst.items() if isinstance(dst,dict) else ((dst,1.0),)): rep[o][d_]=rep[o].get(d_,0)+pc*w
    for o in ('physical','cold','lightning','fire'):
        for dst in ('fire','cold','lightning','chaos'):
            if dst!=o: mover(o,dst,S['%s_hit_and_dot_damage_%%_taken_as_%s'%(o,dst)])
    mover('physical',{e:1/3 for e in ELE},S['physical_damage_from_hits_%_taken_as_random_element'])
    return rep

def golpe_maximo(b,O=None,R=None):
    """Golpe máximo recibido por tipo: pool / multiplicador; el físico pasa antes por la armadura (DR = A/(A+10·daño), tope 90%)."""
    if O is None: O,R=calcular(b)
    pp=pools(b,O,R); p={t:v+pp['extra_golpe'] for t,v in pp['pool'].items()}; m=multiplicadores(b,O,R); A=O.get('Armour',0)
    em=dano_enemigo_mult(b,O,R)
    m={t:v*em for t,v in m.items()}   # maldiciones que reducen el daño del enemigo (Enfeeble)
    # «X% of <tipo> damage taken as <otro>»: el golpe se reparte entre tipos y cada parte usa su multiplicador
    S=R.st; rep=reparto(S)
    ES=O['EnergyShield']; chaos_es=0 if S['chaos_damage_does_not_bypass_energy_shield'] else 1
    out={}
    for t in ('fire','cold','lightning','chaos'):
        if len(rep[t])==1: out[t]=p[t]/m[t] if m[t]>0 else float('inf'); continue
        mt=sum(w*m[d_] for d_,w in rep[t].items())
        out[t]=p[t]/mt if mt>0 else float('inf')
    if len(rep['physical'])>1:
        # la parte que no es física usa su multiplicador; la física pasa por armadura (abajo); el caos quita ES doble
        m_nf=sum(w*m[d_] for d_,w in rep['physical'].items() if d_!='physical'); wf=rep['physical']['physical']
        fc=rep['physical'].get('chaos',0)*m['chaos']
        pool_f=p['physical']
    else:
        m_nf=0; wf=1.0; fc=0; pool_f=p['physical']
    def _solve(pool):
        X=pool/max(1e-9,(m['physical']*wf+m_nf))
        for _ in range(60):
            dr=min(0.9,A/(A+10*X*wf)) if A>0 and wf>0 else 0
            mt=m['physical']*wf*(1-dr)+m_nf
            X2=pool/mt
            if abs(X2-X)<0.5: return X2,mt
            X=X2
        return X,mt
    X,mt=_solve(pool_f)
    if fc and chaos_es and ES:
        w=1+fc/mt   # el ES se gasta más rápido por la parte de caos
        X,mt=_solve(pool_f-ES+ES/w)
    out['physical']=X
    return out
    X=p['physical']/m['physical']
    for _ in range(60):   # resolver X·(1−DR(X))·m = pool
        dr=min(0.9,A/(A+10*X)) if A>0 else 0
        X2=p['physical']/(m['physical']*(1-dr))
        if abs(X2-X)<0.5: X=X2; break
        X=X2
    out['physical']=X
    return out

def dano_enemigo_mult(b,O=None,R=None):
    """Multiplicador del daño del enemigo por tus maldiciones (Enfeeble: «deal X% less damage»), con el efecto de maldición,
    la reducción por rareza (jefe: 50% less, keywords.json) y Blasphemy. Respeta el límite de maldiciones elegido por el motor de daño."""
    if O is None: O,R=calcular(b)
    S=R.st; mult=1.0
    dano.enemigo_elemental(b,b.grupo_principal,S)   # rellena MALDICIONES_USADAS
    usadas=set(getattr(dano,'MALDICIONES_USADAS',[]))
    for g in b.gemas:
        if not g['on']: continue
        act=[x for x in g['gemas'] if x['on']]
        for x in act:
            if x['nombre']!='Enfeeble' or ('Enfeeble' not in usadas and usadas): continue
            t=dano.stats_gema(x['nombre'],1)[1]
            st=dano.stats_gema(x['nombre'],dano.nivel_gema(S,x,t),x['calidad'])[0] or {}
            sup_ce=sum((dano.stats_gema(y['nombre'],y['nivel'],y['calidad'])[0] or {}).get('curse_effect_+%',0) for y in act if y is not x)
            ef=(1+(st.get('curse_effect_+%',0)+S['curse_effect_+%']+sup_ce)/100)*(1-dano.menos_rareza(b,'curse')/100)
            bl=[y for y in act if y['nombre']=='Blasphemy']
            if bl:
                stb=dano.stats_gema('Blasphemy',dano.nivel_gema(S,bl[0],dano.stats_gema('Blasphemy',1)[1]),bl[0]['calidad'])[0] or {}
                ef*=1+stb.get('support_blasphemy_curse_effect_+%_final',0)/100
            mult*=1+st.get('base_skill_buff_damage_+%_final_to_apply',0)*ef/100
    return mult
