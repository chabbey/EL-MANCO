exec(open('t.py').read().split("B=M(U)")[0])
B=M(U)
A='Bonded: Archon recovery period expires 30% faster'; SP='+1 to Level of all Spell Skills'; CU='+1 to Level of all Curse Skills'
C={
'G0 35d Rending':('Rending Staff',['41% increased Critical Spell Damage Bonus','+18 to Intelligence','Gain 46% of Damage as Extra Chaos Damage','Gain 20% of Elemental Damage as Extra Cold Damage','86% more Spell Damage','48% increased Cast Speed'],[SP,A]),
'G1 51d Rending CORR':('Rending Staff',['86% more Spell Damage','27% increased Withered Magnitude','Gain 45% of Damage as Extra Chaos Damage','Gain 16% of Elemental Damage as Extra Cold Damage','39% increased Cast Speed'],['60% increased Spell Damage',SP,CU]),
'G2 55d Roaring':('Roaring Staff',['48% increased Cast Speed','Gain 47% of Damage as Extra Chaos Damage','90% more Spell Damage'],[SP,CU,A]),
'H0 30d Roaring':('Roaring Staff',['+26 to Intelligence','47% increased Cast Speed','Gain 45% of Damage as Extra Chaos Damage','74% more Spell Damage'],[SP,CU,A]),
'I0 18d Roaring':('Roaring Staff',['19% increased Curse Magnitudes','Gain 42% of Damage as Extra Chaos Damage','Gain 16% of Elemental Damage as Extra Cold Damage','73% more Spell Damage','46% increased Cast Speed'],[SP,A]),
'I1 25d Pyrophyte':('Pyrophyte Staff',['Gain 54% of Damage as Extra Chaos Damage','71% more Spell Damage','24% increased Curse Magnitudes','36% increased Cast Speed'],[SP,'Bonded: 25% increased Chaos Damage',A]),
'I3 80d Sanctified (+6)':('Sanctified Staff',['+6 to Level of all Chaos Spell Skills','29% increased Curse Magnitudes','Gain 44% of Damage as Extra Chaos Damage','Gain 13% of Elemental Damage as Extra Cold Damage','82% more Spell Damage','55% increased Cast Speed'],[SP,A]),
}
for k,(b,l,r) in C.items():
    l=l if any('Chaos Spell Skills' in x for x in l) else ['+5 to Level of all Chaos Spell Skills']+l
    r1=M(set_item(U,'14',st(b,l,r))); line='%-24s %.2fM (%+.1f%%)'%(k,r1['main']/1e6,(r1['main']/B['main']-1)*100)
    if CU not in r:
        r2=M(set_item(U,'14',st(b,l,[x for x in r if x!=A][:1]+[CU]+[x for x in r if x not in (A,SP)][:0]+([x for x in r if x not in (SP,)][:1] if False else []))))
        line+='  | con runa +1 Curse: %.2fM (%+.1f%%)'%(r2['main']/1e6,(r2['main']/B['main']-1)*100)
    print(line,'| mana',r1['mana'],'int',r1['int'],'/',r1['rint'],flush=True)
