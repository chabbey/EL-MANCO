from ctx import *
import opt
from opt import *
E0=opt.E; base=E0['__base_nopad']; bp=E0['__base_pad']
req={k:base[k] for k in('ReqStr','ReqDex','ReqInt')}
print('R|base sin pad: res %.0f/%.0f/%.0f Str %.0f/%.0f Dex %.0f/%.0f Int %.0f/%.0f spirit %.0f'%(base['FireResistTotal'],base['ColdResistTotal'],base['LightningResistTotal'],base['Str'],req['ReqStr'],base['Dex'],req['ReqDex'],base['Int'],req['ReqInt'],base['SpiritUnreserved']),flush=True)
V=build_vars(0.0); print('R|variables (base x mod x tier):',len(V),flush=True)
TD,TE=22.21e6,43876
def show(sel,tag):
    its=items_of(sel); it={k:(il if isinstance(il,str) else item(b,il,ls,q=20 if k in('Helmet','Gloves') else None)) for k,(b,il,ls,_) in its.items()}
    o=ev(it,False); pd=bp['DPS']+sum(v['dps'] for v in sel); pe=bp['TotalEHP']+sum(v['ehp'] for v in sel)
    print('R|%s coste %d | prev DPS %.2fM EHP %d | MOTOR DPS %.2fM EHP %d spirit %s res %.0f/%.0f/%.0f Str %.0f Dex %.0f Int %.0f'%(tag,sum(v['cost'] for v in sel),pd/1e6,pe,o['DPS']/1e6,o['TotalEHP'],o['SpiritUnreserved'],min(o['FireResistTotal'],999),o['ColdResistTotal'],o['LightningResistTotal'],o['Str'],o['Dex'],o['Int']),flush=True)
    for k,(b,il,ls,vs) in its.items():
        print('R|   %s [%s] %s'%(k,b,' ; '.join(('%s%s'%(('(%s) '%v['cname']) if v.get('cname') else 'T%d '%v['tier'],' / '.join(v['lines']))) for v in vs)),flush=True)
    return o,pd,pe
s=solve(V,base,req,0,0,mode='max'); o,pd,pe=show(s,'PERFECCION (max DPS)')
json.dump([{k:v for k,v in x.items()} for x in s],open('sol_max.json','w'))
dt,et=TD-bp['DPS'],TE-bp['TotalEHP']
for it_ in range(4):
    s=solve(V,base,req,dt,et,mode='cost')
    if s is None: print('R|sin solucion para el objetivo'); break
    o,pd,pe=show(s,'MIN COSTE iter%d'%it_)
    if o['DPS']>=TD and o['TotalEHP']>=TE: print('R|OBJETIVO CUMPLIDO'); json.dump(s,open('sol_min.json','w')); break
    kd=(o['DPS']-bp['DPS'])/max(1,pd-bp['DPS']); ke=(o['TotalEHP']-bp['TotalEHP'])/max(1,pe-bp['TotalEHP'])
    if o['DPS']<TD: dt=dt/max(kd,0.3)*1.02
    if o['TotalEHP']<TE: et=et/max(ke,0.3)*1.02
