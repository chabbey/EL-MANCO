import sys; sys.path.insert(0,'.')
from exp import *
B=BASE
RN='Rune: Hedgewitch Assandra&apos;s Rune of Wisdom'
def rune(x,name,line):
    x=sub_in_item(x,WAND,RN,'Rune: '+name); return sub_in_item(x,WAND,SPELL1,'{enchant}{rune}'+line)
run('W0 actual Hedgewitch +1 hechizos',B)
run('W1 Jiquani +1 maldiciones',rune(B,"Jiquani's Soul Core of Malediction",'+1 to Level of all Curse Skills'))
A=rune(B,'Legacy of Cursecarver','+3 to Level of all Curse Skills')
run('A Legacy +3 maldiciones',A)
x=sub_in_item(A,WAND,'{crafted}45% more Spell Damage','{crafted}45% more Spell Damage\n+3 to Level of all Curse Skills\n+2 to Level of all Spell Skills')
run('B +6 maldiciones +2 hechizos',x)
run('W2 +20% Curse Magnitudes en varita',sub_in_item(B,WAND,'{crafted}45% more Spell Damage','{crafted}45% more Spell Damage\n20% increased Curse Magnitudes'))
