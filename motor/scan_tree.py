import sys, json, time; sys.path.insert(0,'/home/claude/study/plus25'); sys.path.insert(0,'/home/claude/study/now7')
from sess import *; from lua_h import LUA
eng.rt.execute(LUA); G = eng.rt.globals()
eng.rt.execute(r'''
function gidx(name) for gi, g in ipairs(build.skillsTab.socketGroupList) do for _, gem in ipairs(g.gemList) do if gem.nameSpec == name then return gi end end end return -1 end
function real() build.buildFlag = true; build.calcsTab:BuildOutput(); local o = build.calcsTab.mainOutput; local t = 0
  for _, s in ipairs(o.SkillDPS or {}) do if s.name == "Dark Consequences" or s.name == "Doom Blast" or s.name == "Power Siphon" then t = t + s.dps end end
  return string.format("%.0f|%.0f|%.0f|%.0f|%.0f", t, o.TotalEHP or 0, o.Life or 0, o.Mana or 0, o.SpiritUnreserved or 0) end
function sd(id) local n = build.spec.nodes[id]; return table.concat(n.sd or {}, " / ") end''')
S = Sess(); S.load(open('/home/claude/study/now9/set1b.xml', encoding='utf-8').read()); S.calc(''); S.tinit()
G.grpOn(G.gidx('Despair'), False)
def R():
    d, e, l, m, sp = map(float, G.real().split('|')); return d, e
b, be = R(); print('BASE', round(b), round(be))
fr = S.frontier(4); print('candidatos', len(fr))
res = []
t0 = time.time()
for c in fr:
    S.setmany(c['path'], True); d, e = R(); S.setmany(c['path'], False)
    pts = len(c['path'])
    res.append(dict(name=c['name'], kind=c['kind'], pts=pts, dps=d/b-1, ehp=e/be-1, id=c['id']))
G.real()
print('tiempo', round(time.time()-t0))
json.dump(res, open('/home/claude/study/now9/scan_tree.json','w'), ensure_ascii=False)
for r in sorted(res, key=lambda r: -r['dps']/r['pts'])[:25]:
    print(f"{r['dps']/r['pts']:+.2%}/pt  {r['dps']:+.1%} dps {r['ehp']:+.1%} ehp  {r['pts']}pt  {r['kind']:9s} {r['name']}")
print('--- EHP')
for r in sorted(res, key=lambda r: -r['ehp']/r['pts'])[:10]:
    print(f"{r['ehp']/r['pts']:+.2%}/pt ehp  {r['dps']:+.1%} dps  {r['pts']}pt  {r['kind']:9s} {r['name']}")
