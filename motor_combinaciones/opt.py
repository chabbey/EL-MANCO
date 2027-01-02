# Motor de combinaciones: todas las piezas x todos los mods conocidos -> MILP (equivale a probar todas) -> verificación en el motor de daño
import sys,json,re,numpy as np
sys.path.insert(0,'/home/claude/study/motor')
from common import *
from scipy.optimize import milp,LinearConstraint,Bounds
E=json.load(open('/home/claude/study/motor/efectos2.json'))
TC=[8,4,2,1]                       # coste por tier: T1,T2,T3,T4 ("de la perfección a la imperfección")
CRAFT={'Greater':3,'Perfect':6,'Swift Alloy':4}
INST=[('Ring 1','Ring'),('Ring 2','Ring'),('Helmet','Helmet'),('Gloves','Gloves'),('Belt','Belt'),('Amulet','Amulet')]
RARREQ={'Ring 1','Ring 2','Helmet','Gloves'}
def limits(impl):
    p=s=3
    if '+1 Prefix Modifier allowed' in impl: p+=1
    if '-1 Suffix Modifier allowed' in impl: s-=1
    return p,s
def build_vars(R=0.0):
    V=[]   # cada var: dict(inst,base,kind,group,type,mod,tier,cost,st,dps,ehp,lines)
    for k,e in E.items():
        if k.startswith('F|Amulet|'):
            L=[l for l in e['text'].split('\n')[5:] if l.strip()]
            V.append(dict(inst='Amulet',base=k[9:],kind='base',group=None,type=None,mod=k[9:],tier=0,cost=0,st=stats(L),dps=e['dDPS'],ehp=e['dEHP'],lines=L,lim=(0,0),fixed=e['text']))
    for inst,sl in INST:
        for b in cand_bases(sl):
            il=fill([b['implicit']],0.0) if b['implicit'] else []
            st=stats(il); d=e=0.0
            bk='B|%s|%s'%(sl,b['name'])
            if bk in E: d=E[bk]['DPS']-E['__base_pad']['DPS']; e=E[bk]['TotalEHP']-E['__base_pad']['TotalEHP']
            V.append(dict(inst=inst,base=b['name'],kind='base',group=None,type=None,mod=b['name'],tier=0,cost=0,st=st,dps=d,ehp=e,lines=il,lim=limits(b['implicit'])))
            P,C=pool_for(sl,b)
            opts=[(g,ty,ms[:4],None) for (g,ty),ms in P.items()]+[(m['group'],m['type'],[m],n) for (n,mid),m in C.items()]
            for g,ty,ms,cname in opts:
                loc=ms[0]['id'].startswith('Local') and sl in('Helmet','Gloves')
                key=('L|%s|%s|%s'%(sl,b['name'],g)) if loc else 'G|'+g
                ef=E.get(key)
                for ti,m in enumerate(ms):
                    L=fill(m['lines'],R); st=stats(L)
                    if ef: k=firstnum(L)/ef['unit'] if ef['unit'] else 0; d,e=ef['dDPS']*k,ef['dEHP']*k
                    else: d=e=0.0
                    if cname: cost=CRAFT['Swift Alloy'] if 'Alloy' in cname else CRAFT[cname.split()[0]]
                    else: cost=TC[ti]
                    useful=d>1e3 or e>5 or any(st[x] for x in st)
                    if not useful: continue
                    V.append(dict(inst=inst,base=b['name'],kind='craft' if cname else 'mod',cname=cname,group=g,type=ty,mod=m['id'],tier=ti+1,cost=cost,st=st,dps=d,ehp=e,lines=L))
    return V
def solve(V,base,req,dps_t,ehp_t,mode='cost',extra=[]):
    n=len(V); A=[];lo=[];hi=[]
    def row(f,l,h):
        r=np.zeros(n)
        for i,v in enumerate(V): r[i]=f(v)
        A.append(r);lo.append(l);hi.append(h)
    for inst,sl in INST:
        row(lambda v:1 if v['inst']==inst and v['kind']=='base' else 0,1,1)
        bases=sorted({v['base'] for v in V if v['inst']==inst})
        for b in bases:
            lim=[v['lim'] for v in V if v['inst']==inst and v['base']==b and v['kind']=='base'][0]
            bi=[v for v in V if v['inst']==inst and v['base']==b]
            big=20
            row(lambda v:(1 if v['inst']==inst and v['base']==b and v['kind']!='base' and v['type']=='Prefix' else 0) - (lim[0] if v['inst']==inst and v['base']==b and v['kind']=='base' else 0),-np.inf,0)
            row(lambda v:(1 if v['inst']==inst and v['base']==b and v['kind']!='base' and v['type']=='Suffix' else 0) - (lim[1] if v['inst']==inst and v['base']==b and v['kind']=='base' else 0),-np.inf,0)
            row(lambda v:(1 if v['inst']==inst and v['base']==b and v['kind']=='craft' else 0),0,1)
        for g in {v['group'] for v in V if v['inst']==inst and v['group']}:
            row(lambda v:1 if v['inst']==inst and v['group']==g else 0,0,1)
        if inst in RARREQ: row(lambda v:1 if v['inst']==inst and v['st']['rar']>0 else 0,1,np.inf)
    for k,tk in (('fire','FireResistTotal'),('cold','ColdResistTotal'),('lightning','LightningResistTotal')):
        row(lambda v:v['st'][k],75-base[tk],np.inf)
    for k,ak,rk in (('str','Str','ReqStr'),('dex','Dex','ReqDex'),('int','Int','ReqInt')):
        row(lambda v:v['st'][k],req[rk]-base[ak],np.inf)
    row(lambda v:v['st']['spirit'],-base['SpiritUnreserved'],np.inf)
    row(lambda v:v['ehp'],ehp_t,np.inf)
    if mode=='cost': row(lambda v:v['dps'],dps_t,np.inf); c=np.array([v['cost'] for v in V],float)+1e-9*np.array([-v['dps'] for v in V])
    else: c=-np.array([v['dps'] for v in V])/1e6
    for ex in extra: A.append(ex[0]);lo.append(ex[1]);hi.append(ex[2])
    r=milp(c,constraints=LinearConstraint(np.array(A),lo,hi),integrality=np.ones(n),bounds=Bounds(0,1),options={'time_limit':240})
    # enlace mod->base: mods solo si su base está elegida (vía límites de afijos con la base=0 -> 0 mods)
    if r.x is None: return None
    return [V[i] for i in range(n) if r.x[i]>0.5]
def items_of(sel):
    from collections import defaultdict
    out={}
    for inst,sl in INST:
        b=[v for v in sel if v['inst']==inst and v['kind']=='base'][0]
        ls=[l for v in sel if v['inst']==inst and v['kind']!='base' for l in v['lines']]
        out[inst]=(b['base'],b['lines'] if not b.get('fixed') else b['fixed'],ls,[v for v in sel if v['inst']==inst and v['kind']!='base'])
    return out
