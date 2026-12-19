import sys; sys.path.insert(0,'.')
from exp import *
exec(open('/home/claude/study/dedalo_enc/run6.py').read().split("run('nv92 base'")[0])
NEU='+1 to Accuracy Rating'
def C2(x):
    x=body(vtx(x,rune='Greater Storm Rune',rl='+18% to Lightning Resistance'),2)
    return sub_in_item(x,OFF,'Rune: Greater Mind Rune','Rune: Greater Storm Rune')
run('C2 Vertex+Storm, pecho 2 Glacial, Sunsplinter Storm',C2(B))
# amuleto: valor de cada linea actual (quitandola)
for l in ['+36 to maximum Energy Shield','+135 to maximum Life','+121 to maximum Mana','+3 to Level of all Spell Skills','+30% to Fire Resistance','19% of Damage taken Recouped as Life','+10 to Dexterity']:
    run('AMU quita '+l,sub_in_item(B,AMU,l,NEU))
for l in ['+150 to maximum Life','8% increased maximum Life','+150 to maximum Mana','10% increased maximum Mana','30% increased Cast Speed','40% increased Critical Hit Chance for Spells','50% increased Spell Damage','15% increased Curse Magnitudes','+25 to Intelligence','+36 to maximum Energy Shield\n+1 to Accuracy Rating']:
    run('AMU ES -> '+l.split(chr(10))[0],sub_in_item(B,AMU,'+36 to maximum Energy Shield',l))
for i,lines in [(R1,['+27% to Cold Resistance','Adds 13 to 19 Cold damage to Attacks','38% increased Lightning Damage','+200 to maximum Mana','+25% to Chaos Resistance','{desecrated}3% increased Skill Speed','{crafted}+35% to Cold Resistance']),(R2,['+8% to Chaos Resistance','26% increased Fire Damage','+204 to maximum Mana','+29 to Strength','+23% to Cold Resistance','+20% to Chaos Resistance','{crafted}7% increased maximum Mana'])]:
    for l in lines: run(f'R{1 if i==R1 else 2} quita '+l,sub_in_item(B,i,l,NEU))
for l in ['+120 to maximum Life','+200 to maximum Mana','20% increased Cast Speed','40% increased Spell Damage','25% increased Critical Hit Chance for Spells','30% increased Cold Damage','30% increased Elemental Damage','8% increased maximum Mana']:
    run('R1 ataques -> '+l,sub_in_item(B,R1,'Adds 13 to 19 Cold damage to Attacks',l))
