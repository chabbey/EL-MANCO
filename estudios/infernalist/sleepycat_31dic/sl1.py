exec(open('/home/claude/study/fem/m28.py').read())
S=open('/home/claude/study/sleepy/s.xml').read()
eng.rt.execute(r'''function mo() local o=build.calcsTab.mainOutput local sk=build.calcsTab.mainEnv.player.mainSkill local t={} for _,k in ipairs({'TotalDPS','CombinedDPS','FullDPS','TotalEHP','Life','LifeUnreserved','EnergyShield','Mana','ManaUnreserved','Spirit','SpiritUnreserved','FireResist','ColdResist','LightningResist','ChaosResist','EffectiveLootRarityMod','ManaRegenRecovery','Str','Dex','Int'}) do t[#t+1]=k..'='..tostring(o[k] and math.floor(o[k]*100+0.5)/100) end return 'MAIN='..tostring(sk and sk.activeEffect.grantedEffect.name)..' '..table.concat(t,' ') end
function skl() local s='' for _,a in ipairs(build.calcsTab.mainEnv.player.activeSkillList) do s=s..a.activeEffect.grantedEffect.name..'; ' end return s end''')
G.f_load(S,False); json.loads(G.m_all()); print('R|',G.mo()); print('R| activas:',G.skl())
