# Contexto del optimizador con el MOTOR PROPIO (sin PoB): mismas funciones que ctx.py (item, BARE, ev)
import sys,json,copy
sys.path.insert(0,'/home/claude/mp')
from mp.build import from_pob_xml,parse_item
from mp.calc import calcular
from mp import ehp as _ehp
from mp.evaluar import _dps
BASE_XML='/home/claude/mp/datos/base_X.xml'
FIJAS=json.load(open('/home/claude/mp/datos/fijas_pablo.json'))   # Doom Carapace, Embroidered Boots, Bloodstone (sin anoint)
PAD_BODY=FIJAS['Body Armour'].rstrip('\n')+'\n+100 to all Attributes\n+100% to all Elemental Resistances\n'
import os,pickle
if os.environ.get('MP_BASE')=='viejo':
    _B0=from_pob_xml(open(BASE_XML,encoding='utf-8').read())
    for s,t in FIJAS.items(): _B0.items[s]=parse_item(s,t)
else:   # equipo real de Pablo (02-01-2027 18:11): Bramble Hunger + Benevolence, Doom, Embroidered, Bloodstone; resto vacío
    _B0=pickle.load(open('/home/claude/mp/datos/build_pablo_actual.pkl','rb'))
    _B0.items['Amulet']=parse_item('Amulet',FIJAS['Amulet'].replace('Catalyst: Reaver\nCatalystQuality: 20\n',''))
def item(base,impl,lines,ilvl=82,q=None,rarity='RARE'):
    s="Rarity: %s\nMotor\n%s\nItem Level: %d\n"%(rarity,base,ilvl)
    if q: s+="Quality: %d\n"%q
    s+="Implicits: %d\n"%len(impl)+''.join(l+'\n' for l in impl+lines)
    return s
BARE={'Ring 1':item('Iron Ring',[],[]),'Ring 2':item('Iron Ring',[],[]),'Helmet':item('Ancestral Tiara',[],[],q=20),'Gloves':item('Vaal Wraps',[],[],q=20),'Belt':item('Heavy Belt',[],[]),'Amulet':item('Jade Amulet',[],[])}
# Requisitos de atributos y Spirit reservado de ESTA build: medidos una vez en PoB (oráculo) sobre la misma base.
# El motor propio aún no calcula requisitos de gemas ni la reserva de Spirit de PoE2 (pendiente). [observado PoB: Req 147/147/157, reservado 210]
REQ={'ReqStr':147.0,'ReqDex':147.0,'ReqInt':157.0}; SPIRIT_RES=210
def ev(items,pad=False):
    b=copy.deepcopy(_B0)
    if pad: b.items['Body Armour']=parse_item('Body Armour',PAD_BODY)
    for s,t in items.items(): b.items[s]=parse_item(s,t)
    O,R=calcular(b); r=_dps(b) or {}
    ign=(r.get('ignite') or {}).get('dps',0)
    e=_ehp.total(b,O,R)
    o={k:O.get(k,0) for k in ('FireResistTotal','ColdResistTotal','LightningResistTotal','ChaosResistTotal','Str','Dex','Int','Life','EnergyShield','Evasion','Spirit')}
    o.update(REQ); o['SpiritUnreserved']=O.get('Spirit',0)-SPIRIT_RES
    o.update(DPS=r.get('dps',0)+ign,TotalEHP=e['TotalEHP'],Rarity=R.st['base_item_found_rarity_+%']+R.st['item_found_rarity_+%'])
    return o
