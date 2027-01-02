# carga motor + piezas fijas de Pablo (Doom, Embroidered, amuleto) y define runner
import sys; sys.path.insert(0,'/home/claude/study/motor')
exec(open("/home/claude/study/dedalo_evis/estado.py").read().split("\nY=put(")[0])
from common import *
AMU=BL15b.replace('CatalystQuality: 40','CatalystQuality: 20').replace('{enchant}Allocates The Frenzied Bear\n','').replace('Implicits: 2','Implicits: 1')
FIX=put(put(put(X,'Body Armour',DOOM),'Boots',EMB),'Amulet',AMU)
PAD_BODY=DOOM.rstrip('\n')+'\n+100 to all Attributes\n+100% to all Elemental Resistances\n'
eng.rt.execute(r'''function z_all() local o=build.calcsTab.mainOutput local k={'FireResistTotal','ColdResistTotal','LightningResistTotal','ChaosResistTotal','Str','Dex','Int','ReqStr','ReqDex','ReqInt','SpiritUnreserved','TotalEHP','Life','EnergyShield','Evasion'} local t={} for _,n in ipairs(k) do t[#t+1]=n..'='..tostring(o[n]) end return table.concat(t,' ') end''')
def allout():
    return {k:float(v) if v not in('nil',) else 0 for k,v in re.findall(r'(\w+)=(\S+)',G.z_all())}
def item(base,impl,lines,ilvl=82,q=None,rarity='RARE'):
    s="Rarity: %s\nMotor\n%s\nItem Level: %d\n"%(rarity,base,ilvl)
    if q: s+="Quality: %d\n"%q
    s+="Implicits: %d\n"%len(impl)+''.join(l+'\n' for l in impl+lines)
    return s
BARE={'Ring 1':item('Iron Ring',[],[]),'Ring 2':item('Iron Ring',[],[]),'Helmet':item('Ancestral Tiara',[],[],q=20),'Gloves':item('Vaal Wraps',[],[],q=20),'Belt':item('Heavy Belt',[],[]),'Amulet':item('Jade Amulet',[],[])}
def build(items,pad=False):
    x=FIX
    if pad: x=put(x,'Body Armour',PAD_BODY)
    for s,t in items.items(): x=put(x,s,t)
    return x
def ev(items,pad=False):
    d=runx(build(items,pad)); o=allout(); o['DPS']=d['dc']; return o
