exec(open("/home/claude/study/dedalo_evis/ruta1.py").read().split("\nb=runx(X)")[0])
V['Gloves']=GLOVES.replace('29% increased Critical Damage Bonus','{tags:attribute}+30 to Dexterity')
V['Boots']=add(BOOTS,['{crafted}+12 to Spirit','{tags:elemental_resistance,fire_resistance,resistance}+38% to Fire Resistance'])
V['Amulet']=V['Amulet'].replace('+12 to Strength','+15 to Strength')
b=runx(X)
def L(lab,x):
    d=runx(x); print('R|%-40s DPS %6.2fM (%+6.1f%%) EHP %6d spirit %4s | %s'%(lab,d['dc']/1e6,(d['dc']/b['dc']-1)*100,d['TotalEHP'],d['SpiritUnreserved'],G.z_x()),flush=True); return d
Z=X
for s,t in PIEZAS.items(): Z=put(Z,s,V.get(s,t))
L('RUTA MINOS v2',Z)
open('/home/claude/study/dedalo_evis/ruta2.xml','w').write(Z)
