import sys; sys.path.insert(0,'/home/claude/study/dedalo_enc')
from exp import *
exec(open('/home/claude/study/dedalo_enc/run7.py').read().split("run('C2")[0])
x=C2(B); a=sub_in_item(x,AMU,'+3 to Level of all Spell Skills','+4 to Level of all Spell Skills')
run('C2 + amuleto +4',a)
RN='Rune: Hedgewitch Assandra&apos;s Rune of Wisdom'
L=sub_in_item(sub_in_item(a,WAND,RN,'Rune: Legacy of Cursecarver'),WAND,SPELL1,'{enchant}{rune}+3 to Level of all Curse Skills')
run('C2 + amuleto +4 + Legacy',L)
run('solo amuleto +4 + Legacy (sin Vertex)',sub_in_item(sub_in_item(sub_in_item(B,AMU,'+3 to Level of all Spell Skills','+4 to Level of all Spell Skills'),WAND,RN,'Rune: Legacy of Cursecarver'),WAND,SPELL1,'{enchant}{rune}+3 to Level of all Curse Skills'))
