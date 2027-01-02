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
    s=solve(V,base,req,0,et,mode='max',extra=[(rar,100-RAR0,np.inf)])
    if s is None: print('R|%s imposible'%tag); continue
    show(s,tag)
