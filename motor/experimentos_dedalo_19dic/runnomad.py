import sys,re; sys.path.insert(0,'/home/claude/study/dedalo_enc')
from exp import *
N=open('/home/claude/study/now15/now15.xml').read()
slot={n:int(a) for a,n in re.findall(r'<Slot itemId="(\d+)"[^>]*name="([^"]+)"',N) if a!='0'}
def it(rar,name,base,lines,imp=[],rune=None):
    h=['Rarity: '+rar,name,base,'Item Level: 82','Quality: 20','LevelReq: 65']
    im=list(imp)+(['{enchant}{rune}'+r for r in (rune or [])])
    return '\n'.join(h+['Implicits: %d'%len(im)]+im+lines)
NOMAD={
 'Ring 1':it('RARE','Sorrow Turn','Breach Ring',['47% increased Spell Damage','+171 to maximum Mana','+42% to Fire Resistance','28% increased Cast Speed','23% increased Critical Hit Chance for Spells'],['+20% to Maximum Quality']),
 'Ring 2':it('RARE','Grim Twirl','Mnemonic Ring',['+211 to maximum Mana','+35% to Lightning Resistance','+21% to Chaos Resistance','20% increased Cast Speed','34% increased Chaos Damage'],['7% increased maximum Mana']),
 'Weapon 2':it('RARE','Miracle Wish','Tasalian Focus',['96% increased Energy Shield','+154 to maximum Mana','57% increased Critical Hit Chance for Spells','27% increased Critical Spell Damage Bonus','+85 to maximum Energy Shield'],[],['20% increased Armour, Evasion and Energy Shield','+50 to maximum Mana']),
 'Amulet':it('RARE','Armageddon Heart','Gold Amulet',['57% increased Spell Damage','19% increased Rarity of Items found','33% increased Cast Speed','39% increased Critical Hit Chance','+4 to Level of all Spell Skills','+20% to Maximum Quality'],['20% increased Rarity of Items found']),
 'Body Armour':it('RARE','Glyph Veil','Vile Robe',['106% increased Energy Shield','+45% to Fire Resistance','+42% to Cold Resistance','+40% to Lightning Resistance','+95 to maximum Energy Shield','+51 to Spirit'],[],['60% increased Armour, Evasion and Energy Shield']),
 'Gloves':it('RARE','Vengeance Vise','Sirenscale Gloves',['96% increased Energy Shield','32% increased Critical Hit Chance','+124 to maximum Mana','+60 to maximum Energy Shield'],[],['+80 to maximum Mana','40% increased Life Cost Efficiency']),
 'Boots':it('RARE','Phoenix Stride','Sandsworn Sandals',['35% increased Movement Speed','98% increased Energy Shield','+123 to maximum Mana','+15% to Cold and Chaos Resistances','+27% to Chaos Resistance'],[],['+80 to maximum Mana','+35% to Cold Resistance']),
 'Helmet':it('UNIQUE','The Vertex','Tribal Mask',['Has no Attribute Requirements','140% increased Evasion and Energy Shield','26% increased Critical Hit Chance','+15% to Chaos Resistance'],[],['+50 to maximum Mana','15% increased Cost Efficiency']),
}
run('v10 actual',N)
for s,t in NOMAD.items():
    if s in slot: run('Nomad '+s,set_item(N,slot[s],t))
