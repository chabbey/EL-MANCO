import sys;sys.path.insert(0,'/home/claude/mp')
from mp.build import from_pob_xml
from mp import dano
b=from_pob_xml(open(sys.argv[1]).read())
r=dano.dps(b,b.grupo_principal)
cond={}
out,R=dano.golpe(b,b.grupo_principal,cond)
cond['low_life']=dano.vida_reservada_pct(b,R.st)>=65 or b.config.get('conditionLowLife')=='true'; cond['_grupo']=b.grupo_principal; cond['_sk'],_,cond['_tipos']=dano.nivel_skill(b,b.grupo_principal,R); cond['_genericos']=True
ef,en,us=dano.buffs_activos(b,excluir=b.grupo_principal)
for k,v in ef.items(): R.st[k]+=v
m=dano.escalar(b,out,R,cond)
print('dps',round(r['dps']),'medio',round(r['medio']),'vel',round(r['velocidad'],3),'mult',r.get('mult_dps'),'low_life',cond['low_life'])
for s,o in out.items():
    print(s,'nivel',o['nivel'],'dm',o['dm'],'final',{t:[round(x,1) for x in v] for t,v in o['final'].items() if v[1]})
    print(' gen',o['_gen'],'tipo',o['_tipo'],'more',round(o['_more'],3),'tmore',o['_tmore'],'res',o['_res'],'taken',o['_taken'],'crit',round(o['crit'],2),'mult',o['mult_crit'])
    print(' golpe',{t:[round(x) for x in v] for t,v in o['golpe'].items() if v[1]})
