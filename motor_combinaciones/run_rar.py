# Pablo 02-01-2027: equipo real tras ventas; piezas libres anillos/casco/guantes/cinturón (amuleto = su Bloodstone); rarity total ≥ 100
import sys,json; sys.path.insert(0,'/home/claude/el-manco-repo/motor_combinaciones')
from ctx_mp import *
import numpy as np, opt
opt.E=json.load(open('/home/claude/el-manco-repo/motor_combinaciones/efectos_mp_actual.json'))
opt.E['__base_pad']=ev(BARE,True); base=ev(BARE,False); opt.E['__base_nopad']=base
opt.INST=[x for x in opt.INST if x[0]!='Amulet']   # el amuleto es el Bloodstone de Pablo (va en la base)
BARE={k:v for k,v in BARE.items() if k!='Amulet'}
opt.E['__base_pad']=ev(BARE,True); base=ev(BARE,False); opt.E['__base_nopad']=base
from opt import build_vars,solve,items_of
req={k:base[k] for k in('ReqStr','ReqDex','ReqInt')}
V=build_vars(0.0)
RAR0=ev({})['Rarity']
print('R|base: res %.0f/%.0f/%.0f, Str %d/%d Dex %d/%d Int %d/%d, spirit %d, rarity actual %s, vars %d'%(base['FireResistTotal'],base['ColdResistTotal'],base['LightningResistTotal'],base['Str'],req['ReqStr'],base['Dex'],req['ReqDex'],base['Int'],req['ReqInt'],base['SpiritUnreserved'],RAR0,len(V)),flush=True)
# Pale Sovereign's Demand: Greater Aegis cuenta los objetos con un mod de Energy Shield (Doom ya cuenta 1).
# Medido en el motor: 1 objeto más → +1309 EHP (+100 ES); 5 más (6 en total) → +904 EHP (70% más ES de la pechera). Attack/Speed: 0 (ya activas o sin valor medible).
import re as _re
AFI=json.load(open('/home/claude/el-manco-repo/motor_combinaciones/afinidad_marginal.json')) if False else None
MARG=[1309,0,0,0,904]
Z0={k:0 for k in V[0]['st']}
inst_es={}
for i,v in enumerate(V):
    if v['kind']!='base' and any('Energy Shield' in l for l in v['lines']): inst_es.setdefault(v['inst'],[]).append(i)
ys=[]
for inst in inst_es:
    V.append(dict(inst='__y',base='',kind='aux',group=None,type=None,mod='y_'+inst,tier=0,cost=0,st=dict(Z0),dps=0,ehp=0,lines=[])); ys.append((len(V)-1,inst))
zs=[]
for k,m in enumerate(MARG):
    V.append(dict(inst='__z',base='',kind='aux',group=None,type=None,mod='z%d'%(k+1),tier=0,cost=0,st=dict(Z0),dps=0,ehp=m,lines=[])); zs.append(len(V)-1)
n=len(V); EXTRA=[]
for yi,inst in ys:
    r=np.zeros(n); r[yi]=1
    for i in inst_es[inst]: r[i]-=1
    EXTRA.append((r,-np.inf,0))
r=np.zeros(n)
for yi,_ in ys: r[yi]=1
for zi in zs: r[zi]-=1
EXTRA.append((r,0,0))
for a,b_ in zip(zs,zs[1:]):
    r=np.zeros(n); r[a]=-1; r[b_]=1; EXTRA.append((r,-np.inf,0))
rar=np.array([v['st']['rar'] for v in V],float)
def show(sel,tag):
    its=items_of(sel); it={k:(il if isinstance(il,str) else item(b,il,ls,q=20 if k in('Helmet','Gloves') else None)) for k,(b,il,ls,_) in its.items()}
    o=ev(it,False)
    print('R|%s | MOTOR DPS %.2fM EHP %d rarity %s spirit %s res %.0f/%.0f/%.0f/%.0f Str %d Dex %d Int %d'%(tag,o['DPS']/1e6,o['TotalEHP'],o['Rarity'],o['SpiritUnreserved'],o['FireResistTotal'],o['ColdResistTotal'],o['LightningResistTotal'],o['ChaosResistTotal'],o['Str'],o['Dex'],o['Int']),flush=True)
    for k,(b,il,ls,vs) in its.items():
        print('R|   %s [%s] %s'%(k,b,' ; '.join(('%s%s'%(('(%s) '%v['cname']) if v.get('cname') else 'T%d '%v['tier'],' / '.join(v['lines']))) for v in vs)),flush=True)
    json.dump({k:v for k,v in it.items()},open('sol_rar_%s.json'%tag.split()[0],'w'),indent=1)
    return o
bp=opt.E['__base_pad']
for EH,tag in ((-1e9,'MAXDPS'),(20000,'EHP20k'),(25000,'EHP25k'),(30000,'EHP30k')):
    et=(EH-bp['TotalEHP']) if EH>0 else -1e9
    s=solve(V,base,req,0,et,mode='max',extra=[(rar,100-RAR0,np.inf)]+EXTRA)
    if s is None: print('R|%s imposible'%tag); continue
    show(s,tag)
