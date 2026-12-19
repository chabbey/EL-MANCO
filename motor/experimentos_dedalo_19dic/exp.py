import re, sys, json
sys.path.insert(0,'/home/claude/el-manco-repo/motor'); sys.path.insert(0,'/home/claude/study/plus25')
from correcciones import evaluar
from sess import eng
BASE=open('/home/claude/study/now12/now12.xml').read()
def item_text(x,iid):
    m=re.search(r'(<Item id="%s"[^>]*>)(.*?)(</Item>)'%iid,x,re.S); return m
def set_item(x,iid,newtext):
    m=item_text(x,iid); return x[:m.start(2)]+'\n'+newtext+'\n'+x[m.end(2):]
def sub_in_item(x,iid,old,new):
    m=item_text(x,iid); t=m.group(2); assert old in t,(old,iid); return x[:m.start(2)]+t.replace(old,new,1)+x[m.end(2):]
LV=r'''
function lv_list()
  local out={}
  for _,g in ipairs(build.skillsTab.socketGroupList) do for _,gm in ipairs(g.gemList) do
    if gm.nameSpec=="Despair" or gm.nameSpec=="Elemental Weakness" or gm.nameSpec=="Dark Consequences" then
      local lvl=gm.level
      for _,as in ipairs(build.calcsTab.mainEnv.player.activeSkillList) do
        if as.activeEffect and as.activeEffect.grantedEffect and as.activeEffect.grantedEffect.name==gm.nameSpec then lvl=as.activeEffect.level end
      end
      out[gm.nameSpec]=lvl
    end end end
  local s="" for k,v in pairs(out) do s=s..k.."="..tostring(v).." " end return s
end'''
def run(name,x):
    r=evaluar(x)
    eng.rt.execute(LV); lv=eng.rt.globals().lv_list()
    print(f"{name:42s} jefe {r['jefe_real']/1e6:6.3f}M  desp {r['jefe_despair']/1e6:6.3f}M  ehp {r['ehp']:6d} vida {r['vida']} res {r['res']} spirit {r['spirit_libre']} int {r['int']} | {lv}",flush=True)
    return r
LV2=r'''
function lv_attr() local o=build.calcsTab.mainOutput
 return string.format("Str %d/%d Dex %d/%d Int %d/%d", o.Str or 0,o.ReqStr or 0,o.Dex or 0,o.ReqDex or 0,o.Int or 0,o.ReqInt or 0) end'''
_run=run
def run(name,x):
    r=evaluar(x); eng.rt.execute(LV); eng.rt.execute(LV2); G=eng.rt.globals()
    lv=G.lv_list(); at=G.lv_attr()
    print(f"RES|{name}|{r['jefe_real']}|{r['jefe_despair']}|{r['ehp']}|{r['vida']}|{r['res']}|{r['spirit_libre']}|{at}|{lv}",flush=True)
    return r
WAND=13; HELM=14; AMU=19; OFF=6
SPELL1='{enchant}{rune}+1 to Level of all Spell Skills'
BOND='{enchant}{rune}Bonded: Archon recovery period expires 30% faster'
def vertex(c1=4, lose=None, o4='Skill Gems have no Attribute Requirements', extra=(), fixres=False):
    L=['125% increased Evasion and Energy Shield','25% increased Critical Hit Chance','+15% to Chaos Resistance',o4]
    names=['crit','chaos','eves','attr']
    if lose: L=[l for l,n in zip(['125% increased Evasion and Energy Shield','25% increased Critical Hit Chance','+15% to Chaos Resistance',o4],['eves','crit','chaos','attr']) if n!=lose]
    body=['Rarity: UNIQUE','The Vertex','Tribal Mask','Item Level: 82','Quality: 0','Sockets: S','Rune: Soul Core of Zalatl','LevelReq: 60','Implicits: 1','{enchant}{rune}5% increased maximum Mana','Has no Attribute Requirements']+L
    if c1: body.append(f'+{c1} to Level of all Curse Skills')
    body+=list(extra)
    if fixres: body+=['+34% to Cold Resistance','+28% to Lightning Resistance']
    body.append('Corrupted')
    return '\n'.join(body)
