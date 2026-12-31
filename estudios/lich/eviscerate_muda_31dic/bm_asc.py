exec(open('/home/claude/study/fem/sl4.py').read().split("SK=re.findall")[0])
X=open('/home/claude/study/muda/m.xml').read()
LICH=['17788','23710','26085','28431','33141','33570','36696','51142','58751']
spec=re.search(r'<Spec [^>]*>',X).group(0)
nodes=re.search(r'nodes="([^"]*)"',spec).group(1).split(',')
base=[n for n in nodes if n not in LICH]
def mk(asc_nodes,cls='2',iid='Witch2'):
    s=spec.replace(re.search(r'nodes="[^"]*"',spec).group(0),'nodes="%s"'%','.join(base+asc_nodes))
    s=s.replace('ascendClassId="3"','ascendClassId="%s"'%cls).replace('ascendancyInternalId="Witch3"','ascendancyInternalId="%s"'%iid)
    return X.replace(spec,s,1)
b=runx(X)
def L(lab,d): print('R|%-52s DPS %7.2fM (%+6.1f%%) EHP %6d spirit %4s'%(lab,d['dc']/1e6,(d['dc']/b['dc']-1)*100,d['TotalEHP'],d['SpiritUnreserved']),flush=True)
L('BASE Lich muda',b)
L('Lich sin nodos de ascendencia (test)',runx(mk(['23710'],'3','Witch3')))
S0=['59822','8415']
V={'Blood Barbs':['62388','26282'],'Crimson':['3165','56162','50192','31223'],'Whispers':['30071','27667'],'Sanguine':['59342','23416','48551','52703'],'Sunder':['30117','26383']}
L('BM solo Sanguimancy',runx(mk(S0)))
import itertools
for combo in [('Crimson','Whispers','Blood Barbs'),('Crimson','Whispers','Sunder'),('Sanguine','Whispers','Blood Barbs'),('Crimson','Sanguine'),('Crimson','Blood Barbs','Sunder')]:
    L('BM '+'+'.join(combo),runx(mk(S0+sum((V[c] for c in combo),[]))))
