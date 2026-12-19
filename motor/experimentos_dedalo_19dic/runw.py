import sys; sys.path.insert(0,'/home/claude/study/dedalo_enc')
from exp import *
N=open('/home/claude/study/now14/now14.xml').read()
def wand(lines, rune=None):
    h=['Rarity: RARE','Test Wand','Siphoning Wand','Item Level: 81','Quality: 0','LevelReq: 50']
    imp=['Grants Skill: Level 18 Power Siphon']
    if rune: h+=['Sockets: S','Rune: '+rune[0]]; imp=['{enchant}{rune}'+rune[1]]+imp
    return '\n'.join(h+['Implicits: %d'%len(imp)]+imp+lines)
run('Sorrow Cry (vendida)',N)
run('Siphoning Wand vacia',set_item(N,14,wand([])))
run('+4 frio',set_item(N,14,wand(['+4 to Level of all Cold Spell Skills'])))
run('+4 frio +23% cast',set_item(N,14,wand(['+4 to Level of all Cold Spell Skills','23% increased Cast Speed'])))
run('+4 frio +23% cast +49% crit',set_item(N,14,wand(['+4 to Level of all Cold Spell Skills','23% increased Cast Speed','49% increased Critical Hit Chance for Spells'])))
run('+4 frio +cast +crit + runa +1',set_item(N,14,wand(['+4 to Level of all Cold Spell Skills','23% increased Cast Speed','49% increased Critical Hit Chance for Spells'],("Hedgewitch Assandra&apos;s Rune of Wisdom","+1 to Level of all Spell Skills"))))
run('+3 frio',set_item(N,14,wand(['+3 to Level of all Cold Spell Skills'])))
