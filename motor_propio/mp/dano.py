import copy
RED_EN={}
PINNACLE=[0]
MALDICIONES_USADAS=[]
from . import gemas
"""Fase 3: daño propio. v0: daño local de armas, crítico y velocidad base."""
import re,math,collections
from . import datos
from .calc import resolver,tr,base_de,calcular
TIPOS=('physical','fire','cold','lightning','chaos')
def arma(it):
    b=base_de(it.base)
    if not b or not b.get('properties') or b['properties'].get('physical_damage_min') is None or b.get('item_class')=='Sceptre': return None  # carcaj, escudo, foco, cetro: no es arma de ataque
    p=b['properties']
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
    from .build import set_de_slot
    ws=[s for s in b.items if s.startswith('Weapon') and 'Jewel' not in s and set_de_slot(s)==b.set_armas]
    W={s:arma(b.items[s]) for s in ws}
    return {s:w for s,w in W.items() if w},O,R
DUAL_EVISC=40  # Eviscerate con dos armas: factor del oráculo (PoB); SIN confirmar
DUAL_MORE=30   # 'dual_wield_inherent_attack_speed_+%_final': valor deducido del oráculo (PoB); sin confirmar en datos del juego
def velocidad(b,W,R,cond=None):
    S=R.st; cond=cond or {}; spd_more=[1.0]
    inc=S['attack_speed_+%']+S['skill_speed_+%']
    if cond.get('frenzy_consumida',True): inc+=S['skill_speed_+%_if_consumed_frenzy_charge_in_past_8_seconds']
    if cond.get('_genericos'):
        if not cond.get('low_mana'): inc+=S['attack_speed_+%_while_not_on_low_mana']
        if cond.get('frasco_vida',True): inc+=S['attack_speed_+%_if_used_flask_in_past_8_seconds']   # PoB da por usados los frascos
        if b.config.get('conditionBeenHitRecently')=='true': inc+=S['attack_speed_+%_if_have_been_hit_recently']
        if cond.get('rodeado',True): inc+=S['attack_speed_+%_while_surrounded']   # PoB lo cuenta en modo efectivo [observado]
        if float(b.config.get('multiplierNearbyRareOrUniqueEnemies') or 0)>0: inc+=S['attack_speed_+%_if_rare_or_unique_enemy_nearby']
        for cl_,st_c in (('Sword','sword_attack_speed_+%'),('Axe','axe_attack_speed_+%'),('Mace','mace_attack_speed_+%'),('Spear','spear_attack_speed_+%'),('Dagger','dagger_attack_speed_+%'),('Claw','claw_attack_speed_+%'),('Flail','flail_attack_speed_+%'),('Bow','bow_attack_speed_+%'),('Crossbow','crossbow_attack_speed_+%'),('Staff','staff_attack_speed_+%')):
            if any(cl_ in w_.get('clase','') for w_ in W.values()): inc+=S[st_c]
        # velocidad final propia de la skill (stat estático de la gema activa, p. ej. Charged Slash +15)
        sk0=cond.get('_sk') or ''
        for ss0 in (datos.skills().get(sk0,{}).get('stat_sets') or [])[:1]:
            for d0 in ss0['static'].get('stats',[]):
                if d0.get('id')=='supplementary_stat_container_attack_speed_+%_final' and d0.get('value'): spd_more[0]*=1+d0['value']/100
        for x in [x for x in b.gemas[cond.get('_grupo',b.grupo_principal)]['gemas'] if x['on']][1:]:
            st_=stats_gema(x['nombre'],x['nivel'],x['calidad'])[0] or {}
            inc+=st_.get('attack_speed_+%',0)
            for k_,v_ in st_.items():
                if k_.startswith('support') and (k_.endswith('skill_speed_+%_final') or k_.endswith('attack_speed_+%_final')): spd_more[0]*=1+v_/100
    dual=len(W)==2 and all(w['clase'] not in('Shield','Buckler','Focus','Quiver') for w in W.values())
    out={}
    for s,w in W.items():
        asm=(datos.skills().get(cond.get('_sk',''),{}).get('static') or {}).get('attack_speed_multiplier',0)  # skills.json: multiplicador de velocidad de ataque de la skill (Eviscerate +40, Sword Slash +30, Ice Shot −10)
        aps_=w['aps']*(1+asm/100)
        add_t=sum(d0.get('value',0) for ss0 in (datos.skills().get(cond.get('_sk',''),{}).get('stat_sets') or [])[:1] for d0 in ss0['static'].get('stats',[]) if d0.get('id')=='skill_added_attack_time_by_distance_ms')
        if add_t: aps_=1/(1/aps_+add_t/1000)   # Leap Slam: +500 ms de tiempo de ataque (PoB base 0.67 con arma de 1.0)
        out[s]=spd_more[0]*aps_*(1+inc/100)
    return out,inc,dual
def skill_de(x):
    """Skill id de una gema: el skillId del XML si existe en los datos del juego (p. ej. el ataque por defecto del arma), si no por nombre."""
    s=x.get('skill')
    if s and s in datos.skills(): return s
    return (gemas.indice().get(x['nombre']) or [None])[0]
KEYWORD_CONV={'Chaos Incarnate':('attack','chaos',100)}   # keywords.json del juego: «100% of Attack Damage Converted to Chaos»
def DEBILIDAD_CRITICA(b):
    # Malice aplica Critical Weakness; PoB usa 10 stacks (observado: «+10 Critical Weakness»)
    act=any(x['on'] and x['nombre']=='Malice' for g in b.gemas if g['on'] for x in g['gemas'])
    return min(10,int(float(b.config.get('_debilidad_critica',10)))) if act else 0
def LLAMAS_SACRIFICIO(b):
    # keywords.json: máximo 3 Sacrificial Flame; PoB usa el máximo (observado: Infernal Step 45% = 3×15)
    return min(3,int(float(b.config.get('_llamas_sacrificio',3))))
_ALTQ={}
def calidad_alterna(b,grupo,S,sk):
    """Stats de calidad alternativa (GrantedEffectQualityStats del juego, exportados en datos/alt_quality.json) si el personaje
    tiene «Gem Quality grants Socketed Skills an additional effect» (Gemling). Valor = por_calidad × calidad total."""
    out=collections.Counter()
    if not S['ascendancy_gemling_enable_thaumaturgy_quality_stats']: return out
    if not _ALTQ:
        import json as _j; _ALTQ.update(_j.load(open('/home/claude/mp/datos/alt_quality.json')))
    g=b.gemas[grupo]; act=[x for x in g['gemas'] if x['on'] and skill_de(x)==sk]
    if not act: return out
    q=act[0]['calidad']+S['all_skill_gem_quality_+']
    for st_,per in _ALTQ.get(sk,[]): out[st_]+=per*q
    return out
_COL={}
def COLOR_GEMA():
    if not _COL:
        import json as _j
        for v in _j.load(open('/home/claude/mp/fuentes/repoe-poe2/data/skill_gems.json')).values():
            for s_ in v.get('grants_skills') or []:
                if v.get('color') in ('r','g','b'): _COL.setdefault(s_,v['color'])
    return _COL
def nivel_skill(b,grupo_idx,R):
    from . import gemas
    g=b.gemas[grupo_idx]; act=[x for x in g['gemas'] if x['on'] and not datos.skills().get(skill_de(x),{}).get('is_support')]
    main=act[min(len(act),g.get('activa',1))-1] if act else [x for x in g['gemas'] if x['on']][0]
    sk=skill_de(main); tipos=datos.skills()[sk]['active_skill']['types']
    S=R.st; lv=main['nivel']+S['all_skill_gem_level_+']
    if 'Melee' in tipos: lv+=S['melee_skill_gem_level_+']
    if 'Strike' in tipos: lv+=S['strike_skill_gem_level_+']
    if 'Attack' in tipos: lv+=S['attack_skill_gem_level_+']
    for t in tipos:
        if t.lower() not in ('melee','strike','attack','spell'): lv+=S['%s_skill_gem_level_+'%t.lower()]
    for t in ELEM+('chaos','physical'):
        if t.capitalize() in tipos: lv+=S['%s_skill_gem_level_+'%t]
    # «+N to Level of all Strength/Dexterity/Intelligence Skill Gems»: color de la gema (skill_gems.json r/g/b)
    col=COLOR_GEMA().get(sk)
    if col: lv+=S['%s_skill_gem_level_+'%{'r':'strength','g':'dexterity','b':'intelligence'}[col]]
    if main.get('corrupta'): lv+=S['corrupted_skill_gem_level_+']   # «+N to Level of all Corrupted Skill Gems»
    nom=datos.skills()[sk]['active_skill'].get('display_name',main['nombre'])
    for it in list(b.items.values())+list(b.joyas.values()):
        for l in it.lines:
            m=re.search(r'\+(\d+) to Level of all (.+?) Skills?$',re.sub(r'\{[^}]*\}','',l))
            if m and m.group(2)==nom: lv+=int(m.group(1))
    return sk,int(lv),tipos
