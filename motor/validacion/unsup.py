import json,sys
sys.path.insert(0,'/home/claude/study/val'); from fit import *
eng.rt.execute(r'''function u_list() local s=''
 for slotName,slot in pairs(build.itemsTab.slots) do local it=build.itemsTab.items[slot.selItemId]
  if it and not slotName:find('Swap') then
   for _,lst in ipairs({it.explicitModLines or {}, it.implicitModLines or {}, it.enchantModLines or {}, it.runeModLines or {}}) do
    for _,ml in ipairs(lst) do if ml.extra then s=s..'ITEM '..slotName..' ['..tostring(it.title or it.name)..']: '..ml.line..'\n' end end end end end
 for id,n in pairs(build.spec.allocNodes) do if n.unknown or (n.sd and n.modList and #n.modList==0 and n.type~="ClassStart" and n.type~="AscendClassStart") then s=s..'NODE '..tostring(n.dn)..': '..table.concat(n.sd or {},' / ')..'\n' end end
 return s end''')
D=json.load(open('/home/claude/study/val/data.json'))
for c in D:
    if c['name'] not in sys.argv[1:]: continue
    G.f_load(dec(c['pob']),False); print('=====',c['name'],c['cls']); print(G.u_list())
