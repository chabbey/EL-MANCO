exec(open('/home/claude/study/fem/m28.py').read())
RUN={'astrid':'Can have 1 additional Crafted Modifier','assandra':'+1 to Level of all Spell Skills','jiquani':'+1 to Level of all Curse Skills'}
PRE=['+5 to Level of all Chaos Spell Skills','Gain 41% of Damage as Extra Chaos Damage','72% more Spell Damage']
SUF={'cm':'16% increased Curse Magnitudes','wm':'25% increased Withered Magnitude','mk':'Gain 23 Mana per enemy killed'}
ALLOY=['43% increased Cast Speed','Gain 14% of Elemental Damage as Extra Cold Damage']
def staff(sufs,runes,alloy):
    imp=['{rune}'+RUN[r] for r in runes]
    mods=PRE+[SUF[s] for s in sufs]+(ALLOY if alloy else [])
    return 'Rarity: RARE\nHonour Spire\nChiming Staff\nQuality: 20\nItem Level: 82\nLevelReq: 0\nImplicits: %d\n%s'%(len(imp),'\n'.join(imp+mods))
b=M(F); line('Femboy con SU bastón',b)
res={}
def t(lab,sufs,runes,alloy):
    a=M(put(F,'Weapon 1',staff(sufs,runes,alloy))); res[lab]=a['dc']; line(lab,a,b); return a
A1=t('A sin Alloy · Assandra+Jiquani',['cm','wm','mk'],['assandra','jiquani'],False)
A2=t('A sin Alloy · Assandra+Astrid(vacía)',['cm','wm','mk'],['assandra','astrid'],False)
for r2 in ['assandra','jiquani']:
    B=t('B quita Mana/kill · Astrid+'+r2,['cm','wm'],['astrid',r2],True)
    C=t('C quita Withered · Astrid+'+r2,['cm','mk'],['astrid',r2],True)
    D=t('D quita CurseMag · Astrid+'+r2,['wm','mk'],['astrid',r2],True)
    ev=(B['dc']+C['dc']+D['dc'])/3
    print('R| ESPERADO (B+C+D)/3 con Astrid+%s: %.2fM  (%+.1f%% vs A Assandra+Jiquani)'%(r2,ev/1e6,(ev/A1['dc']-1)*100))
