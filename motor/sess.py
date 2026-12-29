import json, sys, time, re
sys.path.insert(0, '/home/claude/study/plus25')
from lib import *
LUA_S = r'''
local dkjson = require "dkjson"
S = {}
local function refresh() build.buildFlag = true; runCallback("OnFrame") end
function s_afin(text) local cs=build.configTab.configSets[build.configTab.activeConfigSetId]
  table.insert(cs.customModsList,{title="Afinidad",enabled=true,text=text}); build.configTab:BuildModList(); refresh() end
function s_load(xmlText, questsJson, allFull, choicesJson, respectExport)
  if GlobalCache and GlobalCache.cachedData then wipeGlobalCache() end
  loadBuildFromXML(xmlText, "s"); __poe2_force_load_tree(build)
  if allFull then for _, g in ipairs(build.skillsTab.socketGroupList) do g.includeInFullDPS = true end end
  for _, q in ipairs(dkjson.decode(questsJson)) do
    if not respectExport or build.configTab.input[q] == nil then build.configTab.input[q] = true end end
  for k, v in pairs(dkjson.decode(choicesJson or "{}")) do build.configTab.input[k] = v end
  build.configTab.input.enemyIsBoss = "Pinnacle"; build.configTab.input.resistancePenalty = -60
  build.configTab:BuildModList(); refresh()
  return "ok"
end
function s_calc(main)
  refresh()
  local o = build.calcsTab.mainOutput
  local m = 0
  for _, s in ipairs(o.SkillDPS or {}) do if s.name == main and s.dps > m then m = s.dps end end
  return dkjson.encode({ full = o.FullDPS or 0, main = m, ehp = o.TotalEHP or 0, life = o.Life or 0, es = o.EnergyShield or 0,
     fr = o.FireResist, cr = o.ColdResist, lr = o.LightningResist, xr = o.ChaosResist, phys = o.PhysicalMaximumHitTaken or 0,
     spirit = o.SpiritUnreserved or 0, str = o.Str, dex = o.Dex, int = o.Int, rstr = o.ReqStr, rdex = o.ReqDex, rint = o.ReqInt,
     mana = o.ManaUnreserved or 0, mcost = o.ManaCost or 0 })
end
function s_groups()
  local out = {}
  for gi, g in ipairs(build.skillsTab.socketGroupList) do
    local gems = {}
    for _, gem in ipairs(g.gemList) do table.insert(gems, { name = gem.nameSpec, level = gem.level, support = gem.gemData and gem.gemData.grantedEffect and gem.gemData.grantedEffect.support or false }) end
    table.insert(out, { i = gi, label = g.label, slot = g.slot, gems = gems })
  end
  return dkjson.encode(out)
end
function s_setgem(gi, ji, name)
  local g = build.skillsTab.socketGroupList[gi]; local gem = g.gemList[ji]
  local old = gem.nameSpec
  gem.nameSpec = name; gem.gemId = nil; gem.skillId = nil; gem.gemData = nil
  build.skillsTab:ProcessSocketGroup(g)
  return old
end
function s_supports()
  local out = {}
  for id, gd in pairs(build.data.gems) do
    if gd.grantedEffect and gd.grantedEffect.support and not gd.grantedEffect.hidden then table.insert(out, gd.name) end
  end
  return dkjson.encode(out)
end
function s_alloc(id) local n = build.spec.nodes[id]; if not n then return "none" end; n.alloc = true; build.spec.allocNodes[id] = n; return n.dn end
function s_dealloc(id) local n = build.spec.nodes[id]; if not n then return "none" end; n.alloc = false; build.spec.allocNodes[id] = nil; return n.dn end
function s_notables()
  local out = {}
  for id, n in pairs(build.spec.nodes) do
    if (n.isNotable or n.type == "Notable") and not n.ascendancyName and not n.alloc and n.dn then table.insert(out, { id = id, name = n.dn }) end
  end
  return dkjson.encode(out)
end
function s_save() return build:SaveDB("x") end
'''
class Sess:
    def __init__(s): eng.rt.execute(LUA_S); s.G = eng.rt.globals()
    # quest_mode: 'usuario' (por defecto: misiones fijas hechas + elecciones de Pablo, quest_usuario.json)
    #             'export'  (respeta lo que diga el XML; las fijas que no diga = hechas; sin elecciones)
    #             dict      (elecciones explícitas, p. ej. las ajustadas a poe.ninja)
    # afin_cuentas: dict de poe.ninja {'fire':4,...} para afinidades exactas; None = recuento heurístico.
    def load(s, x, allfull=True):
        import os
        modo = getattr(s, 'quest_mode', None)
        if modo is None: modo = 'usuario' if getattr(s, 'usar_quest_usuario', True) else 'export'
        if isinstance(modo, dict): ch, resp = modo, False
        elif modo == 'usuario':
            qf = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'quest_usuario.json')
            ch, resp = (json.load(open(qf, encoding='utf-8')) if os.path.exists(qf) else {}), False
        else: ch, resp = {}, True
        r = s.G.s_load(x, json.dumps(QUESTS), allfull, json.dumps(ch), resp)
        s.afin_rep = ['misiones: %s (%d elecciones)' % (modo if isinstance(modo, str) else 'dict', len(ch))]
        try:
            import afinidades
            if '0.28' in os.environ.get('MINOS_ENGINE', ''):   # PoB 0.28 ya modela afinidades y misiones (en el árbol)
                s.afin_rep += ['afinidades: nativas PoB 0.28']; return r
            l, rep = afinidades.lineas(x, getattr(s, 'afin_cuentas', None)); s.afin_rep += rep
            if l: s.G.s_afin('\n'.join(l))
        except Exception as e: s.afin_rep += ['ERROR afinidades: %s' % e]
        return r
    def calc(s, main=''): return json.loads(s.G.s_calc(main))
    def groups(s): return json.loads(s.G.s_groups())
    def setgem(s, gi, ji, name): return s.G.s_setgem(gi, ji, name)
    def supports(s): return json.loads(s.G.s_supports())
    def notables(s): return json.loads(s.G.s_notables())
    def alloc(s, i): return s.G.s_alloc(i)
    def dealloc(s, i): return s.G.s_dealloc(i)
    def save(s): return s.G.s_save()
