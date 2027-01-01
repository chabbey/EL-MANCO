exec(open('/home/claude/study/dedalo_evis/medir.py').read().split("b=runx(X)")[0])
def add(t,lines): return t.rstrip('\n')+'\n'+'\n'.join(lines)+'\n'
V={}
V['Ring 1']=add(R1,['{crafted}8% increased Attack Speed'])
V['Belt']=add(BELT,['{fractured}Grants Skill: Purity of Lightning','{crafted}25% increased Explicit Resistance Modifier magnitudes'])
V['Body Armour']=add(BODY,['{fractured}Gain 7% of maximum Life as Extra maximum Energy Shield'])
V['Amulet']=add(AMU.replace('CatalystQuality: 20','CatalystQuality: 40'),['{fractured}{crafted}20% to Maximum Quality'])
V['Ring 2']=add(R2.replace('CatalystQuality: 20','CatalystQuality: 40'),['{fractured}{crafted}20% to Maximum Quality'])
V['Boots']=add(BOOTS,['{crafted}+12 to Spirit'])
V['Helmet']=add(HELM,['+29 to Intelligence','+43% to Cold Resistance','{desecrated}+67 to maximum Energy Shield'])
b=runx(X)
def L(lab,x):
    d=runx(x); print('R|%-40s DPS %6.2fM (%+6.1f%%) EHP %6d spirit %4s | %s'%(lab,d['dc']/1e6,(d['dc']/b['dc']-1)*100,d['TotalEHP'],d['SpiritUnreserved'],G.z_x()),flush=True); return d
L('muda original',X)
Y=X
for s,t in PIEZAS.items(): Y=put(Y,s,t)
L('Plan Dedalo 31-12 (todas)',Y)
Z=Y
for s,t in V.items():
    L('  + mejora en '+s,put(Y,s,t)); Z=put(Z,s,t)
L('RUTA MINOS v1 (todas las mejoras)',Z)
open('/home/claude/study/dedalo_evis/ruta1.xml','w').write(Z)
