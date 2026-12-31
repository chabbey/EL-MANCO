exec(open('/home/claude/study/fem/sl2.py').read().split("b=run()")[0])
def runx(x):
    G.f_load(x,False)
    try: d=json.loads(G.m_all()); d['dc']=float(G.tdps())
    except Exception as e: d={'dc':0,'TotalEHP':0,'SpiritUnreserved':'err'}
    return d
SK=re.findall(r'<Skill [^>]*>.*?</Skill>',S,re.S)
b=runx(S)
def L(lab,d): print('R|%-48s DC %6.2fM (%+6.1f%%) EHP %6d spirit %4s'%(lab,d['dc']/1e6,(d['dc']/b['dc']-1)*100,d['TotalEHP'],d['SpiritUnreserved']))
for gi,g in enumerate(SK,1):
    gems=re.findall(r'<Gem [^>]*/>',g)
    if gi not in (1,2,8,11,12): continue
    for gm in gems[1:]:
        n=re.search(r'nameSpec="([^"]*)"',gm).group(1)
        L('grupo %d sin %s'%(gi,n.replace('&apos;',"'")),runx(S.replace(g,g.replace(gm,''),1)))
