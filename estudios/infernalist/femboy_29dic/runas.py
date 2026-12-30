exec(open('/home/claude/study/fem/alloy.py').read().split("b=M(F)")[0])
RUN['iron']='60% increased Spell Damage'
b=M(F)
base=M(put(F,'Weapon 1',staff(['cm','wm','mk'],['assandra','jiquani'],False)))
import itertools
for rs in [['assandra','jiquani'],['assandra','iron'],['jiquani','iron'],['iron','iron'],['assandra'],['iron']]:
    a=M(put(F,'Weapon 1',staff(['cm','wm','mk'],rs,False))); line('Honour Spire sin Alloy · '+'+'.join(rs),a,base)
