exec(open("/home/claude/study/dedalo_evis/botas.py").read().split("\nb=runx(X)")[0])
AZ="""Rarity: RARE
Az
Azure Amulet
Catalyst: Reaver
CatalystQuality: 20
Item Level: 80
Implicits: 2
{enchant}Allocates The Frenzied Bear
20% increased Mana Regeneration Rate
{tags:defences,energy_shield}+59 to maximum Energy Shield
16% increased Rarity of Items found
{tags:attack}+3 to Level of all Melee Skills
17% increased Cast Speed
{tags:elemental_resistance,lightning_resistance,resistance}+35% to Lightning Resistance
{desecrated}+35 to Spirit
"""
DRAKE="""Rarity: RARE
D
Drakeskin Boots
Item Level: 84
Quality: 20
Sockets: S
Rune: Lesser Iron Rune
Implicits: 3
{enchant}{rune}+18% to Cold Resistance
{enchant}{rune}Bonded: +20 to maximum Life
{enchant}{rune}Bonded: +20 to maximum Mana
30% increased Movement Speed
+117 to Evasion Rating
{tags:resource,life}+135 to maximum Life
{tags:attribute}+24 to Dexterity
{tags:elemental_resistance,fire_resistance,resistance}+31% to Fire Resistance
{crafted}+11 to Spirit
"""
DRAKE=DRAKE.replace('Rune: Lesser Iron Rune\n','')
b=runx(X)
def L(lab,x):
    d=runx(x); print('R|%-44s DPS %6.2fM EHP %6d spirit %4s | %s'%(lab,d['dc']/1e6,d['TotalEHP'],d['SpiritUnreserved'],G.z_x()),flush=True)
Y=put(put(X,'Body Armour',DOOM),'Amulet',AZ)
L('Doom + Azure + Vaal Greaves 5c',put(Y,'Boots',V['Vaal Greaves 5c (MS30, Spirit14, fuego37, rayo27)']))
L('Doom + Azure + Drakeskin 120ex',put(Y,'Boots',DRAKE))
Y2=put(put(X,'Body Armour',DOOM),'Amulet',BLOOD8)
L('Doom + Bloodstone + Vaal Greaves 5c',put(Y2,'Boots',V['Vaal Greaves 5c (MS30, Spirit14, fuego37, rayo27)']))
L('Doom + Bloodstone + Drakeskin 120ex',put(Y2,'Boots',DRAKE))
