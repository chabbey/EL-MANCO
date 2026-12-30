exec(open('/home/claude/study/fem/m28.py').read())
N=open('/home/claude/study/p3012/p.xml').read()
HS='''Rarity: RARE
Honour Spire
Chiming Staff
Quality: 20
Item Level: 82
LevelReq: 62
Implicits: 2
{rune}+1 to Level of all Spell Skills
{rune}+1 to Level of all Curse Skills
Grants Skill: Level 18 Sigil of Power
+5 to Level of all Chaos Spell Skills
Gain 44% of Damage as Extra Chaos Damage
87% more Spell Damage
18% increased Curse Magnitudes
Gain 21 Mana per enemy killed
26% increased Withered Magnitude
Sanctified'''
b=M(F); line('LICH Femboy con su bastón',b)
a=M(put(F,'Weapon 1',HS)); line('LICH Femboy con Honour Spire',a,b)
x5=put(put(F,'Belt',itemtext(N,'Belt')),'Helmet',itemtext(N,'Helmet')); 
v=M(put(x5,'Weapon 1',itemtext(N,'Weapon 1'))); line('LICH variante (cinturón+Vertex+Brimstone)',v,b)
v2=M(put(x5,'Weapon 1',HS)); line('LICH variante (cinturón+Vertex+HONOUR SPIRE)',v2,b)
p=M(N); line('INFERNALIST tú con Brimstone',p)
p2=M(put(N,'Weapon 1',HS)); line('INFERNALIST tú con Honour Spire',p2,p)
