exec(open('/home/claude/study/pob2712/swap.py').read().split('b=m(U)')[0])
U=open('/home/claude/study/pob2712/p2912b.xml').read()
def it(base,mods,q=0,imp=[]): return 'Rarity: RARE\nPrueba\n%s\nQuality: %d\nItem Level: 82\nLevelReq: 0\nImplicits: %d\n%s'%(base,q,len(imp),'\n'.join(imp+mods))
C={
 '#0 2d Chiming 68+28 more +5c':it('Chiming Staff',['+5 to Level of all Chaos Spell Skills','+31 to Intelligence','28% more Spell Damage','68% more Spell Damage'],0,['+1 to Level of all Spell Skills','+1 to Level of all Curse Skills']),
 '#3 3d Sanct 71+25 +5c':it('Sanctified Staff',['47% increased Critical Spell Damage Bonus','+5 to Level of all Chaos Spell Skills','25% more Spell Damage','71% more Spell Damage'],8,['50% increased Spell Damage','+1 to Level of all Spell Skills']),
 '#5 4d Sanct 72+34 +5c':it('Sanctified Staff',['+5 to Level of all Chaos Spell Skills','32% increased Exposure Effect','34% more Spell Damage','72% more Spell Damage']),
 '#18 10d Chiming 67+31 45CS':it('Chiming Staff',['+5 to Level of all Chaos Spell Skills','31% more Spell Damage','Gain 13% of Elemental Damage as Extra Cold Damage','67% more Spell Damage','45% increased Cast Speed'],20),
 '#20 30d Chiming 63+22 +6c':it('Chiming Staff',['+6 to Level of all Chaos Spell Skills','+26 to Intelligence','22% more Spell Damage','63% more Spell Damage'],20,['50% increased Spell Damage','+1 to Level of all Spell Skills']),
 '#24 45d Chiming 84 X48':it('Chiming Staff',['+33 to Intelligence','+6 to Level of all Chaos Spell Skills','Gain 48% of Damage as Extra Chaos Damage','Gain 10% of Elemental Damage as Extra Cold Damage','84% more Spell Damage','34% increased Cast Speed'],0,['+1 to Level of all Spell Skills']),
 '#26 70d Rending 86 X37':it('Rending Staff',['+32 to Intelligence','+6 to Level of all Chaos Spell Skills','Gain 37% of Damage as Extra Chaos Damage','Gain 11% of Elemental Damage as Extra Cold Damage','86% more Spell Damage','35% increased Cast Speed'],0,['+1 to Level of all Spell Skills']),
 '#32 135d Rending 88 X39 CurMag':it('Rending Staff',['+6 to Level of all Chaos Spell Skills','27% increased Cast Speed','+34 to Intelligence','17% increased Curse Magnitudes','Gain 39% of Damage as Extra Chaos Damage','88% more Spell Damage']),
 '#36 170d Ashen 97 X47 45CS':it('Ashen Staff',['97% more Spell Damage','+6 to Level of all Chaos Spell Skills','Gain 47% of Damage as Extra Chaos Damage','Gain 14% of Elemental Damage as Extra Cold Damage','45% increased Cast Speed'],20,['+1 to Level of all Spell Skills']),
}
def ms(lab,x,B=[None]):
    a=m(x)
    if B[0] is None: B[0]=a['main']
    print('R|%-32s DC %.2fM (%+.1f%%) ehp %d spirit %s Str %s/%s Int %s/%s'%(lab,a['main']/1e6,(a['main']/B[0]-1)*100,a['ehp'],a['spirit'],a['str'],a['rstr'],a['int'],a['rint']),flush=True)
ms('ACTUAL Brimstone',U)
for k,v in C.items(): ms(k,put(U,'Weapon 1',v))
