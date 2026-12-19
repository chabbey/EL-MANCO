import sys,re; sys.path.insert(0,'/home/claude/study/dedalo_enc')
from exp import *
N=open('/home/claude/study/now15/now15.xml').read()
wid=[a for a,n in re.findall(r'<Slot itemId="(\d+)"[^>]*name="([^"]+)"',N) if n=='Weapon 1'][0]
def rs(lines):
    return '\n'.join(['Rarity: UNIQUE',"Runeseeker's Call",'Runemastered Runic Fork','Item Level: 86','Quality: 0','LevelReq: 65','Implicits: 1','Grants Skill: Level 20 The Stars Answer','Only Runes can be Socketed in this item','100% increased effect of Socketed Runes','46% increased Mana Regeneration Rate']+lines)
NOMAD=['Gain 14% of Damage as Extra Damage of all Elements','120% increased Spell Damage','+2 to Level of all Spell Skills','+6 to Level of all Curse Skills','112% increased Critical Hit Chance for Spells']
run('v10 actual (Attuned Wand)',N)
run('v10 + solo +6 maldiciones en la varita actual',sub_in_item(N,int(wid),'+4 to Level of all Cold Spell Skills','+4 to Level of all Cold Spell Skills\n+6 to Level of all Curse Skills'))
run('Runeseeker Call como Nomad',set_item(N,int(wid),rs(NOMAD)))
run('Runeseeker Call sin Legacy (+6 mald)',set_item(N,int(wid),rs([l for l in NOMAD if 'Curse' not in l])))
run('Runeseeker Call Nomad + bonded 100% crit dmg',set_item(N,int(wid),rs(NOMAD+['100% increased Critical Damage Bonus'])))
