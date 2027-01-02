exec(open("/home/claude/study/dedalo_evis/botas2.py").read().split("\nb=runx(X)")[0])
HEAD="Rarity: RARE\nA\n%s\nCatalyst: Reaver\nCatalystQuality: 20\nItem Level: 82\nImplicits: 2\n{enchant}Allocates The Frenzied Bear\n"
AMB11=HEAD%'Amber Amulet'+"""+10 to Strength
{fractured}33% increased Spell Damage
{fractured}28% increased Evasion Rating
{tags:attack}+3 to Level of all Melee Skills
{tags:elemental_resistance,fire_resistance,resistance}+33% to Fire Resistance
22% of Damage taken Recouped as Mana
{desecrated}+38 to Spirit
"""
BL12=HEAD%'Bloodstone Amulet'+"""{tags:resource,life}+38 to maximum Life
{fractured}{tags:elemental_resistance,lightning_resistance,resistance}+18% to Lightning Resistance
+146 to Accuracy Rating
{tags:defences,energy_shield}+36 to maximum Energy Shield
+44 to Spirit
{tags:attack}+3 to Level of all Melee Skills
17% of Damage taken Recouped as Life
"""
VG=V['Vaal Greaves 5c (MS30, Spirit14, fuego37, rayo27)']
b=runx(X)
def L(lab,x):
    d=runx(x); print('R|%-42s DPS %6.2fM EHP %6d spirit %4s | %s'%(lab,d['dc']/1e6,d['TotalEHP'],d['SpiritUnreserved'],G.z_x()),flush=True)
Y=put(X,'Body Armour',DOOM)
L('Azure 11 + Vaal Greaves',put(put(Y,'Amulet',AZ),'Boots',VG))
L('Amber 11 + Drakeskin',put(put(Y,'Amulet',AMB11),'Boots',DRAKE))
L('Amber 11 + Vaal Greaves',put(put(Y,'Amulet',AMB11),'Boots',VG))
L('Bloodstone 12 + Drakeskin',put(put(Y,'Amulet',BL12),'Boots',DRAKE))
L('Bloodstone 12 + Vaal Greaves',put(put(Y,'Amulet',BL12),'Boots',VG))
