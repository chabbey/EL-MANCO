exec(open("/home/claude/study/dedalo_evis/par1b.py").read().split("\nb=runx(X)")[0])
AM=withench(JADE40)
def body(q=0,runes=False,extra=[]):
    t="""Rarity: RARE
Corruption Keep
Assassin Garb
Item Level: 81
Quality: %d
"""%q
    if runes: t+="Sockets: S S\nRune: Perfect Iron Rune\nRune: Perfect Iron Rune\nImplicits: 3\n{enchant}{rune}40% increased Armour, Evasion and Energy Shield\n{enchant}{rune}Bonded: +40 to maximum Life\n{enchant}{rune}Bonded: +40 to maximum Mana\n"
    else: t+="Implicits: 0\n"
    t+="+60 to Spirit\n{crafted}75% increased Evasion and Energy Shield\n{tags:elemental_resistance,cold_resistance,resistance}+36% to Cold Resistance\n"
    return t+''.join(l+'\n' for l in extra)
LIFE='{tags:resource,life}+96 to maximum Life'
DES='{desecrated}+130 to Evasion Rating\n{desecrated}+40 to maximum Energy Shield'
FIRE='{tags:elemental_resistance,fire_resistance,resistance}+38% to Fire Resistance'
b=runx(X)
def L(lab,bo):
    d=runx(put(put(X,'Amulet',AM),'Body Armour',bo)); print('R|%-50s DPS %6.2fM (%+5.1f%%) EHP %6d spirit %4s | %s'%(lab,d['dc']/1e6,(d['dc']/b['dc']-1)*100,d['TotalEHP'],d['SpiritUnreserved'],G.z_x()),flush=True)
print('R|muda: 22.21M / EHP 43876 / spirit 0')
L('P0 tal cual (calidad 0, sin runas)',body())
L('P1 + calidad 20 + 2 Perfect Iron Rune',body(20,True))
L('P2 P1 + prefijo +96 vida + sufijo fuego',body(20,True,[LIFE,FIRE]))
L('P3 P1 + desecrado ev/ES plano + sufijo fuego',body(20,True,[DES,FIRE]))
L('P4 P2 + Life->ES 7% (Bloodvial)',body(20,True,[LIFE,FIRE,'{fractured}Gain 7% of maximum Life as Extra maximum Energy Shield']))
L('P5 P3 + Life->ES 7% (Bloodvial)',body(20,True,[DES,FIRE,'{fractured}Gain 7% of maximum Life as Extra maximum Energy Shield']))