LUA_T = r'''
local dkjson = require "dkjson"
function t_frontier(maxd)
  local spec = build.spec
  spec:BuildAllDependsAndPaths()
  local out = {}
  for id, n in pairs(spec.nodes) do
    if not n.alloc and not n.ascendancyName and n.pathDist and n.pathDist <= maxd and n.path and #n.path > 0 and n.type ~= "ClassStart" and n.type ~= "AscendClassStart" and not n.isProxy then
      local ids = {}
      for _, p in ipairs(n.path) do table.insert(ids, p.id) end
      table.insert(out, { id = id, name = n.dn, kind = n.type, dist = n.pathDist, path = ids, attr = n.isAttribute or false })
    end
  end
  return dkjson.encode(out)
end
function t_leaves()
  local spec = build.spec
  spec:BuildAllDependsAndPaths()
  local out = {}
  for id, n in pairs(spec.allocNodes) do
    if not n.ascendancyName and n.type ~= "ClassStart" and n.type ~= "AscendClassStart" and not n.isAttribute and n.type ~= "Keystone" and #n.depends == 1 then
      table.insert(out, { id = id, name = n.dn, kind = n.type })
    end
  end
  return dkjson.encode(out)
end
function t_setmany(idsJson, on)
  local spec = build.spec
  for _, id in ipairs(dkjson.decode(idsJson)) do
    local n = spec.nodes[id]
    if n then if on then n.alloc = true; spec.allocNodes[id] = n else n.alloc = false; spec.allocNodes[id] = nil end end
  end
  return "ok"
end
function t_count()
  local c = 0
  for id, n in pairs(build.spec.allocNodes) do if not n.ascendancyName and n.type ~= "ClassStart" and n.type ~= "AscendClassStart" then c = c + 1 end end
  return c
end
function t_alloc_ids()
  local out = {}
  for id, n in pairs(build.spec.allocNodes) do table.insert(out, id) end
  return dkjson.encode(out)
end
'''
def _tinit(S):
    eng.rt.execute(LUA_T)
Sess.tinit = lambda s: _tinit(s)
Sess.frontier = lambda s, d: json.loads(s.G.t_frontier(d))
Sess.leaves = lambda s: json.loads(s.G.t_leaves())
Sess.setmany = lambda s, ids, on: s.G.t_setmany(json.dumps(ids), on)
Sess.count = lambda s: s.G.t_count()
