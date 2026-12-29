"""Calibrate poe.ninja figures: compute a poe.ninja export as exported (quests off, PoB default enemy = Pinnacle)
and under Minos's standard conditions (quests on; mapping/boss/pinnacle, penalty -60). Also our cold build."""
import json, pathlib, sys
sys.path.insert(0, "/home/claude/skill/minos/scripts")
import pob_builder
import os
ENGINE = pathlib.Path(os.environ.get("MINOS_ENGINE", "/home/claude/skilltest/engine/v0.26.0"))
QUESTS = ["questAct 1ClearfellBeira", "questAct 1FreythornKing In The Mists", "questAct 1Ogham ManorCandlemass",
          "questAct 2Spires of DesharSisters of Garukhan Shrine", "questAct 3Azak BogIgnagduk",
          "questAct 3Jiquani's MachinariumBlackjaw", "questAct 4Eye of HinekoraSilent Hall",
          "questInterlude 2Khari CrossingMolten Shrine", "questInterlude 3Kriar VillageLythara"]
LUA = r'''
local dkjson = require "dkjson"
local KEYS = { "FullDPS", "TotalEHP", "Life", "EnergyShield", "Mana", "Spirit", "SpiritUnreserved",
  "FireResist", "ColdResist", "LightningResist", "ChaosResist", "PhysicalMaximumHitTaken", "FireMaximumHitTaken",
  "ColdMaximumHitTaken", "LightningMaximumHitTaken", "ChaosMaximumHitTaken", "EffectiveBlockChance",
  "Evasion", "Armour", "EffectiveMovementSpeedMod" }
local function refresh() build.buildFlag = true; runCallback("OnFrame") end
function cal_eval(xmlText, presetsJson, questsJson)
  if GlobalCache and GlobalCache.cachedData then wipeGlobalCache() end
  loadBuildFromXML(xmlText, "cal"); __poe2_force_load_tree(build)
  for _, g in ipairs(build.skillsTab.socketGroupList) do g.includeInFullDPS = true end
  local res = {}
  for _, p in ipairs(dkjson.decode(presetsJson)) do
    if p[1] ~= "export" then
      for _, q in ipairs(dkjson.decode(questsJson)) do build.configTab.input[q] = true end
      build.configTab.input.enemyIsBoss = p[2]
      build.configTab.input.resistancePenalty = -60
    end
    build.configTab:BuildModList(); refresh()
    local o, r = build.calcsTab.mainOutput, {}
    for _, k in ipairs(KEYS) do r[k] = o[k] end
    r.skills = {}
    for _, s in ipairs(o.SkillDPS or {}) do table.insert(r.skills, { name = s.name, dps = s.dps, count = s.count, trigger = s.trigger }) end
    res[p[1]] = r
  end
  return dkjson.encode(res)
end
'''
eng = pob_builder.Engine(ENGINE); eng.rt.execute(LUA); G = eng.rt.globals()
def ev(xml, presets): return json.loads(G.cal_eval(xml, json.dumps(presets), json.dumps(QUESTS)))
out = {}
for name, path, presets in [
    ("monk", "/home/claude/study/video/monk.xml", [["export", None], ["mapping", "None"], ["boss", "Boss"], ["pinnacle", "Pinnacle"]]),
    ("frio", "/home/claude/study/trans/out85/frio-85.xml", [["mapping", "None"], ["boss", "Boss"], ["pinnacle", "Pinnacle"]]),
]:
    out[name] = ev(pathlib.Path(path).read_text(encoding="utf-8"), presets)
    for p, r in out[name].items():
        sk = ", ".join(f"{s['name']} {s['dps']/1000:.0f}k" for s in sorted(r['skills'], key=lambda s: -s['dps'])[:4])
        print(f"{name:5} {p:8} EHP {r['TotalEHP']/1000:6.1f}k | vida {r['Life']} ES {r['EnergyShield']} | res {r['FireResist']}/{r['ColdResist']}/{r['LightningResist']}/{r['ChaosResist']} | maxhit fis {r['PhysicalMaximumHitTaken']:.0f} | {sk}")
pathlib.Path("/home/claude/study/video/calib.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
eng.close()
