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
    extra_golpe+=S['charm_gain_X_guard_for_duration']   # Guard de charm: absorbe daño; PoB lo cuenta en el golpe máximo (observado: plan.xml +120)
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

PEN_ENEMIGA=3   # PoB resta 3 puntos a tus resistencias elementales al calcular el golpe recibido (observado: 65→0.38, 61→0.42, 55→0.48) [Sin confirmar en juego]
def multiplicadores(b,O=None,R=None):
    if O is None: O,R=calcular(b)
    S=R.st; pen=float(b.config.get('_pen_enemiga',PEN_ENEMIGA))
    m={}
    for t,k in (('fire','FireResistTotal'),('cold','ColdResistTotal'),('lightning','LightningResistTotal')):
        mx=75+S['base_maximum_%s_damage_resistance_%%'%t]+S['additional_maximum_all_elemental_resistances_%']
        m[t]=1-(min(O.get(k,0),mx)-pen)/100
    mxc=75+S['base_maximum_chaos_damage_resistance_%']
    m['chaos']=1-min(O.get('ChaosResistTotal',0),mxc)/100
    m['physical']=1-min(90,S['base_physical_damage_reduction_%']+S['physical_damage_reduction_%'])/100
    return m

def golpe_maximo(b,O=None,R=None):
    """Golpe máximo recibido por tipo: pool / multiplicador; el físico pasa antes por la armadura (DR = A/(A+10·daño), tope 90%)."""
    if O is None: O,R=calcular(b)
    pp=pools(b,O,R); p={t:v+pp['extra_golpe'] for t,v in pp['pool'].items()}; m=multiplicadores(b,O,R); A=O.get('Armour',0)
    em=dano_enemigo_mult(b,O,R)
    m={t:v*em for t,v in m.items()}   # maldiciones que reducen el daño del enemigo (Enfeeble)
    out={}
    for t in ('fire','cold','lightning','chaos'): out[t]=p[t]/m[t] if m[t]>0 else float('inf')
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
