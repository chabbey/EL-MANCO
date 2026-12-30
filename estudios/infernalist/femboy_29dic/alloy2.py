exec(open('/home/claude/study/fem/alloy.py').read().split("b=M(F)")[0])
b=M(F)
def t(lab,sufs,runes,alloy):
    a=M(put(F,'Weapon 1',staff(sufs,runes,alloy))); line(lab,a,b); return a
t('sin runas',['cm','wm','mk'],[],False)
t('solo assandra',['cm','wm','mk'],['assandra'],False)
t('solo jiquani',['cm','wm','mk'],['jiquani'],False)
t('jiquani+astrid',['cm','wm','mk'],['jiquani','astrid'],False)
t('B con astrid+jiquani, orden jiquani primero',['cm','wm'],['jiquani','astrid'],True)
print('R| texto:',staff(['cm','wm'],['astrid','jiquani'],True).replace('\n',' | '))
print('R| su bastón:',itemtext(F,'Weapon 1')[:900].replace('\n',' | '))
