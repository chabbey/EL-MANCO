exec(open('/home/claude/study/fem/sl4.py').read().split("SK=re.findall")[0])
exec(open('/home/claude/study/dedalo_evis/items.py').read())
import re,json
X=open('/home/claude/study/muda/m.xml').read()
def slotmap(x):
    return {n:i for i,n in re.findall(r'<Slot itemId="(\d+)"[^>]*name="([^"]+)"',x)}
def put(x,slot,text):
    iid=slotmap(x)[slot]
    return re.sub(r'(<Item id="%s"[^>]*>)(.*?)(</Item>)'%iid, lambda m: m.group(1)+'\n'+text.strip()+'\n'+m.group(3), x, count=1, flags=re.S)
eng.rt.execute(r'''function z_x() local o=build.calcsTab.mainOutput local c=build.calcsTab.mainEnv.player.modDB.conditions return string.format('res %s/%s/%s/%s LowLife=%s Life=%s ES=%s Str %s/%s Dex %s/%s Int %s/%s',tostring(o.FireResist),tostring(o.ColdResist),tostring(o.LightningResist),tostring(o.ChaosResist),tostring(c.LowLife),tostring(o.Life),tostring(o.EnergyShield),tostring(o.Str),tostring(o.ReqStr),tostring(o.Dex),tostring(o.ReqDex),tostring(o.Int),tostring(o.ReqInt)) end''')
b=runx(X)
def L(lab,x):
    d=runx(x); print('R|%-34s DPS %6.2fM (%+6.1f%%) EHP %6d spirit %4s | %s'%(lab,d['dc']/1e6,(d['dc']/b['dc']-1)*100,d['TotalEHP'],d['SpiritUnreserved'],G.z_x()),flush=True)
L('muda original',X)
Y=X
for s,t in PIEZAS.items():
    L('solo '+s,put(X,s,t)); Y=put(Y,s,t)
L('TODAS las piezas de Dedalo',Y)
open('/home/claude/study/dedalo_evis/version_dedalo.xml','w').write(Y)
