import sys,re; sys.path.insert(0,'/home/claude/study/plus25'); sys.path.insert(0,'/home/claude/study/dedalo_enc')
from sess import *
S=Sess()
U=open('/home/claude/study/pob2712/p.xml').read()
def slots(x):
    aid=re.search(r'activeItemSet="(\d+)"',x).group(1)
    act=re.search(r'<ItemSet id="%s"[^>]*>(.*?)</ItemSet>'%aid,x,re.S).group(1)
    return {s:i for i,s in re.findall(r'<Slot itemId="(\d+)"[^>]*name="([^"]+)"',act)}
def itext(x,i): return re.search(r'<Item id="%s"[^>]*>(.*?)</Item>'%i,x,re.S).group(1)
def put(x,slot,text):
    su=slots(x); i=su.get(slot,'0'); nid=str(900+len(re.findall('<Item id',x)))
    x=x.replace('</Items>','<Item id="%s">\n%s\n</Item>\n</Items>'%(nid,text.strip()),1)
    aid=re.search(r'activeItemSet="(\d+)"',x).group(1)
    m=re.search(r'<ItemSet id="%s"[^>]*>(.*?)</ItemSet>'%aid,x,re.S)
    blk=re.sub(r'<Slot itemId="\d+"([^>]*name="%s")'%re.escape(slot),'<Slot itemId="%s"\\1'%nid,m.group(1),count=1)
    return x[:m.start(1)]+blk+x[m.end(1):]
def nm(t): l=[a.strip() for a in t.strip().split('\n') if a.strip()]; return l[1]
def m(x):
    S.load(x); a=S.calc('Dark Consequences'); return a
b=m(U); B=b['main']
print('R|BASE %.2fM ehp %d spirit %s str %s/%s'%(B/1e6,b['ehp'],b['spirit'],b['str'],b['rstr']),flush=True)
for f in ['drstr.xml','witchc.xml']:
    D=open('/home/claude/study/pob2712/'+f).read(); sd=slots(D)
    tests=[]
    for s in ['Weapon 1','Helmet','Body Armour','Gloves','Boots','Amulet','Ring 1','Ring 2','Belt']:
        if sd.get(s,'0')!='0': tests.append(([(s,itext(D,sd[s]))],s))
    if sd.get('Weapon 2','0')!='0': tests.append(([('Weapon 1',itext(D,sd['Weapon 1'])),('Weapon 2',itext(D,sd['Weapon 2']))],'Weapon1+2'))
    for s in ['Ring 1','Ring 2']: tests.append(([('Ring 2' if s=='Ring 1' else 'Ring 1',itext(D,sd[s]))],s+'->otro'))
    for pairs,lab in tests:
        x=U
        try:
            for s,t in pairs: x=put(x,s,t)
            a=m(x)
            print('R|%s %-14s %-28s DC %.2fM (%+.1f%%) ehp %d spirit %s str %s/%s res %s/%s/%s/%s'%(f[:6],lab,nm(pairs[-1][1]),a['main']/1e6,(a['main']/B-1)*100,a['ehp'],a['spirit'],a['str'],a['rstr'],a['fr'],a['cr'],a['lr'],a['xr']),flush=True)
        except Exception as e: print('R|ERR',lab,e)
