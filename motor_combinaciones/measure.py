from ctx import *
import os,time
OUT='/home/claude/study/motor/efectos.json'
E0=json.load(open(OUT)) if os.path.exists(OUT) else {}
def save(): json.dump(E0,open(OUT,'w'),indent=0)
t=time.time()
b=ev(BARE,pad=True); E0['__base_pad']=b
u=ev(BARE,pad=False); E0['__base_nopad']=u
E0["__muda"]=ev({},False) if False else 0
save(); print('R|base pad DPS %.2fM EHP %d | sin pad DPS %.2fM'%(b['DPS']/1e6,b['TotalEHP'],u['DPS']/1e6),flush=True)
# grupos globales: union de todos los pools, medido en Ring 1 desnudo (pad)
G_=set(); todo=[]
for s in SLOTS:
    for bs in cand_bases(s):
        P,C=pool_for(s,bs)
        for (g,ty),ms in P.items():
            loc=ms[0]['id'].startswith('Local')
            key=('L|%s|%s|%s'%(s,bs['name'],g)) if (loc and s in('Helmet','Gloves')) else ('G|'+g)
            if key not in G_: G_.add(key); todo.append((key,s,bs,ms[0]))
        for (n,mid),m in C.items():
            key='G|'+m['group']
            if key not in G_: G_.add(key); todo.append((key,s,bs,m))
print('R|a medir',len(todo),flush=True)
for key,s,bs,m in todo:
    if key in E0: continue
    L=fill(m['lines'],0.5)
    if key.startswith('G|'): it={'Ring 1':item('Iron Ring',[],L)}
    else:
        sl=s; it={sl:item(bs['name'],[],L,q=20)}; base_it={sl:item(bs['name'],[],[],q=20)}
        bk='B|%s|%s'%(s,bs['name'])
        if bk not in E0: E0[bk]=ev({**BARE,**base_it},True)
    ref=b if key.startswith('G|') else E0['B|%s|%s'%(s,bs['name'])]
    o=ev({**BARE,**it},True)
    E0[key]=dict(mod=m['id'],lines=L,unit=firstnum(L),dDPS=o['DPS']-ref['DPS'],dEHP=o['TotalEHP']-ref['TotalEHP'])
    save()
print('R|hecho en %.0fs'%(time.time()-t))
