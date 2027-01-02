"""Gemas: nombre -> skill -> stats por nivel (datos del juego). v0: buffs persistentes que afectan a defensas/res."""
import functools,collections
from . import datos
_IDX=None
def indice():
    global _IDX
    if _IDX is None:
        G=datos.gemas(); idx={}
        for k,v in G.items():
            n=(v.get('base_item') or {}).get('display_name')
            if n and v.get('grants_skills'): idx[n]=v['grants_skills']
        _IDX=idx
    return _IDX
def alias(nombre,skill_id):
    """Nombre de gema que no está en los datos (renombrada) → su skill id, si la skill existe."""
    if nombre and skill_id and nombre not in indice() and skill_id in datos.skills(): indice()[nombre]=[skill_id]
def skill_stats(skill_id,nivel,calidad=0):
    S=datos.skills().get(skill_id)
    if not S: return None
    out=collections.Counter(); tipos=S.get('active_skill',{}).get('types',[])
    for ss in S.get('stat_sets',[]):
        st=ss['static'].get('stats',[]); pl=ss['per_level'].get(str(nivel)) or ss['per_level'].get(str(max(int(x) for x in ss['per_level'])))
        for i,d in enumerate(st):
            v=d.get('value')
            pls=(pl or {}).get('stats') or []
            if i<len(pls) and pls[i] is not None: v=pls[i].get('value',v)
            if v is not None: out[d['id']]+=v
        for q in ss['static'].get('quality_stats',[]):
            for k,per in q['stats'].items(): out[k]+=per*calidad/1000
        break   # primer stat set = efecto principal
    return out,tipos
# traducción de stats de buff de skill a stats del personaje (v0, ampliable)
BUFF={
 'base_skill_buff_lightning_damage_resistance_%_to_apply':'base_lightning_damage_resistance_%',
 'base_skill_buff_fire_damage_resistance_%_to_apply':'base_fire_damage_resistance_%',
 'base_skill_buff_cold_damage_resistance_%_to_apply':'base_cold_damage_resistance_%',
 'charge_mastery_armour_evasion_energy_shield_+%_final_with_endurance_charges':'_defensas_more_%',
}
def buffs(b,R):
    idx=indice()
    for g in b.gemas:
        if not g['on']: continue
        act=[x for x in g['gemas'] if x['on']]
        if not act: continue
        main=act[0]
        sk=idx.get(main['nombre'])
        if not sk: R.no.append(('gema_desconocida',main['nombre'],'')); continue
        r=skill_stats(sk[0],main['nivel'],main['calidad'])
        if not r: continue
        st,tipos=r
        if 'Persistent' not in tipos and 'Aura' not in tipos: continue
        for k,v in st.items():
            if k in BUFF: R.add({BUFF[k]:v},'gema %s'%main['nombre'])
