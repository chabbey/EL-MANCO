exec(open('/home/claude/study/fem/sl2.py').read().split("b=run()")[0])
b=run()
def L(lab,d): print('R|%-48s DC %6.2fM (%+6.1f%%) EHP %6d spirit %4s'%(lab,d['dc']/1e6,(d['dc']/b['dc']-1)*100,d['TotalEHP'],d['SpiritUnreserved']))
groups={1:['Demon Form','Cooldown Recovery II'],2:['Pyromantic Pact','Fire Mastery',"Dialla's Desire"],8:['Frost Bomb','Cooldown Recovery II','Efficiency II','Magnified Area II','Potent Exposure','Lifetap'],11:['Elemental Weakness','Spell Cascade',"Doedre's Undoing",'Imminent Doom','Zenith II','Lifetap'],12:['Blasphemy','Temporal Chains','Magnified Area II','Slow Potency','Ritualistic Curse','Heightened Curse']}
for g,gems in groups.items():
    for j,n in enumerate(gems,1):
        if j==1 and g in (2,8,11,12): continue
        L('grupo %d sin %s'%(g,n),run(lambda g=g,j=j:G.gemoff(g,j)))
