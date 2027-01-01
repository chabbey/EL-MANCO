exec(open("/home/claude/study/dedalo_evis/ruta2.py").read().split("\nb=runx(X)")[0])
JADE="""Rarity: RARE
Jade Test
Jade Amulet
Catalyst: Reaver
CatalystQuality: 20
Item Level: 82
Implicits: 1
{tags:attribute}+13 to Dexterity
{tags:attack}+3 to Level of all Melee Skills
{desecrated}+48 to Spirit
{tags:resource,life}+110 to maximum Life
{tags:elemental_resistance,resistance}+13% to all Elemental Resistances
"""
BLOOD="""Rarity: RARE
Blood Test
Bloodstone Amulet
Catalyst: Reaver
CatalystQuality: 20
Item Level: 82
Implicits: 1
{tags:resource,life}+39 to maximum Life
{tags:attack}+3 to Level of all Melee Skills
{desecrated}+48 to Spirit
{tags:defences,energy_shield}+83 to maximum Energy Shield
{tags:elemental_resistance,lightning_resistance,resistance}+33% to Lightning Resistance
{tags:elemental_resistance,fire_resistance,resistance}+38% to Fire Resistance
"""
b=runx(X)
def L(lab,x):
    d=runx(x); print('R|%-46s DPS %6.2fM (%+6.1f%%) EHP %6d spirit %4s | %s'%(lab,d['dc']/1e6,(d['dc']/b['dc']-1)*100,d['TotalEHP'],d['SpiritUnreserved'],G.z_x()),flush=True)
Z=X
for s,t in PIEZAS.items(): Z=put(Z,s,V.get(s,t))
L('Ruta v2 (Amber + Breach + Reaver 40)',Z)
L('Jade Reaver 20 (sin Breach)',put(Z,'Amulet',JADE))
L('Jade + Breach + Reaver 40',put(Z,'Amulet',JADE.replace('CatalystQuality: 20','CatalystQuality: 40')+'{fractured}{crafted}20% to Maximum Quality\n'))
L('Bloodstone Reaver 20 (sin Breach)',put(Z,'Amulet',BLOOD))
L('Bloodstone + Breach (pierde ES 83) + Reaver 40',put(Z,'Amulet',BLOOD.replace('CatalystQuality: 20','CatalystQuality: 40').replace('{tags:defences,energy_shield}+83 to maximum Energy Shield\n','')+'{fractured}{crafted}20% to Maximum Quality\n'))
