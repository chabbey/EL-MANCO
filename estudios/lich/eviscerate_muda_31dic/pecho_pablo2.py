exec(open("/home/claude/study/dedalo_evis/pecho_pablo.py").read().split("\nb=runx(X)")[0])
def body2(extra=[]):
    t="""Rarity: RARE
Agony Pelt
Assassin Garb
Item Level: 81
Quality: 20
Sockets: S S
Rune: Perfect Iron Rune
Rune: Perfect Iron Rune
Implicits: 3
{enchant}{rune}40% increased Armour, Evasion and Energy Shield
{enchant}{rune}Bonded: +40 to maximum Life
{enchant}{rune}Bonded: +40 to maximum Mana
39% increased Evasion and Energy Shield
{tags:resource,life}+42 to maximum Life
+60 to Spirit
"""
    return t+''.join(l+'\n' for l in extra)
COLD='{tags:elemental_resistance,cold_resistance,resistance}+38% to Cold Resistance'
LES='{fractured}Gain 7% of maximum Life as Extra maximum Energy Shield'
b=runx(X)
def L(lab,bo):
    d=runx(put(put(X,'Amulet',AM),'Body Armour',bo)); print('R|%-54s DPS %6.2fM EHP %6d spirit %4s | %s'%(lab,d['dc']/1e6,d['TotalEHP'],d['SpiritUnreserved'],G.z_x()),flush=True)
L('Agony Pelt Q20+runas + fuego + frio (sufijo basura sigue)',body2(['35% reduced Attribute Requirements',FIRE,COLD]))
L('Agony Pelt ... + Bloodmark Life->ES en el sufijo basura',body2([FIRE,COLD,LES]))
