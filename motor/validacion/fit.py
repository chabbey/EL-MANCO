import json,sys,re,time
sys.path.insert(0,'/home/claude/study/plus25')
from lib import *   # eng
from cmp import dec
eng.rt.execute(r'''
local dkjson=require "dkjson"
local function refresh() build.buildFlag=true; runCallback("OnFrame") end
function f_load(x, forceFixed)
  if GlobalCache and GlobalCache.cachedData then wipeGlobalCache() end
  loadBuildFromXML(x,"f"); __poe2_force_load_tree(build)
  build.configTab:BuildModList(); refresh(); return "ok" end
function f_set(k,v) if v=="__nil" then build.configTab.input[k]=nil else build.configTab.input[k]=v end end
function f_get(k) return tostring(build.configTab.input[k]) end
function f_afin(text) local cs=build.configTab.configSets[build.configTab.activeConfigSetId]
  cs.customModsList={} if text~="" then table.insert(cs.customModsList,{title="Afinidad",enabled=true,text=text}) end end
function f_out() build.configTab:BuildModList(); refresh(); local o=build.calcsTab.mainOutput
 local K={'Life','EnergyShield','Mana','Spirit','Str','Dex','Int','FireResist','ColdResist','LightningResist','ChaosResist','FireResistTotal','ColdResistTotal','LightningResistTotal','ChaosResistTotal','FireResistOverCap','ColdResistOverCap','LightningResistOverCap','ChaosResistOverCap','Armour','Evasion','EffectiveMovementSpeedMod','LootRarity'}
 local r={} for _,k in ipairs(K) do r[k]=o[k] end return dkjson.encode(r) end''')
G=eng.rt.globals()
CHOICE={
 'questAct 3Venom CryptsVenom Draught':['25% increased Mana Regeneration Rate'],
 'questAct 4Eye of HinekoraTribal Medicine':['30% increased Global Armour, Evasion and Energy Shield','+15% of Armour also applies to Elemental Damage\n\tGain Deflection Rating equal to 12% of Evasion Rating\n\t12% faster start of Energy Shield Recharge'],
 "questAct 4Halls Of The DeadTawhoa's Test":['+5 to Dexterity','+5% to Lightning Resistance'],
 "questAct 4Halls Of The DeadTasalio's Test":['+5 to Intelligence','+5% to Cold Resistance'],
 "questAct 4Halls Of The DeadNgamahu's Test":['+5 to Strength','+5% to Fire Resistance'],
 'questInterlude 2QimahSeven Pillars':['+5% to all Elemental Resistances','3% increased Movement Speed','15% increased Global Armour, Evasion and Energy Shield','12% increased Cooldown Recovery Rate','+5 to all Attributes'],
}
FIXED=['questAct 1ClearfellBeira','questAct 1FreythornKing In The Mists','questAct 1Ogham ManorCandlemass','questAct 2Spires of DesharSisters of Garukhan Shrine','questAct 3Azak BogIgnagduk',"questAct 3Jiquani's MachinariumBlackjaw",'questAct 4Eye of HinekoraSilent Hall','questInterlude 2Khari CrossingMolten Shrine','questInterlude 3Kriar VillageLythara']
def tgt(d):
    t={'Life':d['life'],'EnergyShield':d['energyShield'],'Mana':d['mana'],'Spirit':d['spirit'],'Str':d['strength'],'Dex':d['dexterity'],'Int':d['intelligence'],
       'Armour':d['armour'],'Evasion':d['evasionRating']}
    for e,n in [('Fire','fire'),('Cold','cold'),('Lightning','lightning'),('Chaos','chaos')]:
        t[e+'Resist']=d[n+'Resistance']; t[e+'Over']=d[n+'Resistance']+d.get(n+'ResistanceOverCap',0)
    return t
def got(o):
    r={k:o.get(k) or 0 for k in ['Life','EnergyShield','Mana','Spirit','Str','Dex','Int','Armour','Evasion','FireResist','ColdResist','LightningResist','ChaosResist']}
    for e in ['Fire','Cold','Lightning','Chaos']: r[e+'Over']=(o.get(e+'Resist') or 0)+(o.get(e+'ResistOverCap') or 0)
    return r
def err(t,g):
    s=0
    for k,v in t.items():
        a=g.get(k,0)
        if 'Resist' in k or 'Over' in k or k in('Str','Dex','Int'): s+=abs(v-a)
        else: s+=abs(v-a)/max(abs(v),20)*100
    return s
def ev(): return got(json.loads(G.f_out()))
def diffs(t,g): return {k:(t[k],round(g[k])) for k in t if abs(t[k]-g[k])>max(1,0.01*abs(t[k]))}
if __name__=='__main__':
    import afinidades
    D=json.load(open('/home/claude/study/val/data.json')); out=[]
    mode=sys.argv[1]  # 'base' or 'fit'
    for c in D:
        x=dec(c['pob']); G.f_load(x,False)
        pre={k:G.f_get(k) for k in FIXED+list(CHOICE)}
        for k in FIXED:
            if pre[k]=='nil': G.f_set(k,True)   # export silent -> done (PoB default)
        l,rep=afinidades.lineas(x,{k.lower():v for k,v in (c.get('a') or {}).items()}); G.f_afin('\n'.join(l))
        t=tgt(c['d']); g=ev(); e0=err(t,g); chosen={}
        if mode=='fit':
            for p in range(2):
                for k in FIXED:
                    best=(err(t,ev()),G.f_get(k))
                    for o in (True,False):
                        G.f_set(k,o); e=err(t,ev())
                        if e<best[0]-1e-9: best=(e,str(o))
                    G.f_set(k,str(best[1]).lower()=='true'); 
                    if str(best[1]).lower()=='false': chosen[k]='OFF'
                for k,opts in CHOICE.items():
                    if pre[k] not in ('nil','None'): continue   # export sets it: keep
                    best=(err(t,ev()),G.f_get(k))
                    for o in ['None']+opts:
                        G.f_set(k,o); e=err(t,ev())
                        if e<best[0]-1e-9: best=(e,o)
                    G.f_set(k,best[1]); chosen[k]=best[1]
            g=ev()
        r={'name':c['name'],'cls':c['cls'],'e0':e0,'e':err(t,g),'chosen':{k.split('Dead')[-1][-14:] if 'Dead' in k else k[-14:]:v[:22] for k,v in chosen.items() if v not in('None','nil')},'diff':diffs(t,g),'afin':rep}
        out.append(r); print('R|%-20s %-18s err %.0f -> %.0f | %s'%(c['name'][:20],c['cls'][:18],e0,r['e'],r['diff']),flush=True)
    json.dump(out,open('/home/claude/study/val/fit_%s.json'%mode,'w'),ensure_ascii=False,indent=1)
