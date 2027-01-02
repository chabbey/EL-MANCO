"""Evaluador del motor propio para el optimizador de piezas.
evaluar(xml, reemplazos) → stats de salida (DPS de la skill principal, Ignite, Life, ES, resistencias, Spirit, atributos…).
reemplazos = {ranura: texto del objeto tal como lo exporta el juego/PoB} (p. ej. {'Amulet': 'Rarity: RARE\\n...'}).
No usa PoB: todo sale de mp.calc / mp.dano."""
import copy,re
from .build import from_pob_xml,parse_item
from .calc import calcular
from . import dano,datos

def _dps(b):
    g=b.grupo_principal
    act=[x for x in b.gemas[g]['gemas'] if x['on'] and not datos.skills().get(dano.skill_de(x) or '',{}).get('is_support')]
    if not act: return {}
    main=act[min(len(act),b.gemas[g].get('activa',1))-1]
    tipos=datos.skills()[dano.skill_de(main)]['active_skill']['types']
    if 'Spell' in tipos and 'Attack' not in tipos:
        r=dano.dps_hechizo(b,g); r['velocidad']=r['vel']
    elif main['nombre']=='Eviscerate': r=dano.dps_eviscerate(b,g)
    else: r=dano.dps(b,g)
    return r

_BASE={}
def evaluar(xml,reemplazos=None,config=None):
    if xml not in _BASE: _BASE[xml]=from_pob_xml(open(xml,encoding='utf-8',errors='ignore').read())
    b=copy.deepcopy(_BASE[xml])
    for slot,txt in (reemplazos or {}).items():
        if txt is None: b.items.pop(slot,None)
        else: b.items[slot]=parse_item(slot,txt)
    b.config.update(config or {})
    O,R=calcular(b)
    r=_dps(b)
    ign=(r.get('ignite') or {}).get('dps',0) if r else 0
    out=dict(DPS=r.get('dps',0) if r else 0,Ignite=ign,DPS_total=(r.get('dps',0) if r else 0)+ign,Velocidad=r.get('velocidad',0) if r else 0)
    for k in ('Life','Mana','EnergyShield','Spirit','Str','Dex','Int','Armour','Evasion','FireResistTotal','ColdResistTotal','LightningResistTotal','ChaosResistTotal'):
        if k in O: out[k]=O[k]
    out['Rarity']=R.st['base_item_found_rarity_+%']+R.st['item_found_rarity_+%']
    return out
