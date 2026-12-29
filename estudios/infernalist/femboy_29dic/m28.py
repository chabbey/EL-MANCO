import os,json,sys,re
os.environ.setdefault('MINOS_ENGINE','/home/claude/skilltest/engine/v0.28.0p')
sys.path.insert(0,'/home/claude/study/val'); from fit import *
exec(open('/home/claude/study/pob2712/swap.py').read().split('S=Sess()')[0].split('from sess import')[0]) if False else None
eng.rt.execute(r'''
local dkjson=require "dkjson"
function m_all() for _,g in ipairs(build.skillsTab.socketGroupList) do g.includeInFullDPS=true end; build.buildFlag=true; runCallback("OnFrame")
 local o=build.calcsTab.mainOutput local dc=0 for _,x in ipairs(o.SkillDPS or {}) do if x.name=='Dark Consequences' and x.dps>dc then dc=x.dps end end
 local K={'Life','LifeUnreserved','EnergyShield','Mana','ManaUnreserved','Spirit','SpiritUnreserved','Str','Dex','Int','ReqStr','ReqDex','ReqInt','FireResist','ColdResist','LightningResist','ChaosResist','TotalEHP','LootRarity','EffectiveMovementSpeedMod','ManaRegenRecovery','EnergyShieldRecharge','EffectiveLootRarityMod'}
 local r={dc=dc} for _,k in ipairs(K) do r[k]=o[k] end
 local w={} for _,g in ipairs(build.skillsTab.socketGroupList) do if g.enabled~=false then for _,gm in ipairs(g.gemList) do if gm.enabled~=false and gm.gemData and gm.gemData.grantedEffect and not gm.gemData.grantedEffect.support then table.insert(w,gm.nameSpec) end end end end
 r.skills=w
 return dkjson.encode(r) end''')
def M(x):
    G.f_load(x,False); return json.loads(G.m_all())
def line(lab,a,b=None):
    b=b or a
    print('R|%-46s DC %6.2fM (%+6.1f%%) EHP %6d (%+6d) vida %d ES %d maná %d spirit libre %s res %s/%s/%s/%s Str %s/%s Dex %s/%s Int %s/%s IIR %s'%(lab,a['dc']/1e6,(a['dc']/b['dc']-1)*100,a['TotalEHP'],a['TotalEHP']-b['TotalEHP'],a['Life'],a['EnergyShield'],a['Mana'],a.get('SpiritUnreserved'),a['FireResist'],a['ColdResist'],a['LightningResist'],a['ChaosResist'],a['Str'],a['ReqStr'],a['Dex'],a['ReqDex'],a['Int'],a['ReqInt'],round(((a.get('EffectiveLootRarityMod') or 1)-1)*100)),flush=True)
def items(x): return dict(re.findall(r'<Item id="(\d+)"[^>]*>(.*?)</Item>',x,re.S))
def slotmap(x):
    aid=re.search(r'activeItemSet="(\d+)"',x).group(1); act=re.search(r'<ItemSet id="%s"[^>]*>(.*?)</ItemSet>'%aid,x,re.S).group(1)
    return {s:i for i,s in re.findall(r'<Slot itemId="(\d+)"[^>]*name="([^"]+)"',act)}
def itemtext(x,slot): return items(x)[slotmap(x)[slot]]
def put(x,slot,text):
    """sustituye el texto del objeto que ocupa el slot"""
    iid=slotmap(x)[slot]
    return re.sub(r'(<Item id="%s"[^>]*>)(.*?)(</Item>)'%iid, lambda m: m.group(1)+'\n'+text.strip()+'\n'+m.group(3), x, count=1, flags=re.S)
def jewel_by_name(x,name):
    for i,t in items(x).items():
        if name in t: return i,t
def put_jewel(x,name_target,text):
    i,_=jewel_by_name(x,name_target)
    return re.sub(r'(<Item id="%s"[^>]*>)(.*?)(</Item>)'%i, lambda m: m.group(1)+'\n'+text.strip()+'\n'+m.group(3), x, count=1, flags=re.S)
F=open('/home/claude/study/fem/fem.xml').read(); P=open('/home/claude/study/pob2712/p2912b.xml').read()
