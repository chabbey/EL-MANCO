exec(open("/home/claude/study/dedalo_evis/amu3.py").read().split("\nb=runx(X)")[0])
H40="Rarity: RARE\nA\n%s\nCatalyst: Reaver\nCatalystQuality: 40\nItem Level: 82\nImplicits: 2\n{enchant}Allocates The Frenzied Bear\n"
SOL8=H40%'Solar Amulet'+"""+12 to Spirit
{fractured}20% to Maximum Quality
38% increased Spell Damage
{tags:attack}+3 to Level of all Melee Skills
{tags:attribute}+33 to Dexterity
{tags:elemental_resistance,cold_resistance,resistance}+21% to Cold Resistance
{desecrated}+35 to Spirit
"""
JAD15=H40%'Jade Amulet'+"""{tags:attribute}+13 to Dexterity
{fractured}20% to Maximum Quality
38% increased Spell Damage
{tags:attack}+3 to Level of all Melee Skills
{tags:elemental_resistance,lightning_resistance,resistance}+15% to Lightning Resistance
34% increased Mana Regeneration Rate
{desecrated}+37 to Spirit
"""
BL15=H40%'Bloodstone Amulet'+"""{tags:resource,life}+33 to maximum Life
{fractured}20% to Maximum Quality
+61 to maximum Mana
{tags:attack}+3 to Level of all Melee Skills
{tags:elemental_resistance,cold_resistance,resistance}+35% to Cold Resistance
43% increased Mana Regeneration Rate
{desecrated}+36 to Spirit
"""
AMUS={'Azure 11 (sin MQ)':(AZ,11),'Bloodstone 12 (sin MQ, spirit 44)':(BL12,12),'Solar 8 (MQ, spirit 47, Dex33) [solo online]':(SOL8,8),'Jade 15 (MQ, Dex13, rayo15)':(JAD15,15),'Bloodstone 15 (MQ, frio35)':(BL15,15)}
BOOTS={'Vaal':(VG,0.26),'Drake':(DRAKE,0.36)}
Y=put(X,'Body Armour',DOOM)
print('R|amuleto|botas|DPS M|EHP|spirit|fuego|rayo|Str|Dex|Int|deficit_res|deficit_attr|coste')
for an,(at,ac) in AMUS.items():
    for bn,(bt,bc) in BOOTS.items():
        d=runx(put(put(Y,'Amulet',at),'Boots',bt)); o=G.z_x()
        m=re.search(r'res (\S+)/(\S+)/(\S+)/(\S+).*Str (\d+)/(\d+) Dex (\d+)/(\d+) Int (\d+)/(\d+)',o)
        f,c,l,ch=[float(x) for x in m.groups()[:4]]; S,SR,D,DR,I,IR=[int(x) for x in m.groups()[4:]]
        dres=max(0,75-f)+max(0,75-c)+max(0,75-l); dat=max(0,SR-S)+max(0,DR-D)+max(0,IR-I)
        print('R|%s|%s|%.2f|%d|%s|%.0f|%.0f|%d|%d|%d|%.0f|%d|%.1f'%(an,bn,d['dc']/1e6,d['TotalEHP'],d['SpiritUnreserved'],f,l,S,D,I,dres,dat,ac+bc),flush=True)
