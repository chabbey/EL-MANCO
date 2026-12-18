LUA = r'''
function st() build.buildFlag = true; build.calcsTab:BuildOutput(); local o = build.calcsTab.mainOutput; return string.format("full=%.0f spiritFree=%s ehp=%.0f", o.FullDPS or 0, tostring(o.SpiritUnreserved), o.TotalEHP or 0) end
function grpOn(gi, on) build.skillsTab.socketGroupList[gi].enabled = on; build.skillsTab:ProcessSocketGroup(build.skillsTab.socketGroupList[gi]) end
function setlist(gi, names)
  local g = build.skillsTab.socketGroupList[gi]; g.gemList = {}
  for i, name in ipairs(names) do
    local gem = { level = 20, quality = 0, enabled = true, enableGlobal1 = true, enableGlobal2 = true, count = 1 }
    if name == "Despair" then gem.level = 19; gem.quality = 20 end
    for id, gd in pairs(build.data.gems) do if gd.name == name then gem.gemId = id; gem.skillId = gd.grantedEffectId; gem.nameSpec = name; break end end
    g.gemList[i] = gem
  end
  build.skillsTab:ProcessSocketGroup(g); local out = "" for _, gem in ipairs(g.gemList) do out = out .. tostring(gem.gemData and gem.gemData.name) .. "/" .. tostring(gem.errMsg) .. " " end return out end
function curses() local o = build.calcsTab.mainEnv.player.output; return "curseLimit=" .. tostring(build.calcsTab.mainEnv.player.modDB:Sum("BASE", nil, "EnemyCurseLimit")) end
'''
