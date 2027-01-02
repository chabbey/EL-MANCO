exec(open("/home/claude/study/dedalo_evis/pecho_pablo2.py").read().split("\nb=runx(X)")[0])
def body3(extra=[]):
    t="""Rarity: RARE
Doom Carapace
Assassin Garb
Item Level: 82
Quality: 20
Sockets: S S
Rune: Perfect Iron Rune
Rune: Perfect Iron Rune
Implicits: 3
{enchant}{rune}40% increased Armour, Evasion and Energy Shield
{enchant}{rune}Bonded: +40 to maximum Life
{enchant}{rune}Bonded: +40 to maximum Mana
87% increased Evasion and Energy Shield
+61 to Spirit
{tags:elemental_resistance,cold_resistance,resistance}+33% to Cold Resistance
"""
    return t+''.join(l+'\n' for l in extra)
LT='{tags:elemental_resistance,lightning_resistance,resistance}+22% to Lightning Resistance'
b=runx(X)
def L(lab,bo):
    d=runx(put(put(X,'Amulet',AM),'Body Armour',bo)); print('R|%-54s DPS %6.2fM EHP %6d spirit %4s | %s'%(lab,d['dc']/1e6,d['TotalEHP'],d['SpiritUnreserved'],G.z_x()),flush=True)
L('Doom: calidad+runas (tal cual + Q/runas)',body3([LT]))
L('Doom: + desecrado ev/ES plano + fuego',body3([LT,DES,FIRE]))
L('Doom: + desecrado + fuego + Bloodmark en el rayo',body3([DES,FIRE,LES]))
