import sys;sys.path.insert(0,'/home/claude/mp')
from mp.build import from_pob_xml
from mp import dano
b=from_pob_xml(open(sys.argv[1]).read()); b.config['_redondeo']='pob'
if len(sys.argv)>2: b.config['_maldiciones']=sys.argv[2].split(',')
r=dano.dps_hechizo(b,b.grupo_principal)
g=b.gemas[b.grupo_principal]
act=[x for x in g['gemas'] if x['on'] and not dano.datos.skills().get(dano.gemas.indice().get(x['nombre'],[''])[0],{}).get('is_support')]
main=act[min(len(act),g.get('activa',1))-1]; main['nivel']+=r['sp']['lv']
h=dano.hechizo(b,b.grupo_principal)
print('nivel',h['nivel'],'dps',round(r['dps']),'media',round(r['media']),'vel',round(r['vel'],4),'inc_cs',r['inc_cs'])
print('final',{t:[round(x,1) for x in v] for t,v in h['final'].items() if v[1]})
print('inc',{t:round(1+h['inc'][t]/100,3) for t in h['inc'] if h['final'][t][1]},'more',round(h['more'],4),'x sp',r['sp']['more'])
print('efm',{t:round(h['efm'][t],4) for t in h['efm'] if h['final'][t][1]},'red',dano.RED_EN,'maldic',dano.MALDICIONES_USADAS,'pen',h['pen'])
print('crit',round(h['crit'],2),'mult',h['mult_crit'])
