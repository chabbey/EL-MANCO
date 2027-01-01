exec(open("/home/claude/study/dedalo_evis/par1.py").read().split("\nb=runx(X)")[0])
ENCH='{enchant}Allocates The Frenzied Bear\n'
JADE40=AMB40.replace('Amber Amulet','Jade Amulet').replace('+15 to Strength','+13 to Dexterity')
def withench(t): return t.replace('Implicits: 1\n','Implicits: 2\n'+ENCH)
b=runx(X)
def L(lab,x):
    d=runx(x); print('R|%-52s DPS %6.2fM (%+6.1f%%) EHP %6d spirit %4s | %s'%(lab,d['dc']/1e6,(d['dc']/b['dc']-1)*100,d['TotalEHP'],d['SpiritUnreserved'],G.z_x()),flush=True)
BB=add(BODY,[LIFE_ES])
L('D (Amber R40, sin anoint)',put(put(X,'Body Armour',BB),'Amulet',AMB40))
L('D + anoint Frenzied Bear',put(put(X,'Body Armour',BB),'Amulet',withench(AMB40)))
L('D con Jade (Dex) + anoint',put(put(X,'Body Armour',BB),'Amulet',withench(JADE40)))
