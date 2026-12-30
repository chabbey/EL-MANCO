exec(open('/home/claude/study/fem/m28.py').read())
N=open('/home/claude/study/p3012/p.xml').read()
b=M(N); line('PABLO hoy (PoB 30/12)',b)
print('R| botas actuales:',itemtext(N,'Boots')[:400].replace('\n',' | '))
BOOTS='''Rarity: RARE
Botas CDR
Bound Sandals
Quality: 20
Item Level: 82
LevelReq: 0
Implicits: 0
35% increased Movement Speed
+80 to maximum Mana
80% increased Energy Shield
26% increased Cooldown Recovery Rate
Cannot be Frozen'''
a=M(put(N,'Boots',BOOTS)); line('PABLO + botas CDR de Dédalo',a,b)
ST='''Rarity: RARE
Vengeance Goad
Sanctified Staff
Quality: 0
Item Level: 81
LevelReq: 0
Implicits: 2
{rune}60% increased Spell Damage
{rune}+1 to Level of all Spell Skills
99% more Spell Damage
+5 to Level of all Chaos Spell Skills
Gain 45% of Damage as Extra Chaos Damage
43% increased Cast Speed
Gain 13% of Elemental Damage as Extra Cold Damage'''
c=M(put(N,'Weapon 1',ST)); line('PABLO + bastón Vengeance Goad (plan)',c,b)
ST2=ST.replace('Quality: 0','Quality: 20'); c2=M(put(N,'Weapon 1',ST2)); line('  … con calidad 20',c2,b)
