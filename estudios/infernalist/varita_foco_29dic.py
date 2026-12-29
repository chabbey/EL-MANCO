exec(open('/home/claude/study/pob2712/swap.py').read().split('b=m(U)')[0])
U=open('/home/claude/study/pob2712/p2912b.xml').read()
def it(base,mods,q=20): return 'Rarity: RARE\nPrueba\n%s\nQuality: %d\nItem Level: 82\nLevelReq: 0\nImplicits: 0\n%s'%(base,q,'\n'.join(mods))
W30=it('Withered Wand',['+27 to Intelligence','Gain 23% of Damage as Extra Lightning Damage','+5 to Level of all Chaos Spell Skills','5% increased Cost Efficiency','41% more Spell Damage'],0)
W29=it('Dueling Wand',['Gain 20% of Damage as Extra Fire Damage','38% more Spell Damage','+5 to Level of all Chaos Spell Skills','51% increased Exposure Effect'],0)
W5e=it('Withered Wand',['Gain 27% of Damage as Extra Cold Damage','33% more Spell Damage','+4 to Level of all Chaos Spell Skills','+26 to Intelligence'],0)
WTOP=it('Withered Wand',['Gain 30% of Damage as Extra Chaos Damage','46% more Spell Damage','+5 to Level of all Chaos Spell Skills','+2 to Level of all Spell Skills','30% increased Cast Speed'],0)
FOC=it('Tasalian Focus',['+83 to maximum Energy Shield','20% more Spell Damage','93% increased Energy Shield','+1 to Level of all Spell Skills','31% increased Cast Speed'])
SHI=it('Effigial Tower Shield',['+80 to maximum Energy Shield','90% increased Energy Shield','+40% to Fire Resistance','+40% to Lightning Resistance','+80 to maximum Life'])
D=open('/home/claude/study/pob2712/drstr.xml').read(); sd=slots(D)
def ms(lab,x,B=[None]):
    a=m(x)
    if B[0] is None: B[0]=a['main']
    print('R|%-40s DC %.2fM (%+.0f%%) ehp %d es %s res %s/%s/%s/%s spirit %s'%(lab,a['main']/1e6,(a['main']/B[0]-1)*100,a['ehp'],a['es'],a['fr'],a['cr'],a['lr'],a['xr'],a['spirit']),flush=True)
ms('ACTUAL bastón Brimstone',U)
for lab,w,o in [('varita 30div (41% more,+5) + foco',W30,FOC),('varita 29div (38%,+5) + foco',W29,FOC),('varita 5exa (33%,+4) + foco',W5e,FOC),('varita teórica tope + foco',WTOP,FOC),('varita 30div + escudo ES/res',W30,SHI)]:
    ms(lab,put(put(U,'Weapon 1',w),'Weapon 2',o))
ms('DrStr varita+foco',put(put(U,'Weapon 1',itext(D,sd['Weapon 1'])),'Weapon 2',itext(D,sd['Weapon 2'])))
