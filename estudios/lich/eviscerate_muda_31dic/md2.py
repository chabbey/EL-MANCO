exec(open('/home/claude/study/fem/sl4.py').read().split("SK=re.findall")[0])
X=open('/home/claude/study/muda/m.xml').read()
SK=re.findall(r'<Skill [^>]*>.*?</Skill>',X,re.S)
b=runx(X)
def L(lab,d): print('R|%-46s DPS %7.2fM (%+6.1f%%) EHP %6d spirit %4s'%(lab,d['dc']/1e6,(d['dc']/b['dc']-1)*100,d['TotalEHP'],d['SpiritUnreserved']))
L('BASE',b)
for gi,g in enumerate(SK,1):
    gems=re.findall(r'<Gem [^>]*/>',g)
    if not gems: continue
    first=re.search(r'nameSpec="([^"]*)"',gems[0]).group(1)
    L('SIN GRUPO %d %s'%(gi,first),runx(X.replace(g,g.replace('enabled="true"','enabled="false"',1),1)))
    for gm in gems[1:]:
        n=re.search(r'nameSpec="([^"]*)"',gm).group(1).replace('&apos;',"'")
        L('   g%d sin %s'%(gi,n),runx(X.replace(g,g.replace(gm,''),1)))
