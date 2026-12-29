exec(open('/home/claude/study/fem/m28.py').read())
b=M(F); line('FEMBOY tal cual',b); print('R| habilidades:',b['skills'][:12]); print('R| MS',b['EffectiveMovementSpeedMod'],'manaRegen',b['ManaRegenRecovery'],'ESrecharge',b['EnergyShieldRecharge'],'vida libre',b['LifeUnreserved'])
p=M(P); line('PABLO (PoB 29/12 15:16) mismo motor',p,b)
print('R| slots F',list(slotmap(F).keys())); print('R| slots P',list(slotmap(P).keys()))
