# Inspección de SALIDA de PoB (oráculo): desglose de daño, INC/MORE/gain, enemigo y maldiciones. No se copia lógica.
import sys
exec(open('/home/claude/study/fem/sl4.py').read().split("SK=re.findall")[0])
X=open(sys.argv[1]).read()
eng.rt.execute(r'''function z_d()
 local env=build.calcsTab.mainEnv local sk=env.player.mainSkill local o=build.calcsTab.mainOutput local bd=env.player.breakdown local t={}
 t[#t+1]='skill='..tostring(sk.activeEffect.grantedEffect.name)..' lvl='..tostring(sk.activeEffect.level)
 for _,k in ipairs({'TotalDPS','AverageHit','Speed','CritChance','CritMultiplier','ProjectileCount','HitChance','Accuracy','ScaledDamageEffect','DamageEffectiveness'}) do t[#t+1]=k..'='..tostring(o[k]) end
 for _,k in ipairs({'Physical','Cold','Lightning','Fire','Chaos','Speed','CritChance','CritMultiplier'}) do if bd[k] then local l={} for i,x in ipairs(bd[k]) do l[#l+1]=type(x)=='table' and 'tbl' or tostring(x) end
   if bd[k].damageTypes then for _,dt in ipairs(bd[k].damageTypes) do l[#l+1]='[inc '..tostring(dt.inc)..' more '..tostring(dt.more)..']' end end
   t[#t+1]='BD '..k..': '..table.concat(l,' | ') end end
 local mh=bd.MainHand if mh then for _,k in ipairs({'Physical','Cold','Lightning','Fire','Chaos','Speed','CritChance','CritMultiplier'}) do if mh[k] then local l={} for i,x in ipairs(mh[k]) do l[#l+1]=type(x)=='table' and 'tbl' or tostring(x) end
   if mh[k].damageTypes then for _,dt in ipairs(mh[k].damageTypes) do l[#l+1]='[inc '..tostring(dt.inc)..' more '..tostring(dt.more)..']' end end
   t[#t+1]='MH '..k..': '..table.concat(l,' | ') end end end
 local omh=o.MainHand if omh then for _,k in ipairs({'AverageHit','Speed','CritChance','CritMultiplier','TotalDPS','HitChance','ColdEffMult','ChaosEffMult','PhysicalEffMult','FireEffMult','LightningEffMult'}) do t[#t+1]='OMH '..k..'='..tostring(omh[k]) end end
 for _,typ in ipairs({'INC','MORE'}) do for _,st in ipairs({'Damage','ColdDamage','FireDamage','LightningDamage','ElementalDamage','ChaosDamage','PhysicalDamage','Speed','CritChance','CritMultiplier'}) do
   for _,m in ipairs(sk.skillModList:Tabulate(typ,sk.skillCfg,st)) do t[#t+1]=typ..' '..st..' '..tostring(m.value)..' '..tostring(m.mod.source) end end end
 for _,st in ipairs({'DamageGainAsFire','DamageGainAsLightning','DamageGainAsCold','DamageGainAsChaos','PhysicalDamageGainAsChaos','ElementalDamageGainAsFire','ElementalDamageGainAsCold','ElementalDamageGainAsLightning','LightningDamageGainAsChaos','ColdDamageGainAsChaos','FireDamageGainAsChaos'}) do
   for _,m in ipairs(sk.skillModList:Tabulate('BASE',sk.skillCfg,st)) do t[#t+1]='GAIN '..st..' '..tostring(m.value)..' '..tostring(m.mod.source) end end
 for _,st in ipairs({'CritMultiplier','CritChance','Accuracy'}) do for _,m in ipairs(sk.skillModList:Tabulate('BASE',sk.skillCfg,st)) do t[#t+1]='BASE '..st..' '..tostring(m.value)..' '..tostring(m.mod.source) end end
 for _,st in ipairs({'ColdResist','FireResist','LightningResist','ChaosResist','ElementalResist'}) do for _,m in ipairs(env.enemyDB:Tabulate('BASE',nil,st)) do t[#t+1]='ENEMY '..st..' '..tostring(m.value)..' '..tostring(m.mod.source) end end
 for _,k in ipairs({'ColdEffMult','FireEffMult','LightningEffMult','ChaosEffMult','PhysicalEffMult'}) do t[#t+1]=k..'='..tostring(o[k]) end
 if env.curseSlots then for i,c in ipairs(env.curseSlots) do t[#t+1]='CURSE '..tostring(c.name) end end
 return table.concat(t,'\n') end''')
G.f_load(X,False); print(G.z_d())
