import sys; sys.path.insert(0,'/home/claude/study/dedalo_enc')
exec(open('/home/claude/study/dedalo_enc/runw.py').read().split("run('Sorrow")[0])
from sess import Sess
B=['+4 to Level of all Cold Spell Skills','23% increased Cast Speed','49% increased Critical Hit Chance for Spells','{crafted}45% more Spell Damage']
S=Sess(); G=eng.rt.globals()
eng.rt.execute(r'''function costs()
 local s=""
 for _,as in ipairs(build.calcsTab.mainEnv.player.activeSkillList) do
   local n=as.activeEffect.grantedEffect.name
   if n=="Dark Consequences" or n=="Doom Blast" or n=="Power Siphon" or n=="Elemental Weakness" then
     local o=as.output or {}; if not as.skillTypes then as.skillTypes={} end
     s=s..n..": LifeCost="..tostring(o.LifeCost).." ManaCost="..tostring(o.ManaCost).." trig="..tostring(as.skillTypes and as.skillTypes[SkillType.Triggered]).." | "
   end end return s end''')
for nm,l in [('sin E1',B),('con E1',B+['{desecrated}46% more Spell Damage with Spells that cost Life'])]:
    S.load(set_item(N,14,wand(l))); S.calc(); o=G.build.calcsTab.mainOutput
    print(nm,[(s.name,round(s.dps or 0)) for s in o.SkillDPS.values()][:5]); print(G.costs())
