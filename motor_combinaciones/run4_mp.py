import sys; sys.path.insert(0,'/home/claude/el-manco-repo/motor_combinaciones')
from ctx_mp import *
import json as _j, opt
opt.E=_j.load(open('/home/claude/el-manco-repo/motor_combinaciones/efectos_mp.json'))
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

for EH,tag in ((0,'PERFECCION sin exigir EHP'),(43876,'MAX DPS con EHP>=43876')):
    ke=1.84 if EH else 1
    for k in range(4):
        et=(EH-bp['TotalEHP'])/ke*1.01 if EH else -1e9
        s=solve(V,base,req,0,et,mode='max')
        if s is None: print('R|imposible'); break
        o,pd,pe=show(s,'%s (it%d)'%(tag,k)); json.dump(s,open('solmp_%d.json'%EH,'w'))
        if not EH: break
        ke=(o['TotalEHP']-bp['TotalEHP'])/max(1,pe-bp['TotalEHP'])
        if o['TotalEHP']>=EH and o['TotalEHP']<EH*1.04: break