def golpe(b,grupo_idx,cond=None):
    cond=cond or {}
    W,O,R=resumen(b); S=R.st
    sk,lv,tipos=nivel_skill(b,grupo_idx,R)
    ss=datos.skills()[sk]['stat_sets'][0]['per_level']
    dm=(ss.get(str(lv)) or ss[max(ss,key=int)]).get('damage_multiplier',100)/100
    conv=None
    stsk,_=stats_gema(datos.skills()[sk]['active_skill'].get('display_name',''),lv) if False else (None,None)
    # conversión propia de la skill (skills.json): active_skill_base_physical_damage_%_to_convert_to_X
    st0=collections.Counter()
    for ss_ in datos.skills()[sk]['stat_sets'][:1]:
        pl_=ss_['per_level'].get(str(lv)) or ss_['per_level'][max(ss_['per_level'],key=int)]
        pls_=pl_.get('stats') or []
        for i_,d_ in enumerate(ss_['static'].get('stats',[])):
            v_=d_.get('value')
            if i_<len(pls_) and pls_[i_] is not None: v_=pls_[i_].get('value',v_)
            if v_ is not None: st0[d_['id']]=v_
    for t in TIPOS:
        v_=st0['active_skill_base_physical_damage_%%_to_convert_to_%s'%t]
        # conversión de equipo/árbol: global y por tipo de skill (p. ej. «Bear Skills Convert 70% of Physical Damage to Fire»)
        v_+=S['non_skill_physical_damage_%%_to_convert_to_%s'%t]+S['physical_damage_%%_to_convert_to_%s'%t]
        if 'Bear' in tipos: v_+=S['non_skill_physical_damage_%%_to_convert_to_%s_with_bear_skills'%t]
        if v_: conv=('physical',t,min(100,v_))
    for it in b.items.values():
        for l in it.lines:
            t,_=resolver(l)
            if t in KEYWORD_CONV: conv=KEYWORD_CONV[t]
    gain={t:S['damage_+%%_gained_as_%s'%t]+S['non_skill_base_all_damage_%%_to_gain_as_%s'%t]+(S['non_skill_base_all_damage_%%_to_gain_as_%s_with_spells'%t] if 'Spell' in tipos else 0)+(S['non_skill_base_all_damage_%%_to_gain_as_%s_with_attacks'%t] if 'Attack' in tipos else 0) for t in TIPOS}
    gele={t:S['non_skill_base_elemental_damage_%%_to_gain_as_%s'%t] for t in TIPOS}
    for t in ELEM: gain[t]+=S['non_skill_base_all_damage_%_to_gain_as_cold_fire_lightning']   # «Extra Damage of all Elements» (Hate Scratch, runas)
    gain['fire']+=S['non_skill_base_all_damage_%_to_gain_as_fire_per_sacrificial_flame']*LLAMAS_SACRIFICIO(b)   # Oro's Sacrifice
    if S['non_skill_all_damage_%_to_gain_as_fire_+_per_1%_attack_block_chance']: gain['fire']+=S['non_skill_all_damage_%_to_gain_as_fire_+_per_1%_attack_block_chance']*O.get('BlockChance',0)   # Chernobog's Pillar
    for st_a,v_a in calidad_alterna(b,grupo_idx,S,sk).items():   # Gemling «Advanced Thaumaturgy»: efecto de calidad alternativo (datos del juego)
        m_a=re.match(r'active_skill_base_all_damage_%_to_gain_as_(\w+)$',st_a)
        if m_a and m_a.group(1) in TIPOS: gain[m_a.group(1)]+=v_a
    if S['grant_unholy_might_to_self_while_not_on_low_mana'] and not cond.get('low_mana'): gain['chaos']+=30*(1+S['unholy_might_granted_magnitude_+%_per_100_maximum_mana']*int(O['Mana']//100)/100)   # Unholy Might (keywords.json)
    # Into the Breach: llamas moradas de Chayula (keywords.json: 7% del daño como caos extra por carga, hasta 10), × efecto de Remnants; PoB redondea hacia abajo por carga
    for g_ in b.gemas:
        if not g_['on']: continue
        act_=[x for x in g_['gemas'] if x['on']]
        if act_ and act_[0]['nombre']=='Into the Breach':
            re_=S['remnant_effect_+%']+sum((stats_gema(x['nombre'],x['nivel'],x['calidad'])[0] or {}).get('remnant_effect_+%',0) for x in act_)
            gain['chaos']+=math.floor(7*(1+re_/100))*int(float(b.config.get('_llamas_chayula',10)))
    # Marcas con buff de daño (Freezing Mark: X% del daño como frío extra contra el objetivo marcado)
    for g_ in b.gemas:
        if not g_['on']: continue
        for x in g_['gemas']:
            if x['on'] and x['nombre']=='Freezing Mark':
                gain['cold']+=(stats_gema('Freezing Mark',x['nivel'],x['calidad'])[0] or {}).get('freezing_mark_damage_buff_damage_%_to_gain_as_cold',0)
    for x in [x for x in b.gemas[grupo_idx]['gemas'] if x['on']][1:]:   # gain de supports (Brutality: X% de todo el daño como físico extra)
        for k_,v_ in (stats_gema(x['nombre'],x['nivel'],x['calidad'])[0] or {}).items():
            m_=re.match(r'non_skill_base_all_damage_%_to_gain_as_(\w+)$',k_)
            if m_ and m_.group(1) in TIPOS: gain[m_.group(1)]+=v_
            if k_=='gain_%_of_damage_as_physical_per_20_life_cost_up_to_40_%':   # Atalui's Bloodletting (datos del juego): tope 40
                gain['physical']+=min(40,v_*int(coste_skill(b,grupo_idx,S,sk,lv)['vida']//20))
    g_main=[x['nombre'] for x in b.gemas[grupo_idx]['gemas'] if x['on']]
    if 'Embitter' in g_main:  # Embitter (datos del juego): todo el daño ganado como extra pasa a ser frío
        tot_g=sum(gain.values()); gain={t:0 for t in TIPOS}; gain['cold']=tot_g
    out={}
    add_fis=0
    if S['attack_added_physical_damage_%_of_life_cost'] and 'Attack' in tipos:
        add_fis=S['attack_added_physical_damage_%_of_life_cost']/100*coste_skill(b,grupo_idx,S,sk,lv)['vida']   # «Attacks gain added Physical damage equal to X% of their Life Cost»
    nstr=int(O['Str']//25)   # «X to Y Added Attack Fire Damage per 25 Strength» (Brutus' Lead Sprinkler)
    for t in TIPOS:
        S['attack_minimum_added_%s_damage'%t]+=S['minimum_added_%s_damage_to_attacks_per_25_strength'%t]*nstr
        S['attack_maximum_added_%s_damage'%t]+=S['maximum_added_%s_damage_to_attacks_per_25_strength'%t]*nstr
    for s,w in W.items():
        # «Attacks with this Weapon have Added Cold Damage equal to X% to Y% of maximum Mana» (local del arma)
        for t in TIPOS:
            a0=w['L'].get('local_attacks_have_added_min_%s_damage_equal_to_%%_of_maximum_mana'%t,0); a1=w['L'].get('local_attacks_have_added_max_%s_damage_equal_to_%%_of_maximum_mana'%t,0)
            if a0 or a1: w=dict(w); w['dano']=dict(w['dano']); w['dano'][t]=(w['dano'][t][0]+a0*O['Mana']/100,w['dano'][t][1]+a1*O['Mana']/100)
        base={t:[(w['dano'][t][0]+S['attack_minimum_added_%s_damage'%t]+(add_fis if t=='physical' else 0))*dm,(w['dano'][t][1]+S['attack_maximum_added_%s_damage'%t]+(add_fis if t=='physical' else 0))*dm] for t in TIPOS}
        tot=[sum(base[t][i] for t in TIPOS) for i in (0,1)]
        final={t:[0,0] for t in TIPOS}
        for t in TIPOS:
            for i in (0,1):
                if conv and t!=conv[1] and conv[0] in ('attack',t): final[conv[1]][i]+=base[t][i]*conv[2]/100; final[t][i]+=base[t][i]*(1-conv[2]/100)
                else: final[t][i]+=base[t][i]
        for t in TIPOS:
            for i in (0,1): final[t][i]+=tot[i]*gain[t]/100
        for src in TIPOS:   # gain de un tipo a otro (p. ej. físico como caos extra), sobre el daño base de ese tipo
            for dst in TIPOS:
                v_=S['non_skill_base_%s_damage_%%_to_gain_as_%s'%(src,dst)] if src!=dst else 0
                if v_:
                    for i in (0,1): final[dst][i]+=base[src][i]*v_/100
        out[s]=dict(nivel=lv,dm=dm,base=base,final=final,crit=w['crit']*(1+S['critical_strike_chance_+%']/100),mult_crit=1+(100+S['base_critical_strike_multiplier_+'])/100)
    return out,R
ENEMIGO_DEF={'res':{'fire':50,'cold':50,'lightning':50,'chaos':0,'physical':0}}
ENEMIGO_DEF_BASE=dict(ENEMIGO_DEF['res'])   # supuesto de jefe (igual que PoB por defecto); configurable
def escalar(b,out,R,cond=None):
    cond=cond or {}; S=R.st
    rage=float(b.config.get('multiplierRage',0))
    wst=float(b.config.get('multiplierWitheredStackCount',0))
    gen=S['attack_damage_+%']+S['damage_+%']
    if cond.get('frenzy_consumida',True): gen+=S['damage_+%_if_consumed_frenzy_charge_in_past_8_seconds']
    if cond.get('raro_unico',True): gen+=S['damage_+%_to_rare_and_unique_enemies']
    if cond.get('raro_unico',True) and b.config.get('enemyIsBoss')!='None': gen+=S['hit_damage_+%_vs_unique_enemies']   # objetivo jefe único
    if cond.get('low_life'): gen+=S['attack_damage_+%_when_on_low_life']
    elif cond.get('full_life'): gen+=S['attack_damage_+%_when_on_full_life']
    tipo={'physical':S['physical_damage_+%'],'fire':S['fire_damage_+%']+S['elemental_damage_+%'],'cold':S['cold_damage_+%']+S['elemental_damage_+%'],
          'lightning':S['lightning_damage_+%']+S['elemental_damage_+%'],'chaos':S['chaos_damage_+%']}
    more=1+rage/100   # keywords.json: Rage = 1% more daño de ataque por Rage
    if cond.get('raro_unico',True): more*=1+S['ascendancy_assassin_damage_vs_rare_and_unique_enemies_+%_final']/100   # Reaper's Touch
    # ---- genérico (aprendido en hechizos): tipos de la skill, condicionales de config, heraldos, supports
    tipos_sk=cond.get('_tipos',[])
    C=b.config
    if '_armas' not in cond:
        try: cond['_armas']=list(resumen(b)[0].values())
        except Exception: cond['_armas']=[]
    gen0,more0=gen,more
    if S['additive_spell_damage_modifiers_apply_to_attack_damage']:
        # Crown of Eyes: «Increases and Reductions to Spell damage also apply to Attacks»
        O_s=calcular(b)[0]
        gen+=S['spell_damage_+%']+S['spell_damage_+%_per_100_maximum_mana']*int(O_s['Mana']//100)
        if any(c_ not in ('Wand','Staff','Sceptre','Focus','Shield','Quiver','Buckler','Talisman') for c_ in [w.get('clase','') for w in cond.get('_armas',[])]): gen+=S['spell_damage_+%_while_wielding_martial_weapon']
    if 'Projectile' in tipos_sk: gen+=S['projectile_damage_+%']
    if 'Shapeshift' in tipos_sk: gen+=S['damage_+%_while_shapeshifted']
    tipo['fire']+=S['fire_damage_+%_per_rage']*rage   # «Every Rage also grants 1% increased Fire Damage»
    if 'Bow' in tipos_sk: gen+=S['bow_damage_+%']
    if 'Bow' in tipos_sk and S['arrow_speed_additive_modifiers_also_apply_to_bow_damage']:
        # Feathered Fletching: los increased de velocidad de proyectil también aplican al daño con arcos
        gen+=S['base_projectile_speed_+%']+S['projectile_speed_+%']+sum((stats_gema(y['nombre'],y['nivel'],y['calidad'])[0] or {}).get('base_projectile_speed_+%',0) for y in [x for x in b.gemas[cond.get('_grupo',b.grupo_principal)]['gemas'] if x['on']][1:])
    nail=sum(1 for k in ('conditionEnemyChilled','conditionEnemyShocked','conditionEnemyIgnited','conditionEnemyFrozen','conditionEnemyElectrocuted') if C.get(k)=='true')
    gen+=S['damage_+%_per_enemy_elemental_ailment']*nail
    activas=[x['nombre'] for g in b.gemas if g['on'] for x in g['gemas'] if x['on']]
    heraldos=[n for n in activas if n.startswith('Herald of')]
    if heraldos: gen+=S['damage_+%_while_affected_by_a_herald']
    for hn,tt in (('Herald of Ice','cold'),('Herald of Ash','fire'),('Herald of Thunder','lightning')):
        if hn in heraldos: tipo[tt]+=S['%s_damage_+%%_while_affected_by_%s'%(tt,hn.lower().replace(' ','_'))]
    for tt in ('fire','cold','lightning','chaos','physical'): tipo[tt]+=S['%s_attack_damage_+%%'%tt]
    for tt in ELEM: tipo[tt]+=S['elemental_damage_with_attack_skills_+%']
    if cond.get('crit_reciente',C.get('conditionCritRecently')=='true'): gen+=S['damage_+%_if_crit_recently']+S['attack_damage_+%_if_crit_recently']
    if C.get('conditionMoving')=='true' or cond.get('moviendo'): gen+=S['attack_damage_+%_while_moving']
    if cond.get('crit_reciente',C.get('conditionCritRecently')=='true'): gen+=S['damage_+%_if_have_crit_in_past_8_seconds']
    if cond.get('frasco_vida',True): gen+=S['damage_+%_if_used_life_flask_in_past_8_seconds']   # PoB da por usados los frascos (modo efectivo)
    clases=[w.get('clase','') for w in cond.get('_armas',[])]
    for cl,st_ in (('Sword','sword_damage_+%'),('Axe','axe_damage_+%'),('Mace','mace_damage_+%'),('Claw','claw_damage_+%'),('Dagger','dagger_damage_+%'),('Spear','spear_damage_+%'),('Flail','flail_damage_+%'),('Staff','staff_damage_+%'),('Crossbow','crossbow_damage_+%')):
        if any(cl in c for c in clases): gen+=S[st_]
    if C.get('conditionEnemyBleeding')=='true': gen+=S['attack_damage_+%_vs_bleeding_enemies']+S['damage_+%_vs_bleeding_enemies']
    # Ignite: PoB da al enemigo por prendido si la skill hace daño de fuego (puede prender) [observado en Chaos Bolt y Explosive Spear, Sin confirmar]
    prende=C.get('conditionEnemyIgnited')=='true' or any(o_.get('final',{}).get('fire',[0,0])[1]>0 for o_ in out.values())
    if prende: gen+=S['hit_damage_+%_vs_ignited_enemies']+S['damage_+%_vs_burning_enemies']
    if prende or nail or C.get('conditionEnemyBleeding')=='true' or C.get('conditionEnemyPoisoned')=='true': gen+=S['hit_damage_+%_vs_enemies_affected_by_ailments']+S['damage_+%_vs_enemies_affected_by_status_ailments']
    if S['damage_+%_per_5_of_your_lowest_attribute']:
        O_=calcular(b)[0]; gen+=S['damage_+%_per_5_of_your_lowest_attribute']*(min(O_['Str'],O_['Dex'],O_['Int'])//5)
    sk_=cond.get('_sk') or ''
    es_area=any(d_.get('id')=='is_area_damage' for d_ in (datos.skills().get(sk_,{}).get('stat_sets') or [{}])[0].get('static',{}).get('stats',[]))
    if es_area: gen+=S['attack_area_damage_+%']+S['area_damage_+%']*0   # solo si la skill hace daño de área (stat is_area_damage en skills.json; Eviscerate no lo tiene)
    if cond.get('rodeado',True): gen+=S['attack_damage_+%_while_surrounded']   # PoB lo cuenta en modo efectivo [observado]
    if cond.get('mato_reciente',True): gen+=S['damage_+%_if_enemy_killed_recently']
    clases_=[w.get('clase','') for w in cond.get('_armas',[])]
    if any('Two Hand' in c or c in ('Bow','Staff','Crossbow','Warstaff') for c in clases_):
        gen+=S['damage_+%_with_two_handed_weapons']
        if 'Melee' in tipos_sk: gen+=S['damage_+%_with_two_handed_melee_weapons']
    if 'Melee' in tipos_sk:
        gen+=S['melee_damage_+%']
        if cond.get('cerca',b.config.get('enemyDistance') in (None,'') or float(b.config.get('enemyDistance') or 0)<=20): gen+=S['melee_damage_+%_at_close_range']   # «within 2 metres»; PoB usa distancia 20 (=2 m)
    tmore={t:(1+S['_conflux_more']/100 if t in ELEM else 1.0) for t in TIPOS}
    g_main=[x for x in b.gemas[cond.get('_grupo',b.grupo_principal)]['gemas'] if x['on']]
    for x in ([] if cond.get('_sin_sup') else g_main[1:]):
        st_,_=stats_gema(x['nombre'],x['nivel'],x['calidad'])
        for k,v in (st_ or {}).items():
            if k=='support_attack_skills_elemental_damage_+%_final':
                for tt in ELEM: tmore[tt]*=1+v/100
            elif k=='support_close_combat_attack_damage_+%_final_from_distance': more*=1+v*CLOSE_COMBAT_EFECTO/100   # PoB: 30→18 (observado)
            elif k=='support_area_concentrate_area_damage_+%_final' and 'Area' in tipos_sk: more*=1+v/100   # Concentrated Area
            elif k=='support_stronger_ignites_hit_damage_+%_final': more*=1+v/100   # Searing Flame
            elif k=='support_executioner_damage_+%_final_while_on_low_life' and cond.get('low_life'): more*=1+v/100
            elif k=='support_executioner_damage_vs_enemies_on_low_life_+%_final' and cond.get('enemigo_vida_baja'): more*=1+v/100
            elif k.startswith('support') and k.endswith('_physical_damage_+%_final') and 'spell' not in k and 'maximum' not in k: tmore['physical']*=1+v/100
            elif k.startswith('support') and k.endswith('attack_damage_+%_final'): more*=1+v/100
            elif k.startswith('support') and k.endswith('_damage_+%_final') and k.count('_')<=5 and 'spell' not in k and 'minion' not in k: more*=1+v/100  # p. ej. support_deliberation_damage_+%_final
            elif k=='projectile_speed_additive_modifiers_also_apply_to_projectile_damage' and 'Projectile' in tipos_sk:
                ps_=S['base_projectile_speed_+%']+S['projectile_speed_+%']+sum((stats_gema(y['nombre'],y['nivel'],y['calidad'])[0] or {}).get('base_projectile_speed_+%',0) for y in g_main[1:])
                gen+=ps_  # Ballistics: la velocidad de proyectil también aumenta el daño (se suma aparte de Feathered Fletching)
    if not cond.get('_genericos'): gen,more,tmore=gen0,more0,{t:1.0 for t in TIPOS}  # Eviscerate tiene su propio modelo validado
    taken={t:0 for t in TIPOS}
    if S['keystone_withering_disintegration']: taken['chaos']+=5*wst*(1+S['withered_magnitude_+%']/100)   # Withered: 5% por stack (keywords.json)
    elif b.config.get('_wither_golpes')=='pob' and wst and any(x['on'] and x['nombre']=='Withering Presence' for g_ in b.gemas if g_['on'] for x in g_['gemas']):
        # keywords.json (juego): Withered = «increased Damage Over Time Taken»; PoB lo aplica también a golpes (observado en Explosive Spear). Solo para comparar con PoB.
        for t in ELEM+('chaos',): taken[t]+=5*min(10,wst)*(1+S['withered_magnitude_+%']/100)   # PoB no lo aplica al físico (observado)
    resef={t:(res_enemigo(b,t)+(ENEMIGO_DEF['res'][t]-ENEMIGO_DEF_BASE[t]) if t!='physical' else 0) for t in TIPOS}
    if cond.get('_genericos'):
        # «Enemies take X% increased Damage for each Elemental Ailment type among your Ailments on them» (Yoke of Suffering; línea partida en dos)
        for it in b.items.values():
            txt=' '.join(resolver(l)[0] for l in it.lines)
            m_=re.search(r'Enemies take (\d+)% increased Damage for each Elemental Ailment type',txt)
            if m_:
                for t in TIPOS: taken[t]+=int(m_.group(1))*nail
            if 'increase damage taken by Chill Magnitude' in txt and C.get('conditionEnemyChilled')=='true':
                for t in TIPOS: taken[t]+=float(C.get('_chill_magnitud',50))  # PoB usa 50 (máximo de Chill) [Sin confirmar]
        # penetración (no baja de 0) y maldiciones/exposición como en hechizos
        RED=enemigo_elemental(b,cond.get('_grupo',b.grupo_principal),S)
        if not cond.get('_sin_sup'): resef['chaos']=resef['chaos']-RED.get('chaos',0)
        for t in ELEM:
            r_=resef[t]-RED.get(t,0)
            p_=S['base_reduce_enemy_%s_resistance_%%'%t]+S['reduce_enemy_%s_resistance_%%'%t]+S['reduce_enemy_elemental_resistance_%']+S['base_penetrate_elemental_resistances_%']
            if 'Shapeshift' in tipos_sk: p_+=S['penetrate_elemental_resistance_%_while_shapeshifted']
            resef[t]=max(0,r_-p_) if r_>0 else r_
            if S['hits_ignore_enemy_%s_resistance'%t] or S['hits_ignore_enemy_elemental_resistances']: resef[t]=0   # «Hits ignore enemy Fire Resistance»
        # «treat resistances as negated»: PoB lo modela como resistencia invertida [Sin confirmar en juego]
        inv_=S['treat_enemy_resistances_as_negated_on_elemental_damage_hit_%_chance']
        if not cond.get('_sin_sup'):
            for x in g_main[1:]:
                inv_+=(stats_gema(x['nombre'],x['nivel'],x['calidad'])[0] or {}).get('empowered_skills_treat_enemy_resistances_as_negated_on_elemental_damage_hit_%_chance',0)
        inv_=min(100,inv_)/100
        if inv_:
            for t in ELEM:
                r0=res_enemigo(b,t)-RED.get(t,0)
                resef[t]=(1-inv_)*resef[t]+inv_*(-r0)
    res={}
    for s,o in out.items():
        h={}
        for t in TIPOS:
            f=(1+(gen+tipo[t])/100)*more*tmore[t]*(1-resef[t]/100)*(1+taken[t]/100)
            h[t]=[x*f for x in o['final'][t]]
        if cond.get('_genericos'):
            A=max(0.0,float(b.config.get('enemyArmour',0) or 0)-RED.get('armadura',0))
            dfis=(h['physical'][0]+h['physical'][1])/2*(1+min(100,o['crit'])/100*(o['mult_crit']-1))*cond.get('_more_ext',1.0)   # la armadura se evalúa con el golpe final (PoB: incluye los more posteriores)
            if A>0 and dfis>0: h['physical']=[x*(1-A/(A+10*dfis)) for x in h['physical']]
        o['_gen']=gen; o['_tipo']=dict(tipo); o['_more']=more; o['_tmore']=dict(tmore); o['_res']=dict(resef); o['_taken']=dict(taken)
        o['_pre']={t:[x*(1+(gen+tipo[t])/100)*more*tmore[t] for x in o['final'][t]] for t in TIPOS}   # golpe antes de la mitigación del enemigo (fuente de ailments)
        o['golpe']=h; o['medio_sin_crit']=sum((v[0]+v[1])/2 for v in h.values())
        o['medio']=o['medio_sin_crit']*(1+min(100,o['crit'])/100*(o['mult_crit']-1))
        res[s]=o['medio']
    return res
def stats_gema(nombre,nivel,calidad=0,calidad_stats=True):
    from . import gemas
    sk=gemas.indice().get(nombre)
    if not sk: return None,[]
    S=datos.skills(); out=collections.Counter(); tipos=[]; qvistos={}
    for sid in sk:
        s=S.get(sid)
        if not s: continue
        tipos+=s.get('active_skill',{}).get('types',[])
        for ss in s.get('stat_sets',[]):
            st=ss['static'].get('stats',[]); pl=ss['per_level'].get(str(nivel)) or ss['per_level'].get(str(max(int(x) for x in ss['per_level'])))
            pls=(pl or {}).get('stats') or []
            for i,d in enumerate(st):
                v=d.get('value')
                if i<len(pls) and pls[i] is not None: v=pls[i].get('value',v)
                if v is not None and d['id'] not in out: out[d['id']]=v
            if calidad_stats and not qvistos.get(sid):
                # la calidad se aplica una vez por skill (los stat sets extra repiten la misma lista)
                qvistos[sid]=True
                for q in ss['static'].get('quality_stats',[]):
                    for k,per in q['stats'].items(): out[k]+=per*calidad/1000
    return out,tipos
JEFE_CURSE_LESS=50   # keywords.json (juego): 50% less Curse effect on Unique monsters [Confirmado]
JEFE_EXPO_LESS=50   # keywords.json: 50% less Exposure effect on Unique monsters [Confirmado]
CURSE_INC={}
def res_enemigo(b,t):
    """Resistencia base del enemigo: config de PoB enemy<Tipo>Resist; si falta, 50 elemental contra jefe y 0 contra monstruo normal (enemyIsBoss None)."""
    v=b.config.get('enemy%sResist'%t.capitalize())
    if v not in (None,''): return float(v)
    if t in ('fire','cold','lightning'): return 0.0 if b.config.get('enemyIsBoss')=='None' else 50.0
    return 0.0
def menos_rareza(b,tipo):
    """keywords.json: 15% Magic, 30% Rare, 50% Unique menos efecto de maldición/exposición. Config de PoB enemyIsBoss: 'None' = normal."""
    r=(b.config.get('enemyIsBoss') or 'Pinnacle')
    return 0 if r=='None' else 50
def buffs_activos(b,excluir=None):
    """Efectos de skills activas no principales: buffs propios y maldiciones al enemigo."""
    ef=collections.Counter(); enemigo=collections.Counter(); usados=[]
    for i,g in enumerate(b.gemas):
        if i==excluir or not g['on']: continue
        act=[x for x in g['gemas'] if x['on']]
        if not act: continue
        blasf=any(x['nombre']=='Blasphemy' for x in act)
        sup=[x for x in act if stats_gema(x['nombre'],1)[0] is not None and x['nombre'] not in('Blasphemy',) and not ('AppliesCurse' in stats_gema(x['nombre'],1)[1]) and not ('Persistent' in stats_gema(x['nombre'],1)[1])]
        sup=[x for x in sup if x is not act[0]]
        lv_sup=q_sup=0; bl_final=0
        for x in sup:
            st0,_=stats_gema(x['nombre'],x['nivel'],0)
            lv_sup+=st0.get('supported_active_skill_gem_level_+',0); q_sup+=st0.get('supported_active_skill_gem_quality_%',0)
            if st0.get('supported_active_skill_gem_level_+_if_two_other_supports') and len(sup)>=3: lv_sup+=st0['supported_active_skill_gem_level_+_if_two_other_supports']
        if blasf:
            stb,_=stats_gema('Blasphemy',[x for x in act if x['nombre']=='Blasphemy'][0]['nivel'])
            bl_final=stb.get('support_blasphemy_curse_effect_+%_final',0)
        tipos0=stats_gema(act[0]['nombre'],1)[1]
        if 'Persistent' in tipos0:
            for x in sup:
                st0,_=stats_gema(x['nombre'],x['nivel'],0)
                ef['attack_damage_+%_when_on_low_life']+=st0.get('support_attack_damage_spirit_cost_attack_damage_+%_on_low_life',0)
        for x in act:
            st,tipos=stats_gema(x['nombre'],x['nivel']+lv_sup,x['calidad']+q_sup)
            if not st: continue
            if 'AppliesCurse' in tipos and not blasf and x is not act[0]: continue
            if 'AppliesCurse' in tipos:
                enemigo['chaos_res']+=st.get('base_skill_buff_chaos_damage_resistance_%_to_apply',0)*(1+st.get('curse_effect_+%',0)/100+CURSE_INC.get('v',0)/100)*(1+bl_final/100)*(1-menos_rareza(b,'curse')/100)
                usados.append(x['nombre']); continue
            if x is not act[0]: continue
            if 'Buff' in tipos or 'Persistent' in tipos:
                # calidad alternativa (Gemling) de buffs: p. ej. Herald of Ash «X% increased Fire Damage»
                sk_b=skill_de(x)
                if '_S' not in ef.__dict__: ef.__dict__['_S']=calcular(b)[1].st
                for st_a,v_a in calidad_alterna(b,i,ef.__dict__['_S'],sk_b).items():
                    m_a=re.match(r'herald_of_\w+?_(fire|cold|lightning|physical|chaos)_damage_\+%$',st_a)
                    if m_a: ef['%s_damage_+%%'%m_a.group(1)]+=math.floor(v_a)
            if 'Persistent' in tipos or 'Banner' in tipos or 'Buff' in tipos:
                if '_S' not in ef.__dict__: ef.__dict__['_S']=calcular(b)[1].st
                S_=ef.__dict__['_S']
                fb=1.0
                if 'Banner' in tipos or 'Aura' in tipos:
                    # magnitud de aura/estandarte: increased Aura Magnitudes (+ Banner) × finales de supports (Enduring Legacy −50%)
                    fb=1+(S_['aura_effect_+%']+(S_['banner_aura_effect_+%']*(2 if b.config.get('_banner_doble')=='pob' else 1) if 'Banner' in tipos else 0))/100
                    # _banner_doble: PoB cuenta los nodos de «Banner Aura Magnitudes» dos veces (como mod del jugador y de la skill); solo para comparar [observado: 25→77]
                    for y in act[1:]: fb*=1+(stats_gema(y['nombre'],y['nivel'],y['calidad'])[0] or {}).get('enduring_legacy_aura_effect_+%_final',0)/100
                ef['attack_speed_+%']+=math.floor(st.get('base_skill_buff_banner_attack_speed_+%_to_apply',0)*fb)
                ef['accuracy_rating_+%']+=math.floor(st.get('base_skill_buff_banner_accuracy_+%_to_apply',0)*fb)
                ef['_attack_more']+=math.floor(st.get('base_skill_buff_attack_damage_+%_final_to_apply',0)*fb)
                ef['skill_speed_+%']+=math.floor(st.get('base_skill_aura_buff_skill_speed_+%_to_apply',0)*fb)   # Transience
                if st.get('skill_elemental_conflux_active_element_damage_+%_final'):
                    ef['_conflux_more']+=st['skill_elemental_conflux_active_element_damage_+%_final']/3   # un elemento activo al azar: PoB reparte 1/3 a cada uno
                ef['skill_speed_+%']+=st.get('charge_mastery_skill_speed_+%_with_frenzy_charges',0)
                ef['critical_strike_chance_+%']+=st.get('charge_mastery_crit_chance_+%_with_power_charges',0)
                ef['rage_effect_+%']+=math.floor(st.get('skill_base_rage_effect_+%_to_apply',0))
                usados.append(x['nombre'])
    return ef,enemigo,usados

def vida_reservada_pct(b,S=None):
    pct=0
    if S is not None: pct+=S['life_reserved_by_stat_only_for_midnight_bargain_and_infernalist_%']
    for g in b.gemas:
        if not g['on']: continue
        act=[x for x in g['gemas'] if x['on']]
        if not any(x['nombre']=="Atziri's Communion" for x in act): continue
        st,_=stats_gema("Atziri's Communion",1)
        per=st.get('skill_reserves_X_life_permyriad_per_spirit_instead_of_spirit',0)/100
        spirit=0
        if act[0]['nombre']=='Blasphemy':
            stb,_=stats_gema('Blasphemy',act[0]['nivel'])
            ncurse=sum(1 for x in act if 'AppliesCurse' in stats_gema(x['nombre'],1)[1])
            spirit=stb.get('blasphemy_base_spirit_reservation_per_socketed_curse',0)*ncurse
        else:
            sk=gemas.indice().get(act[0]['nombre'],[None])[0]
            Sd=datos.skills().get(sk,{}) if sk else {}
            pl=Sd.get('per_level',{}).get(str(act[0]['nivel']),{})
            spirit=(pl.get('reservations') or Sd.get('static',{}).get('reservations') or {}).get('spirit',0)
            for x in act[1:]:  # supports que reservan espíritu (p. ej. Clarity II)
                skx=gemas.indice().get(x['nombre'],[None])[0]
                spirit+=(datos.skills().get(skx,{}).get('static',{}).get('reservations') or {}).get('spirit',0) if skx else 0
        if S is not None and spirit:
            ef_=S['reservation_efficiency_+%_of_non_minion_skills']+S['base_reservation_efficiency_+%']
            spirit=math.ceil(spirit/(1+ef_/100))  # eficiencia de reserva (Lich: 100 → 91, PoB 60.01% de vida)
        pct+=spirit*per
    return pct
def dps(b,grupo,cond=None,buffs=True):
    cond=dict(cond or {})
    out,R=golpe(b,grupo,cond)
    if 'low_life' not in cond: cond['low_life']=vida_reservada_pct(b,R.st)>=65 or b.config.get('conditionLowLife')=='true'
    cond['_grupo']=grupo; cond['_sk'],_,cond['_tipos']=nivel_skill(b,grupo,R); cond.setdefault('_genericos',True)
    CURSE_INC['v']=R.st['curse_effect_+%']+R.st['curse_effectiveness_+%']
    ef,en,us=buffs_activos(b,excluir=grupo) if buffs else ({},{},[])
    if en.get('chaos_res'): en=dict(en); en['chaos_res']=int(en['chaos_res'])+R.st['enemies_chaos_resistance_%_while_cursed']
    if not cond.get('carga_poder',False): ef=dict(ef); ef.pop('critical_strike_chance_+%',None)
    for k,v in ef.items(): R.st[k]+=v
    # multiplicador de crítico extra: marcas activas (p. ej. Sniper's Mark, stat del enemigo) y 2H melee
    mk=0
    for g_ in b.gemas:
        if not g_['on']: continue
        for x in g_['gemas']:
            if not x['on']: continue
            t_=stats_gema(x['nombre'],1)[1]
            if 'Mark' in t_:
                st_=stats_gema(x['nombre'],nivel_gema(R.st,x,t_),x['calidad'])[0] or {}
                mk=max(mk,st_.get('enemy_additional_critical_strike_multiplier_against_self',0)*(1+R.st['mark_effect_+%']/100))   # sin reducción por rareza [Sin confirmar: config sin jefe]
    W0,_,_=resumen(b)
    dos_manos=any('Two Hand' in w.get('clase','') for w in W0.values())
    for s,o in out.items():
        o['crit']=o['crit']*(1+ef.get('critical_strike_chance_+%',0)/100)
        o['crit']+=DEBILIDAD_CRITICA(b)
        o['mult_crit']+=mk/100+(R.st['two_handed_melee_critical_strike_multiplier_+']/100 if dos_manos and 'Melee' in cond.get('_tipos',[]) else 0)
        o['mult_crit']+=(R.st['critical_strike_multiplier_+_vs_unique_enemies'] if cond.get('raro_unico',True) else 0)/100
        if any('Dagger' in w.get('clase','') for w in W0.values()): o['mult_crit']+=R.st['critical_strike_multiplier_with_dagger_+']/100
        o['_mc_acc']=True
    viejo=dict(ENEMIGO_DEF['res']); ENEMIGO_DEF['res']['chaos']+=en.get('chaos_res',0)
    rage0=b.config.get('multiplierRage',0)
    try:
        b.config['multiplierRage']=float(rage0 or 0)*(1+R.st['rage_effect_+%']/100)
        cond['_more_ext']=1+R.st['_attack_more']/100
        m=escalar(b,out,R,cond)
    finally:
        b.config['multiplierRage']=rage0; ENEMIGO_DEF['res'].update(viejo)
    more=1+R.st['_attack_more']/100
    m={k:v*more for k,v in m.items()}
    W,_,_=resumen(b); v,inc,dual=velocidad(b,W,R,cond)
    avg=sum(m.values())/len(m); spd=sum(v.values())/len(v)
    mult=1.0
    # Probabilidad de impactar (ataques): hit = A·1.25·100 / (A + E·0.3), entre 5% y 100% (mobalytics/poe2wiki).
    # A = base por nivel + 6 por Destreza (keywords.json) + planos, × increased. Base por nivel: PoB usa 6·(nivel−1) (294 a nivel 50); poe2db da 3/nivel [Sin confirmar].
    S=R.st; O_=calcular(b)[0]
    W_,_,_=resumen(b)
    acc_loc=sum(w['L'].get('local_accuracy_rating',0) for w in W_.values())/max(1,len(W_))
    A=(6*(b.nivel-1)+6*O_['Dex']+S['accuracy_rating']+S['base_accuracy_rating']+acc_loc)
    inc_a=S['accuracy_rating_+%']+(S['bow_accuracy_rating_+%'] if 'Bow' in cond.get('_tipos',[]) else 0)
    if cond.get('rodeado',True): inc_a+=S['accuracy_rating_+%_while_surrounded']
    A*=1+inc_a/100
    if S['critical_hit_damage_bonus_+1%_per_X_accuracy_rating']:
        extra_mc=int(A//S['critical_hit_damage_bonus_+1%_per_X_accuracy_rating'])/100   # «+1% Critical Damage Bonus per X Accuracy Rating»
        m={k:v for k,v in m.items()}
        for s_,o_ in out.items():
            f0=1+min(100,o_['crit'])/100*(o_['mult_crit']-1); f1=1+min(100,o_['crit'])/100*(o_['mult_crit']+extra_mc-1)
            if s_ in m: m[s_]*=f1/f0
        avg=sum(m.values())/len(m)
    E=float(b.config.get('enemyEvasion',0) or 0)
    hit=1.0 if (E<=0 or S['global_always_hit']) else max(0.05,min(1.0,A*1.25/(A+E*0.3)))
    mult*=hit
    # Infernal Step (datos del juego): N golpes = base + extra × llamas; las repeticiones van con +X% velocidad final; daño +Y% final por llama
    st_sk=collections.Counter({d_['id']:d_.get('value',0) for ss_ in (datos.skills().get(cond.get('_sk',''),{}).get('stat_sets') or [])[:1] for d_ in ss_['static'].get('stats',[])})
    if st_sk['passions_rebuke_base_flicker_count']:
        ll=LLAMAS_SACRIFICIO(b)
        N=st_sk['passions_rebuke_base_flicker_count']+st_sk['passions_rebuke_extra_flickers_per_sacrificial_flame_stack']*ll
        spd*=N/(1+(N-1)/(1+st_sk['flicker_strike_repeat_attack_speed_+%_final']/100))
        mult*=1+st_sk['damage_+%_final_per_sacrificial_flame_stack']*ll/100
        mult_dano=1+st_sk['damage_+%_final_per_sacrificial_flame_stack']*ll/100
    # Réplicas de supports (Tectonic Slams: N réplicas con X% less); PoB las suma al DPS [observado]
    for x in [x for x in b.gemas[grupo]['gemas'] if x['on']][1:]:
        st_=stats_gema(x['nombre'],x['nivel'],x['calidad'])[0] or {}
        if st_.get('number_of_dual_cascade_aftershocks'):
            mult*=1+st_['number_of_dual_cascade_aftershocks']*(1+st_.get('aftershock_damage_+%_final_from_support_dual_cascade_aftershocks',0)/100)
    # Barrage (datos del juego): el ataque potenciado se repite N veces (+1 por carga de frenesí consumida) y las repeticiones hacen X% less; PoB lo cuenta siempre activo
    if 'Projectile' in cond.get('_tipos',[]):
        for g_ in b.gemas:
            if not g_['on']: continue
            for x in g_['gemas']:
                if x['on'] and x['nombre']=='Barrage':
                    st_,_=stats_gema('Barrage',x['nivel'],x['calidad'])
                    rep=st_.get('empower_barrage_base_number_of_barrage_repeats',0)+st_.get('empower_barrage_number_of_barrage_repeats_per_frenzy_charge',0)*int(float(b.config.get('_frenesi_barrage',0)))
                    mult*=1+rep*(1-st_.get('empower_barrage_damage_-%_final_with_repeated_projectiles',0)/100)
    ign=None
    try:
        fuentes=[]
        for s_,o_ in out.items():
            f_=[x*(1+R.st['_attack_more']/100)*(mult_dano if 'mult_dano' in dir() else 1) for x in o_['_pre']['fire']]
            fuentes.append((f_,o_['crit']*hit,o_['mult_crit']))
        cond['_taken_dot']=o_['_taken'] if out else {}
        cond['_golpes_por_uso']=(mult/hit if hit else mult)/(mult_dano if 'mult_dano' in dir() else 1)   # proyectiles/repeticiones que golpean (PoB «DPS multiplier for this skill»)
        cond['_stp']=stats_gema(datos.skills()[cond['_sk']]['active_skill'].get('display_name',''),nivel_skill(b,grupo,R)[1],0)[0] or {}
        ign=ignite(b,R.st,fuentes,spd,hit,b.gemas[grupo],cond.get('_tipos',[]),o_['_res'] if out else {},cond)
    except Exception as e: ign=None
    return dict(medio=avg,velocidad=spd,dps=avg*spd*mult,buffs=us,manos=m,mult_dps=mult,ignite=ign)

CLOSE_COMBAT_EFECTO=0.6   # Close Combat «from distance»: fracción del máximo según distancia (supuesto del oráculo: 30→18)
def supports_de(b,grupo):
    g=b.gemas[grupo]; act=[x for x in g['gemas'] if x['on']]
    return {x['nombre']:stats_gema(x['nombre'],x['nivel'],x['calidad'])[0] for x in act[1:]}
def dps_eviscerate(b,grupo,cond=None):
    cond=dict(cond or {})
    if 'low_life' not in cond: cond['low_life']=vida_reservada_pct(b)>=65
    main=[x for x in b.gemas[grupo]['gemas'] if x['on']][0]
    out,R=golpe(b,grupo,cond); S=R.st
    lvl=list(out.values())[0]['nivel']
    st,_=stats_gema('Eviscerate',lvl,main['calidad'])
    sup=supports_de(b,grupo)
    CURSE_INC['v']=S['curse_effect_+%']
    ef,en,us=buffs_activos(b,excluir=grupo)
    if not cond.get('carga_poder',False): ef=dict(ef); ef.pop('critical_strike_chance_+%',None)
    for k,v in ef.items(): S[k]+=v
    frenzy=3+S['maximum_frenzy_charges_+']+S['max_frenzy_charges']   # 3 por defecto (poe2db) + mods
    if b.config.get('overrideFrenzyCharges') not in (None,''): frenzy=min(frenzy,int(float(b.config['overrideFrenzyCharges'])))  # cargas fijadas en la config
    if b.config.get('useFrenzyCharges')!='true' and not cond.get('frenesi'): frenzy=0   # PoB: sin «usar cargas de frenesí» en la config, Eviscerate no consume cargas
    heighten=sum(x.get('chance_%_to_double_effect_of_removing_charges',0) for x in sup.values())
    N=frenzy*st['eviscerate_number_of_flickers_per_frenzy_charges_consumed']*(1+heighten/100) if frenzy else 1
    more=(1+st['skill_kill_zone_damage_+%_final_per_flicker']*(N-1)/2/100)
    for n,x in sup.items():
        more*=1+x.get('support_close_combat_attack_damage_+%_final_from_distance',0)*CLOSE_COMBAT_EFECTO/100
        if cond['low_life']: more*=1+x.get('support_executioner_damage_+%_final_while_on_low_life',0)/100
        more*=1+x.get('support_rageforged_enraged_damage_+%_final',0)/100
    fis_more=1.0; vel_more=1.0; ele_more=1.0
    for n,x in sup.items():
        fis_more*=1+x.get('support_melee_physical_damage_+%_final',0)/100       # Heavy Swing: más daño físico
        ele_more*=1+x.get('support_steel_infusion_elemental_damage_+%_final',0)/100   # Brutality: menos elemental
        vel_more*=1+x.get('support_melee_physical_damage_attack_speed_+%_final',0)/100   # Heavy Swing: menos velocidad
    more*=1+S['_attack_more']/100
    CURSE_INC['v']=S['curse_effect_+%']
    if en.get('chaos_res'): en=dict(en); en['chaos_res']=int(en['chaos_res'])+S['enemies_chaos_resistance_%_while_cursed']
    viejo=dict(ENEMIGO_DEF['res']); ENEMIGO_DEF['res']['chaos']+=en.get('chaos_res',0)
    rage0=b.config.get('multiplierRage',0)
    cond.update(_genericos=True,_sin_sup=True,_grupo=grupo,_tipos=nivel_skill(b,grupo,R)[2],_more_ext=more*fis_more)
    try:
        b.config['multiplierRage']=float(rage0 or 0)*(1+S['rage_effect_+%']/100)
        m=escalar(b,out,R,cond)
    finally:
        b.config['multiplierRage']=rage0; ENEMIGO_DEF['res'].update(viejo)
    if fis_more!=1.0 or ele_more!=1.0:
        for s_,o_ in out.items():
            g_=o_['golpe']; tot=sum((v[0]+v[1])/2 for v in g_.values()); fis=(g_['physical'][0]+g_['physical'][1])/2
            ele=sum((g_[t][0]+g_[t][1])/2 for t in ELEM)
            if tot: m[s_]*=(tot+fis*(fis_more-1)+ele*(ele_more-1))/tot
    m={k:v*more for k,v in m.items()}
    rage=float(rage0 or 0)
    for x in sup.values(): S['attack_speed_+%']+=x.get('support_medveds_felling_attack_speed_+%_per_5_rage',0)*rage/5
    cond.setdefault('_sk',nivel_skill(b,grupo,R)[0])
    W,_,_=resumen(b); v,inc,dual=velocidad(b,W,R,cond)
    eff=N/(N/(1+st['eviscerate_attack_speed_+%_final_while_flickering']/100)+1) if frenzy else 1.0
    fdual=1  # el «1.40 de doble arma» era el attack_speed_multiplier +40 de Eviscerate (skills.json)
    spd=sum(v.values())/len(v)*eff*fdual  # la velocidad de supports (Heavy Swing) ya la aplica velocidad()
    return dict(golpes=N,more=more,medio=sum(m.values())/len(m),velocidad=spd,dps=sum(m.values())*spd,manos=m,_out=out)
ELEM=('fire','cold','lightning')
def hechizo(b,grupo,cond=None):
    cond=dict(cond or {})
    g=b.gemas[grupo]; act=[x for x in g['gemas'] if x['on'] and not datos.skills().get(gemas.indice().get(x['nombre'],[''])[0],{}).get('is_support')]
    main=act[min(len(act),g.get('activa',1))-1]
    sk=skill_de(main); Sd=datos.skills()[sk]; tipos=Sd['active_skill']['types']
    O,R=calcular(b); S=R.st
    lv=main['nivel']+S['all_skill_gem_level_+']
    if 'Spell' in tipos: lv+=S['spell_skill_gem_level_+']
    col_=COLOR_GEMA().get(sk)
    if col_: lv+=S['%s_skill_gem_level_+'%{'r':'strength','g':'dexterity','b':'intelligence'}[col_]]
    if main.get('corrupta'): lv+=S['corrupted_skill_gem_level_+']
    for t in ELEM+('chaos','physical'):
        if t.capitalize() in tipos: lv+=S['%s_spell_skill_gem_level_+'%t]*('Spell' in tipos)+S['%s_skill_gem_level_+'%t]
    for t in tipos:
        if t.lower() not in ELEM+('chaos','physical','spell'): lv+=S['%s_skill_gem_level_+'%t.lower()]
    # «+N to Level of all <Skill> Skills» (p. ej. Prism of Belief): por nombre de la skill
    nom=Sd['active_skill'].get('display_name',main['nombre'])
    for it in list(b.items.values())+list(b.joyas.values()):
        for l in it.lines:
            m=re.search(r'\+(\d+) to Level of all (.+?) Skills?$',re.sub(r'\{[^}]*\}','',l))
            if m and m.group(2)==nom: lv+=int(m.group(1))
    ss=Sd['stat_sets'][0]
    pl=ss['per_level'].get(str(int(lv))) or ss['per_level'][max(ss['per_level'],key=int)]
    st={}
    for i,d in enumerate(ss['static'].get('stats',[])):
        v=d.get('value'); pls=pl.get('stats') or []
        if i<len(pls) and pls[i] is not None: v=pls[i].get('value',v)
        if v is not None: st[d['id']]=v
    base={t:[st.get('spell_minimum_base_%s_damage'%t,0),st.get('spell_maximum_base_%s_damage'%t,0)] for t in TIPOS}
    if S['keystone_fire_spells_become_chaos_spells'] and 'Fire' in tipos:   # Blackflame Covenant: los hechizos de fuego convierten 100% fuego → caos
        base['chaos']=[base['chaos'][i]+base['fire'][i] for i in (0,1)]; base['fire']=[0,0]
    tot=[sum(base[t][i] for t in TIPOS) for i in (0,1)]
    gain={t:S['damage_+%%_gained_as_%s'%t]+S['non_skill_base_all_damage_%%_to_gain_as_%s'%t]+(S['non_skill_base_all_damage_%%_to_gain_as_%s_with_spells'%t] if 'Spell' in tipos else 0) for t in TIPOS}
    gele={t:S['non_skill_base_elemental_damage_%%_to_gain_as_%s'%t] for t in TIPOS}
    otras=[x['nombre'] for i,g2 in enumerate(b.gemas) if i!=grupo and g2['on'] for x in g2['gemas'] if x['on']]
    # Demon Form es una transformación (shapeshift): si está activa, cuentan los «while shapeshifted»
    cond.setdefault('transformado','Demon Form' in otras or b.config.get('_shapeshift')=='pob')
    costes=(Sd.get('static') or {}).get('costs') or {}
    cv_juego=('Life' in costes or 'LifePercent' in costes) or ('Mana' in costes or (pl.get('costs') or {}).get('Mana') or any((v.get('costs') or {}).get('Mana') for v in Sd.get('per_level',{}).values())) and (S['spells_cost_life_instead_of_mana_%']>0 or S['keystone_blood_magic']>0)
    # PoB solo cuenta coste de vida «plano» (no el % de vida como Exsanguinate): opción _coste_vida='pob' (observado en salida)
    cv_pob=bool(any((v.get('costs') or {}).get('Mana') for v in Sd.get('per_level',{}).values()) and (S['spells_cost_life_instead_of_mana_%']>0 or S['keystone_blood_magic']>0))
    sup_vida=any((stats_gema(x['nombre'],x['nivel'],x['calidad'])[0] or {}).get('base_skill_cost_life_instead_of_mana_%',0) for x in g['gemas'] if x['on'])   # Atalui's Bloodletting
    cv_juego=cv_juego or sup_vida; cv_pob=cv_pob or sup_vida
    cond.setdefault('coste_vida',cv_pob if b.config.get('_coste_vida')=='pob' else cv_juego)
    if sup_vida:   # Atalui's Bloodletting: 2% de físico extra por 20 de coste de vida, tope 40
        for x in g['gemas']:
            v_=(stats_gema(x['nombre'],x['nivel'],x['calidad'])[0] or {}).get('gain_%_of_damage_as_physical_per_20_life_cost_up_to_40_%',0) if x['on'] else 0
            if v_: gain['physical']+=min(40,v_*int(coste_skill(b,grupo,S,sk,int(lv))['vida']//20))
    if cond['transformado']:
        for t in TIPOS: gain[t]+=S['non_skill_base_all_damage_%%_to_gain_as_%s_while_shapeshifted'%t]
    # Pyromantic Pact (datos del juego): 4% como fuego extra por cada 100 de maná actual; doble con High Mana
    if 'Spell' in tipos and 'Channel' not in tipos:
        if any(i!=grupo and g2['on'] and any(x['on'] and x['nombre']=='Pyromantic Pact' for x in g2['gemas']) for i,g2 in enumerate(b.gemas)):
            gain['fire']+=4*int(O['Mana']//100)*(2 if cond.get('mana_alto') else 1)
        if any(i!=grupo and g2['on'] and any(x['on'] and x['nombre']=='Archmage' for x in g2['gemas']) for i,g2 in enumerate(b.gemas)):
            sa,_=stats_gema('Archmage',20); gain['lightning']+=sa.get('archmage_all_damage_%_to_gain_as_lightning_to_grant_to_non_channelling_spells_per_100_max_mana',4)*int(O['Mana']//100)
    tele=[sum(base[t][i] for t in ELEM) for i in (0,1)]
    # «random element»: PoB reparte a partes iguales entre los tres elementos (media)
    for (src,dst),v in collections.Counter(cond.get('gain_sup',{})).items():
        if src=='all': gain[dst]+=v
    # Unholy Might (keywords.json): 30% de todo el daño como caos extra
    if S['grant_unholy_might_to_self_while_not_on_low_mana'] or cond.get('unholy_might'):
        gain['chaos']+=30*(1+S['unholy_might_granted_magnitude_+%_per_100_maximum_mana']*int(O['Mana']//100)/100)   # Blackened Heart: magnitud +4% por 100 de maná
    for t in ELEM: gain[t]+=S['non_skill_base_all_damage_%_to_gain_as_random_element']/3+S['non_skill_base_all_damage_%_to_gain_as_cold_fire_lightning']
    final={t:[base[t][i]+tot[i]*gain[t]/100+tele[i]*gele[t]/100 for i in (0,1)] for t in TIPOS}
    # gain de un tipo concreto a otro (p. ej. Esh's Radiance: 40% del rayo como caos extra); sobre el daño base de ese tipo
    gs=collections.Counter(cond.get('gain_sup',{}))
    for src in TIPOS:
        for dst in TIPOS:
            v=gs[(src,dst)]+S['non_skill_base_%s_damage_%%_to_gain_as_%s'%(src,dst)]
            if src=='physical': v+=0
            if v and src!=dst:
                for i in (0,1): final[dst][i]+=base[src][i]*v/100
    tr=cond['transformado']
    gen=S['damage_+%']+S['spell_damage_+%']+(S['damage_+%_while_shapeshifted'] if tr else 0)+(S['spell_damage_+%_with_spells_that_cost_life'] if cond['coste_vida'] else 0)
    # golpes contra enemigos con Ignite: PoB lo cuenta si el enemigo está marcado con Ignite o si la skill hace daño de fuego (puede prender) [observado, Sin confirmar]
    prende_=b.config.get('conditionEnemyIgnited')=='true' or final['fire'][1]>0
    if prende_: gen+=S['hit_damage_+%_vs_ignited_enemies']+S['damage_+%_vs_burning_enemies']
    if prende_ or any(b.config.get(k_)=='true' for k_ in ('conditionEnemyChilled','conditionEnemyShocked','conditionEnemyFrozen','conditionEnemyPoisoned','conditionEnemyBleeding')):
        gen+=S['damage_+%_vs_enemies_affected_by_status_ailments']+S['hit_damage_+%_vs_enemies_affected_by_ailments']
    # PoB (observado en salida): da «crit recently» por hecho en hechizos lanzados a mano con crítico > 0, no en los activados [Sin confirmar]
    crit0=ss['static'].get('crit_chance',0)>0 if isinstance(ss.get('static'),dict) else False
    cond.setdefault('activado',any('Meta' in (stats_gema(x['nombre'],1)[1] or []) for x in b.gemas[grupo]['gemas'] if x['on']))
    metas=[stats_gema(x['nombre'],1)[1] or [] for x in b.gemas[grupo]['gemas'] if x['on'] and 'Meta' in (stats_gema(x['nombre'],1)[1] or [])]
    invocada=any('Invocation' in t_ for t_ in metas)
    # Invocaciones (Spellslinger): PoB sí da «crit recently» (observado en Comet con Spellslinger)
    cond.setdefault('critico_reciente',b.config.get('conditionCritRecently')=='true' or (crit0 and (not cond['activado'] or invocada)))
    if invocada: gen+=S['damage_+%_with_invocated_spells']
    if metas or 'Triggered' in tipos: gen+=S['triggered_spell_spell_damage_+%']
    gen+=S['spell_damage_+%_if_have_crit_recently'] if cond.get('critico_reciente') else 0
    gen+=S['spell_damage_+%_per_100_maximum_mana']*int(O['Mana']//100)
    gen+=S['spell_damage_+%_per_10_spirit']*int(O['Spirit']//10)   # «X% increased Spell Damage per 10 Spirit»
    C=b.config
    cond.setdefault('raro_unico',True)  # objetivo por defecto: jefe (Unique)
    gen+=S['damage_+%_to_rare_and_unique_enemies'] if cond['raro_unico'] else 0
    gen+=S['hit_damage_+%_vs_unique_enemies'] if (cond['raro_unico'] and b.config.get('enemyIsBoss')!='None') else 0
    hay_charm=any(s.startswith('Charm') for s in b.items)
    gen+=S['damage_+%_while_using_charm'] if cond.get('usando_charm',hay_charm) else 0
    ail=any(C.get(k)=='true' for k in ('conditionEnemyIgnited','conditionEnemyChilled','conditionEnemyShocked','conditionEnemyPoisoned','conditionEnemyBleeding','conditionEnemyFrozen'))
    gen+=S['hit_damage_+%_vs_enemies_affected_by_ailments'] if cond.get('enemigo_con_ailment',ail) else 0
    if S['gain_arcane_surge_on_crit_%_chance'] or S['base_should_have_arcane_surge_from_stat'] or cond.get('arcane_surge') or b.config.get('buffArcaneSurge')=='true': gen+=S['spell_damage_+%_while_you_have_arcane_surge']
    nail=sum(1 for k in ('conditionEnemyChilled','conditionEnemyShocked','conditionEnemyIgnited','conditionEnemyFrozen','conditionEnemyElectrocuted') if C.get(k)=='true')
    gen+=S['damage_+%_per_enemy_elemental_ailment']*nail
    if ('Area' in tipos or 'AreaSpell' in tipos) and 'Spell' in tipos: gen+=S['spell_area_damage_+%']
    if 'Projectile' in tipos: gen+=S['projectile_damage_+%']
    if 'Area' in tipos or 'AreaSpell' in tipos: gen+=S['area_damage_+%']
    rabia=int(float(C.get('multiplierRage',0) or 0))
    gen+=S['spell_damage_+%_per_rage']*rabia
    gen+=S['spell_damage_+%_if_minion_died_recently'] if cond.get('esbirro_muerto') else 0
    ele=S['elemental_damage_+%']+(S['elemental_damage_+%_while_shapeshifted'] if tr else 0)
    inc={t:gen+S['%s_damage_+%%'%t]+(ele if t in ELEM else 0) for t in TIPOS}
    more=1.0; PINNACLE[0]=0
    for _,v in R.src.get('foci_mod_all_spell_damage_+%_final',[]): more*=1+v/100  # cada línea «more» es un multiplicador aparte
    if cond.get('raro_unico',True): more*=1+S['ascendancy_assassin_damage_vs_rare_and_unique_enemies_+%_final']/100   # Reaper's Touch
    if cond['coste_vida']:
        for _,v in R.src.get('abyss_mod_spell_damage_+%_final_with_spells_that_cost_life',[]): more*=1+v/100   # «more Spell Damage with Spells that cost Life»
    if S['keystone_pain_attunement'] and cond.get('vida_baja',vida_reservada_pct(b,S)>=65) and b.config.get('conditionBeenHitRecently')=='true':
        more*=1.20  # Pain Attunement (texto GGG): 20% more damage 8 s tras recibir un golpe en Low Life
    # Pinnacle of Power (datos del juego): X% more elemental por carga de poder consumida; Heightened Charges: 25% de doblar el efecto → ×1.25 esperado
    if any(t in ELEM for t in ('cold','fire','lightning')):
        for i2,g2 in enumerate(b.gemas):
            if i2==grupo or not g2['on']: continue
            act2=[x for x in g2['gemas'] if x['on']]
            for x in act2:
                if x['nombre']=='Pinnacle of Power':
                    st2,_=stats_gema(x['nombre'],nivel_gema(S,x,stats_gema(x['nombre'],1)[1]),x['calidad'])
                    ncar=int(float(b.config.get('_cargas_poder',3+S['max_power_charges']))) if b.config.get('usePowerCharges')=='true' or cond.get('cargas_poder') else 0
                    dob=1+sum((stats_gema(y['nombre'],y['nivel'],y['calidad'])[0] or {}).get('chance_%_to_double_effect_of_removing_charges',0) for y in act2)/100
                    PINNACLE[0]=st2.get('elemental_power_elemental_damage_+%_final_per_power_charge',0)*ncar*dob
                    break
            else: continue
            break
    for i2,g2 in enumerate(b.gemas):
        if i2==grupo or not g2['on']: continue
        for x in g2['gemas']:
            if x['on'] and x['nombre']=='Sigil of Power':
                st2,t2=stats_gema(x['nombre'],nivel_gema(S,x,stats_gema(x['nombre'],1)[1]),x['calidad'])
                more*=1+st2.get('circle_of_power_spell_damage_+%_final_per_stage',0)*int(float(b.config.get('sigilOfPowerStages',1)))/100
    if 'Demon Form' in otras:
        sd,_=stats_gema('Demon Form',20); more*=1+sd.get('demon_form_spell_damage_+%_final_per_stack',3)*int(float(b.config.get('demonFormStacks',0)))/100
    # resistencia efectiva del enemigo: penetración no baja de 0; «treat as negated» (PoB lo trata como invertir) [Sin confirmar]
    pen={t:S['base_reduce_enemy_%s_resistance_%%'%t]+S['reduce_enemy_%s_resistance_%%'%t]+(S['reduce_enemy_elemental_resistance_%']+S['base_penetrate_elemental_resistances_%'] if t in ELEM else 0) for t in TIPOS}
    global RED_EN
    RED_EN=enemigo_elemental(b,grupo,S) if cond.get('buffs',True) else {}
    inv=S['treat_enemy_resistances_as_negated_on_elemental_damage_hit_%_chance']/100
    efm={}
    for t in TIPOS:
        r=ENEMIGO_DEF.get(t,0) if isinstance(ENEMIGO_DEF,dict) else 0
        r=(res_enemigo(b,t)-RED_EN.get(t,0)) if t in ELEM+('chaos',) else 0
        rn=max(0,r-pen[t]) if r>0 else r  # la penetración no baja de 0
        if t in ELEM and (S['hits_ignore_enemy_%s_resistance'%t] or S['hits_ignore_enemy_elemental_resistances']): rn=0; r=0
        re_=(1-inv)*rn+(inv*(-r) if t in ELEM else inv*rn)
        efm[t]=1-re_/100
    mr=round(more,2) if b.config.get('_redondeo')=='pob' else more  # PoB redondea el more total a 2 decimales (observado en salida)
    pinn={t:(1+PINNACLE[0]/100 if t in ELEM else 1.0) for t in TIPOS}
    maxmore={t:pinn[t] for t in TIPOS}; maxmore['lightning']*=1+S['witch_passive_maximum_lightning_damage_+%_final']/100  # Pure Power: more daño MÁXIMO de rayo
    golpe={t:[final[t][i]*(1+inc[t]/100)*mr*efm[t]*(maxmore[t] if i==1 else pinn[t]) for i in (0,1)] for t in TIPOS}
    cb=ss['static'].get('crit_chance',0)/100
    if S['base_spell_critical_strike_chance_override_permyriad']: cb=S['base_spell_critical_strike_chance_override_permyriad']/100   # «Spells have a Base Critical Hit Chance of 15%» (Sunder the Flesh)
    if 'Fire' in tipos: cb+=S['fire_spell_additional_critical_strike_chance_permyriad']/100   # «+X% to Fire Spell Critical Hit Chance»
    crit=cb*(1+(S['critical_strike_chance_+%']+S['spell_critical_strike_chance_+%'])/100)
    crit+=DEBILIDAD_CRITICA(b)   # Critical Weakness: +1% de crítico total por stack, hasta 10 (keywords.json)
    media=None
    return dict(nivel=int(lv),base=base,final=final,inc=inc,more=more,efm=efm,golpe=golpe,pen=pen,crit=crit,mult_crit=1+(100+S['base_critical_strike_multiplier_+']+S['base_spell_critical_strike_multiplier_+']+(S['critical_strike_multiplier_+_vs_unique_enemies'] if cond.get('raro_unico',True) else 0))/100,cast=Sd.get('cast_time',1000)/1000,R=R)

import math,re as _re
TICK=0.033  # PoB redondea cooldown a ticks de servidor de 33 ms (observado en salida) [Sin confirmar en juego]
def soportes_hechizo(b,grupo,main,tipos,cond):
    g=b.gemas[grupo]; lv=0; more=1.0; cs_more=1.0; cd=None; usos=1; cascadas=0; gsup=collections.Counter(); sin_crit=False; cs_inc=0; tipo_more={t:1.0 for t in TIPOS}; max_more={t:1.0 for t in TIPOS}
    for x in g['gemas']:
        if not x['on'] or x is main: continue
        st,_=stats_gema(x['nombre'],x['nivel'],x['calidad'])
        if not st: continue
        for k,v in st.items():
            m=_re.match(r'supported_(\w+?)_skill_gem_level_\+$',k)
            if m and m.group(1).capitalize() in tipos or k=='supported_active_skill_gem_level_+': lv+=v
            if k.startswith('support') and k.endswith('damage_+%_final') and ('spell' in k or '_all_' in k or 'slow_cast' in k): more*=1+v/100
            if k.startswith('support') and k.endswith('_physical_damage_+%_final') and 'spell' not in k and 'maximum' not in k: tipo_more['physical']*=1+v/100
            if k.startswith('support') and k.endswith('maximum_physical_damage_+%_final'): max_more['physical']*=1+v/100
            if k=='support_steel_infusion_elemental_damage_+%_final':
                for t_ in ELEM: tipo_more[t_]*=1+v/100
            if k.startswith('support') and 'damage_+%_final_while_above_90%_maximum_mana' in k and cond.get('mana_alto',False): more*=1+v/100
            if k.startswith('support') and k.endswith('cast_speed_+%_final'): cs_more*=1+v/100
            if k=='support_executioner_damage_+%_final_while_on_low_life' and cond.get('vida_baja'): more*=1+v/100
            if k=='support_executioner_damage_vs_enemies_on_low_life_+%_final' and cond.get('enemigo_vida_baja'): more*=1+v/100
            if k=='support_spell_echo_number_of_echo_cascades': cascadas+=v
            if k=='support_area_concentrate_area_damage_+%_final' and 'Area' in tipos: more*=1+v/100   # Concentrated Area
            if k=='support_stronger_ignites_hit_damage_+%_final': more*=1+v/100   # Searing Flame: menos daño de golpe
            if k=='global_cannot_crit': sin_crit=True
            if k=='base_cast_speed_+%': cs_inc+=v
            m2=_re.match(r'non_skill_base_(\w+?)_damage_%_to_gain_as_(\w+)$',k)
            if m2: gsup[(m2.group(1),m2.group(2))]+=v
        sk=gemas.indice().get(x['nombre'],[None])[0]
        stc=datos.skills().get(sk,{}).get('static',{}) if sk else {}
        if stc.get('cooldown'): cd=stc['cooldown']/1000; usos=stc.get('stored_uses',1)
    return dict(lv=lv,more=more,cs_more=cs_more,cd=cd,usos=usos,cascadas=cascadas,gsup=gsup,sin_crit=sin_crit,cs_inc=cs_inc,tipo_more=tipo_more,max_more=max_more)

def dps_hechizo(b,grupo,cond=None):
    cond=dict(cond or {})
    g=b.gemas[grupo]; act=[x for x in g['gemas'] if x['on'] and not datos.skills().get(skill_de(x) or '',{}).get('is_support')]
    main=act[min(len(act),g.get('activa',1))-1]
    sk=skill_de(main); Sd=datos.skills()[sk]; tipos=Sd['active_skill']['types']
    S0=calcular(b)[1].st
    cond.setdefault('vida_baja',vida_reservada_pct(b,S0)>=65)  # Low Life = 35% o menos de vida (keywords/juego)
    sp=soportes_hechizo(b,grupo,main,tipos,cond)
    main2=dict(main); main2['nivel']+=sp['lv']
    g2=dict(g); g2['gemas']=[main2 if x is main else x for x in g['gemas']]
    b2=copy.copy(b); b2.gemas=list(b.gemas); b2.gemas[grupo]=g2
    cond['gain_sup']=sp['gsup']
    h=hechizo(b2,grupo,cond); S=h['R'].st
    # stats propios de la skill (incluida la calidad): more final condicional
    stp,_=stats_gema(main['nombre'],h['nivel'],main['calidad'])
    stp=stp or {}
    if stp.get('active_skill_damage_+%_final'): sp['more']*=1+stp['active_skill_damage_+%_final']/100
    if stp.get('active_skill_cast_speed_+%_final'): sp['cs_more']*=1+stp['active_skill_cast_speed_+%_final']/100   # calidad de Flameblast: more cast speed
    if stp.get('active_skill_damage_+%_final_vs_chilled_enemies') and (b.config.get('conditionEnemyChilled')=='true' or cond.get('enemigo_chill')):
        sp['more']*=1+stp['active_skill_damage_+%_final_vs_chilled_enemies']/100
    otras=[x for i,gg in enumerate(b.gemas) if i!=grupo and gg['on'] for x in gg['gemas'] if x['on']]
    inc_cs=S['base_cast_speed_+%']+S['cast_speed_+%']+sp['cs_inc']
    if b.config.get('conditionCritRecently')=='true' or cond.get('critico_reciente'): inc_cs+=S['cast_speed_+%_if_have_crit_recently']
    inc_cs+=S['cast_speed_+%_per_20_spirit']*int(calcular(b)[0]['Spirit']//20)
    if cond.get('vida_baja'): inc_cs+=S['cast_speed_+%_when_on_low_life']
    arcane=bool(S['gain_arcane_surge_on_crit_%_chance'] or S['base_should_have_arcane_surge_from_stat']) or cond.get('arcane_surge') or b.config.get('buffArcaneSurge')=='true'  # PoB lo da activo con fuentes «on crit» (observado)
    if arcane: inc_cs+=15*(1+S['arcane_surge_effect_on_self_+%']/100)  # keywords.json: Arcane Surge 15% increased Cast Speed
    for t in ELEM+('chaos','physical'):
        if t.capitalize() in tipos: inc_cs+=S['attack_and_cast_speed_+%%_with_%s_skills'%t]+S['cast_speed_for_%s_skills_+%%'%t]
    for x in otras:
        if x['nombre']=='Demon Form':
            sd,_=stats_gema('Demon Form',x['nivel'],x['calidad']); inc_cs+=sd.get('demon_form_grants_cast_speed_+%',0)
    vel=(1/h['cast'])*(1+inc_cs/100)*sp['cs_more']
    if sp['cd']:
        cdt=math.ceil(sp['cd']/TICK-1e-9)*TICK
        vel=min(vel,sp['usos']*(1+sp['cascadas'])/cdt)
    if b.config.get('_redondeo')=='pob': vel=round(vel,2)  # PoB muestra/usa la tasa redondeada a 2 decimales (observado)
    c=0 if sp['sin_crit'] else min(h['crit'],100)/100
    mc=h['mult_crit']
    fo=S['oracle_hits_eventually_crit_with_critical_strike_multiplier_+%_final_per_failed_roll']
    if fo and c>0:
        # Inevitable Critical Hits (keywords.json): se repite la tirada hasta criticar; cada repetición −50% de Critical Damage Bonus.
        # Esperanza exacta de 0.5^k con k geométrica: p / (1 − 0.5·(1−p)). PoB usa otro valor (−65% en Spark) [diferencia documentada]
        q=1+fo/100; e=c/(1-q*(1-c))
        if b.config.get('_inevitable')=='pob': e=0.35
        mc=1+(mc-1)*e; c=1.0
    golpe={t:[h['golpe'][t][0]*sp['more']*sp['tipo_more'][t],h['golpe'][t][1]*sp['more']*sp['tipo_more'][t]*sp['max_more'][t]] for t in TIPOS}
    def media_tipo(t,v):
        # «Lucky»: se tira dos veces y se queda el mayor; para un reparto uniforme la media es min+2/3·(max−min)
        p=min(1,(S['chance_for_extra_damage_roll_with_%s_damage_%%'%t])/100)
        return v[0]+(v[1]-v[0])*(0.5+p/6)
    fc=(1+c*(mc-1))
    # Armadura del enemigo contra golpes físicos (PoE2: DR = A / (A + 10·daño), fuentes: mobalytics/vulkk); se evalúa con el golpe físico medio
    A=max(0.0,float(b.config.get('enemyArmour',0) or 0)-RED_EN.get('armadura',0))
    dfis=media_tipo('physical',golpe['physical'])*fc
    if A>0 and dfis>0: golpe['physical']=[x*(1-A/(A+10*dfis)) for x in golpe['physical']]
    avg=sum(media_tipo(t,v) for t,v in golpe.items())*fc
    # Skills con etapas (Flameblast, datos del juego): cada etapa dura cast_time; al soltar hace +X% final por etapa.
    est=stp.get('flameblast_maximum_stages') or 0
    if est:
        per=stp.get('charged_blast_spell_damage_+%_final_per_stack',0)
        if b.config.get('_etapas')=='pob':
            avg*=1+per/100; vel=1000/stp.get('base_minimum_channel_time_ms',1000)   # PoB: suelta al tiempo mínimo de canalización (0.49 s) con 1 etapa (observado: HitSpeed 2.04, MORE 75)
        else:
            n=int(float(b.config.get('_etapas_n',est)))
            fin=stp.get('channel_skill_end_animation_duration_override_ms',0)/1000
            t_canal=n/vel+fin   # canalizar n etapas + animación final [Sin confirmar en juego]
            avg*=1+per*n/100; vel=1/t_canal
    ign=None
    try:
        pre={t:[h['golpe'][t][i]/h['efm'][t]*sp['more']*sp['tipo_more'][t]*(sp['max_more'][t] if i==1 else 1) if h['efm'][t] else 0 for i in (0,1)] for t in TIPOS}
        src=pre['fire'] if not S['keystone_fire_spells_become_chaos_spells'] else [pre['fire'][i]+pre['chaos'][i] for i in (0,1)]
        if PINNACLE[0]:   # Pinnacle of Power (texto del juego): «Buff causes all Elemental Damage to Contribute to Flammability and Ignite Magnitudes»
            src=[src[i]+pre['cold'][i]+pre['lightning'][i] for i in (0,1)]
        cond['_stp']=stp; cond['_sk']=sk
        if sp['cd']: cond['_vel_ailment']=min(vel,1/(math.ceil(sp['cd']/TICK-1e-9)*TICK))
        ign=ignite(b,S,[(src,min(h['crit'],100),mc)],vel,1.0,g,tipos,{t:(1-h['efm'][t])*100 for t in TIPOS},cond)
    except Exception as e: ign=None
    return dict(media=avg,vel=vel,dps=avg*vel,sp=sp,nivel=h['nivel'],inc_cs=inc_cs,ignite=ign)

def nivel_gema(S,x,tipos):
    lv=x['nivel']+S['all_skill_gem_level_+']
    if 'Spell' in tipos: lv+=S['spell_skill_gem_level_+']
    for t in ELEM+('chaos','physical'):
        if t.capitalize() in tipos: lv+=S['%s_spell_skill_gem_level_+'%t]*('Spell' in tipos)+S['%s_skill_gem_level_+'%t]
    if 'AppliesCurse' in tipos: lv+=S['curse_skill_gem_level_+']
    return int(lv)

def enemigo_elemental(b,grupo,S):
    """Reducción de resistencias elementales del enemigo por maldiciones y exposición de otras skills."""
    red={t:0.0 for t in TIPOS}; maldic=[]
    for i,g in enumerate(b.gemas):
        if not g['on']: continue
        act=[x for x in g['gemas'] if x['on']]
        tip=[(x,stats_gema(x['nombre'],1)[1]) for x in act]
        padre_meta=any(('Meta' in t) or x['nombre']=='Blasphemy' for x,t in tip)
        expo_inc=sum((stats_gema(x['nombre'],x['nivel'],x['calidad'])[0] or {}).get('exposure_effect_+%',0) for x,t in tip)+S['exposure_effect_+%']
        for x,t in tip:
            if not t: continue
            st,_=stats_gema(x['nombre'],nivel_gema(S,x,t),x['calidad'])
            st=st or {}
            if 'AppliesCurse' in t:  # lanzada a mano, por Blasphemy o por una gema Meta (Demon Magus)
                sup_ce=sum((stats_gema(y['nombre'],y['nivel'],y['calidad'])[0] or {}).get('curse_effect_+%',0) for y,ty in tip if not ty)
                ef=(1+(st.get('curse_effect_+%',0)+S['curse_effect_+%']+sup_ce)/100)*(1-menos_rareza(b,'curse')/100)
                bl=[y for y,ty in tip if y['nombre']=='Blasphemy']
                if bl:
                    stb,_=stats_gema('Blasphemy',nivel_gema(S,bl[0],stats_gema('Blasphemy',1)[1]),bl[0]['calidad'])
                    ef*=1+(stb or {}).get('support_blasphemy_curse_effect_+%_final',0)/100
                rc={tt:-st.get('base_skill_buff_all_elements_resistance_%_to_apply',0)*ef-st.get('base_skill_buff_%s_damage_resistance_%%_to_apply'%tt,0)*ef for tt in ELEM}
                rc['chaos']=-st.get('base_skill_buff_chaos_damage_resistance_%_to_apply',0)*ef
                rc['armadura']=st.get('base_skill_buff_total_armour_-_to_grant',0)*ef
                maldic.append((x['nombre'],rc))
            if st.get('active_skill_all_elemental_exposure_magnitude'):
                v=math.floor((st['active_skill_all_elemental_exposure_magnitude']+S['exposure_you_inflict_lowers_affected_resistance_by_extra_%'])*(1+expo_inc/100)*(1-menos_rareza(b,'expo')/100))
                for tt in ELEM: red[tt]=red[tt]+v
    if S['enemies_in_presence_have_exposure'] and not any(red[tt] for tt in ELEM):
        # «Enemies in your Presence have Exposure»: Exposure por defecto −30 (keywords.json), con reducción por rareza
        v=math.floor((30+S['exposure_you_inflict_lowers_affected_resistance_by_extra_%'])*(1+S['exposure_effect_+%']/100)*(1-menos_rareza(b,'expo')/100))
        for tt in ELEM: red[tt]+=v
    # Límite de maldiciones por enemigo: 1 (keywords.json) + Whispers of Doom (keystone_hex_master) + adicionales.
    # Elección: la lista de config '_maldiciones' o, si no hay, las que más bajan resistencias (como elegiría el jugador).
    # PoB elige por su propia prioridad interna (p. ej. en Lippe pone Temporal Chains y deja fuera Elemental Weakness).
    lim=1+S['keystone_hex_master']+S['number_of_additional_curses_allowed']
    pref=b.config.get('_maldiciones')
    if pref: maldic=[m for m in maldic if m[0] in pref]
    maldic.sort(key=lambda m:-sum(m[1].values()))
    vistos=set()
    for nm,rc in maldic:
        if nm in vistos or len(vistos)>=lim: continue
        vistos.add(nm)
        for tt in ELEM+('chaos',): red[tt]+=math.floor(rc.get(tt,0)+0.5)  # PoB redondea la maldición (observado: 28.5→29, 55.65→56)
    if vistos: red['chaos']+=-S['enemies_chaos_resistance_%_while_cursed']
    red['armadura']=sum(rc.get('armadura',0) for nm,rc in maldic if nm in vistos)
    MALDICIONES_USADAS[:]=sorted(vistos)
    return {t:v for t,v in red.items()}

def coste_skill(b,grupo,S,sk,lv):
    """Coste de vida y maná de la skill (datos del juego): base por nivel × multiplicadores de supports / eficiencia.
    Sanguimancy: coste base de vida = coste base de maná; Blood Magic: el coste de maná pasa a vida (PoB lo muestra como ×2 con Sanguimancy)."""
    Sd=datos.skills().get(sk,{})
    pl=Sd.get('per_level',{}).get(str(lv)) or Sd.get('per_level',{}).get(max(Sd.get('per_level',{'1':{}}),key=int),{})
    c=dict((Sd.get('static') or {}).get('costs') or {}); c.update(pl.get('costs') or {})
    mana=c.get('Mana',0); vida=c.get('Life',0)
    if S['skill_cost_base_life_equal_to_base_mana']: vida+=mana
    if S['keystone_blood_magic']: vida+=mana; mana=0
    cvm=sum((stats_gema(x['nombre'],x['nivel'],x['calidad'])[0] or {}).get('base_skill_cost_life_instead_of_mana_%',0) for x in [x for x in b.gemas[grupo]['gemas'] if x['on']][1:])
    if cvm and mana: vida+=mana*min(100,cvm)/100; mana*=1-min(100,cvm)/100   # supports «cuesta vida en vez de maná» (Atalui's Bloodletting)
    mult=1.0
    for x in [x for x in b.gemas[grupo]['gemas'] if x['on']][1:]:
        skx=gemas.indice().get(x['nombre'],[None])[0]
        if not skx: continue
        Dx=datos.skills().get(skx,{})
        cm=(Dx.get('per_level',{}).get(str(x['nivel'])) or {}).get('cost_multiplier') or (Dx.get('static') or {}).get('cost_multiplier') or 100
        mult*=cm/100
    ef=1+S['base_skill_cost_efficiency_+%']/100
    return dict(vida=vida*mult/ef,mana=mana*mult/ef,mult=mult)

def dps_dot(b,grupo,cond=None):
    """Daño en el tiempo propio de la skill (stat set con base_X_damage_to_deal_per_minute, datos del juego).
    Usa los increased y more del hechizo (spell_damage_modifiers_apply_to_skill_dot), la resistencia efectiva sin penetración
    y el daño en el tiempo recibido (Withered: 5% por stack, keywords.json). El crítico no afecta al DoT."""
    cond=dict(cond or {})
    g=b.gemas[grupo]; act=[x for x in g['gemas'] if x['on'] and not datos.skills().get(skill_de(x) or '',{}).get('is_support')]
    if not act: return None
    main=act[min(len(act),g.get('activa',1))-1]; sk=skill_de(main); Sd=datos.skills().get(sk,{})
    sets=Sd.get('stat_sets') or []
    cap={}
    orig=hechizo
    def spy(*a,**k):
        h=orig(*a,**k); cap['h']=h; return h
    globals()['hechizo']=spy
    try: r=dps_hechizo(b,grupo,cond)
    finally: globals()['hechizo']=orig
    h=cap.get('h')
    if not h: return None
    lv=str(h['nivel']); S=h['R'].st
    base={}
    for ss in sets:
        ids=[d['id'] for d in ss['static'].get('stats',[])]
        pl=ss['per_level'].get(lv) or ss['per_level'].get(max(ss['per_level'],key=int)) or {}
        vals=pl.get('stats') or []
        for i,d in enumerate(ss['static'].get('stats',[])):
            m=re.match(r'base_(\w+?)_damage_to_deal_per_minute$',d['id'])
            if m and m.group(1) in TIPOS:
                v=(vals[i] or {}).get('value') if i<len(vals) and vals[i] else d.get('value')
                if v: base[m.group(1)]=base.get(m.group(1),0)+v/60
    if not base: return None
    wst=float(b.config.get('multiplierWitheredStackCount',0) or 0)
    wither=any(x['on'] and x['nombre']=='Withering Presence' for g_ in b.gemas if g_['on'] for x in g_['gemas'])
    taken=5*min(10,wst)*(1+S['withered_magnitude_+%']/100) if (wither or S['keystone_withering_disintegration']) else 0
    tot=0; det={}
    for t,v in base.items():
        inc=h['inc'][t]+S['damage_over_time_+%']+S['%s_damage_over_time_+%%'%t]
        res=h['efm'][t]+ (h['pen'][t]/100 if t in h['pen'] else 0)   # la penetración no aplica al DoT
        d=v*(1+inc/100)*h['more']*r['sp']['more']*r['sp']['tipo_more'][t]*res*(1+taken/100)
        det[t]=d; tot+=d
    return dict(dot=tot,det=det,base=base)

def ignite(b,S,fuentes,vel,hit,grupo_g,tipos,resef,cond=None):
    """Ignite (keywords.json del juego): 20% del daño de fuego del golpe (final, antes de la mitigación) por segundo; dura 5 s.
    Solo cuenta el Ignite más fuerte (PoB y juego: un Ignite activo por defecto). Modelo de «el más fuerte de los recientes»:
    P = golpes durante la duración / máx. stacks; tirada media = (P − (N−1)/2)/(P+1); parte de Ignites de crítico = 1 − (1−c)^P.
    Magnitud = (1 + increased Ignite/Ailment Magnitude) × finales de supports; ritmo = 1 + faster burn; mitigación sin penetración."""
    cond=cond or {}
    if not fuentes or not any(f[0][1] for f in fuentes): return None
    sup=[x for x in grupo_g['gemas'] if x['on']][1:]
    mag=1+(S['base_ignite_effect_+%']+S['ignite_effect_+%']+S['ailment_effect_+%']+S['damaging_ailment_effect_+%'])/100
    for x in sup:
        st_=stats_gema(x['nombre'],x['nivel'],x['calidad'])[0] or {}
        for k_,v_ in st_.items():
            if k_.startswith('support') and k_.endswith('ignite_effect_+%_final'): mag*=1+v_/100   # Searing Flame, Scouring Flame
    # magnitud propia de la skill (p. ej. Living Bomb +30% final); Explosive Spear la tiene solo para su golpe «falso» de Ignite (PoB no la aplica)
    sk_i=cond.get('_sk') or ''
    ids_i={d_['id'] for ss_ in (datos.skills().get(sk_i,{}).get('stat_sets') or []) for d_ in ss_['static'].get('stats',[])}
    if 'display_fake_attack_hit_ignite' not in ids_i:
        mag*=1+(cond.get('_stp') or {}).get('active_skill_ignite_effect_+%_final',0)/100
    rapido=1+(S['faster_burn_%']+S['damaging_ailments_deal_damage_+%_faster'])/100
    dur=5*(1+(S['ignite_duration_+%']+S['damaging_ailment_duration_+%']+S['ignite_shock_chill_duration_+%'])/100)/rapido
    # Temporal Chains en el enemigo: sus debuffs pasan más despacio (solo alarga la duración, no cambia el DPS)
    if any(x['on'] and x['nombre']=='Temporal Chains' for g_ in b.gemas if g_['on'] for x in g_['gemas']):
        tc=(stats_gema('Temporal Chains',20,0)[0] or {}).get('base_temporal_chains_other_buff_time_passed_+%_to_apply',0)*(1+CURSE_INC.get('v',0)/100)*(1-menos_rareza(b,'curse')/100)
        dur/=max(0.1,1+math.floor(tc)/100) if tc>0 else 1+math.ceil(tc)/100
    N=1+S['number_of_additional_ignites_allowed']
    # Probabilidad de Ignite (keywords.json / poe2wiki): cada golpe de fuego deja Flammability = 1% por cada 5% del umbral de ailments
    # del enemigo hecho como fuego (× increased Flammability Magnitude); las instancias duran 8 s y se suman hasta 100%.
    # Umbral del enemigo: config '_umbral_ailments' o 71303 (nivel 82, observado en PoB; fuente de juego pendiente).
    T=float(b.config.get('_umbral_ailments',71303))
    mult_h=cond.get('_golpes_por_uso',1.0)
    dmedio=sum(((mn+mx)/2)*(1+min(c,100)/100*(mc-1)) for (mn,mx),c,mc in fuentes)/len(fuentes)
    p_golpe=dmedio/T*20*(1+(S['ignite_chance_+%']+S['chance_to_inflict_ailments_+%'])/100)/100
    vel_f=vel if b.config.get('_flam_vel')=='pob' else cond.get('_vel_ailment',vel)   # PoB acumula Flammability al ritmo de lanzamiento aunque haya cooldown (observado)
    vel=cond.get('_vel_ailment',vel)
    prob=1.0 if S['always_ignite'] else min(1.0,p_golpe*8*vel_f*hit*mult_h)
    P=max(1e-9,hit*prob*dur*vel*mult_h/N)
    # con P < 1 no se solapan: tirada media 50%, parte de crítico = c y solo hay Ignite una fracción P del tiempo
    roll=(P-(N-1)/2)/(P+1) if P>=1 else 0.5
    uptime=1.0 if P>=1 else P
    cg=S['critical_hit_damaging_ailment_effect_+%']
    if b.config.get('_ailment_crit_global')=='pob': mag+=cg/100; cg=0   # PoB lo suma a todos los Ignites (observado); el juego: solo los de crítico
    tot=0
    for (mn,mx),c,mc in fuentes:
        nc=mn+(mx-mn)*roll; cr=nc*mc*(1+cg/mag/100)   # «Damaging Ailments from Critical Hits have X% increased Magnitude»
        w=1-(1-min(c,100)/100)**P if P>=1 else min(c,100)/100
        tot+=(nc*(1-w)+cr*w)/len(fuentes)
    tot*=uptime
    tipo='chaos' if S['base_ignite_deals_chaos_instead'] else 'fire'
    # mitigación del DoT: resistencia base − maldiciones/exposición; sin penetración ni «treat as negated/inverted» (keywords.json: lo que aplica solo a golpes no cuenta)
    red_=enemigo_elemental(b,b.grupo_principal,S) if cond.get('buffs',True) else {}
    r=res_enemigo(b,tipo)-red_.get(tipo,0)
    if tipo!='chaos' and S['enemies_in_presence_elemental_damage_resisted_by_lowest_elemental_resistance']:
        r=min(res_enemigo(b,t_)-red_.get(t_,0) for t_ in ELEM)   # Sacred Flame: resisten con su resistencia elemental más baja
    wst=float(b.config.get('multiplierWitheredStackCount',0) or 0)
    wither=any(x['on'] and x['nombre']=='Withering Presence' for g_ in b.gemas if g_['on'] for x in g_['gemas'])
    taken=5*min(10,wst)*(1+S['withered_magnitude_+%']/100) if wither else 0
    td=(cond.get('_taken_dot') or {}).get(tipo,0)
    if b.config.get('_wither_golpes')=='pob' and wither and tipo!='physical': td-=5*min(10,wst)*(1+S['withered_magnitude_+%']/100)   # ya contado arriba
    taken+=td   # «Enemies take increased Damage» (Yoke of Suffering, Asphyxia…) también afecta al Ignite
    dps=tot*0.2*mag*rapido*(1-r/100)*(1+taken/100)
    return dict(dps=dps,mag=mag,rapido=rapido,dur=dur,P=P,roll=roll,res=r,prob=prob)

def spirit_reservado(b,S):
    """Spirit reservado por grupos activos (gemas con reserva de Spirit + supports que la suman), con eficiencia de reserva.
    Los grupos con Atziri's Communion reservan vida, no Spirit."""
    tot=0
    ef_=S['reservation_efficiency_+%_of_non_minion_skills']+S['base_reservation_efficiency_+%']
    for g in b.gemas:
        if not g['on']: continue
        act=[x for x in g['gemas'] if x['on']]
        if not act or any(x['nombre']=="Atziri's Communion" for x in act): continue
        sk=gemas.indice().get(act[0]['nombre'],[None])[0]
        Sd=datos.skills().get(sk,{}) if sk else {}
        pl=Sd.get('per_level',{}).get(str(act[0]['nivel']),{})
        sp=(pl.get('reservations') or Sd.get('static',{}).get('reservations') or {}).get('spirit',0)
        if act[0]['nombre']=='Blasphemy':
            stb,_=stats_gema('Blasphemy',act[0]['nivel'])
            sp=stb.get('blasphemy_base_spirit_reservation_per_socketed_curse',0)*sum(1 for x in act if 'AppliesCurse' in stats_gema(x['nombre'],1)[1])
        if not sp: continue
        for x in act[1:]:
            skx=gemas.indice().get(x['nombre'],[None])[0]
            sp+=(datos.skills().get(skx,{}).get('static',{}).get('reservations') or {}).get('spirit',0) if skx else 0
        tot+=math.ceil(sp/(1+ef_/100))
    return tot
