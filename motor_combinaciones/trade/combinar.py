import sys,json,re,itertools,time; sys.path.insert(0,'/home/claude/el-manco-repo/motor_combinaciones')
from ctx_mp import *
exec(open('/home/claude/mp/trade/candidatos.py').read())
def txt(n,b,imp,ex,q=None): return item(b,imp,ex,q=q)
def S(lines):
    s=dict(rar=0,fire=0,cold=0,light=0,str=0,dex=0,int=0,es=0)
    for l in lines:
        m=re.match(r'([\d.]+)% increased Rarity',l)
        if m: s['rar']+=float(m.group(1))
        for k,w in (('fire','Fire'),('cold','Cold'),('light','Lightning')):
            m=re.match(r'\+(\d+)%% to %s Resistance'%w,l)
            if m: s[k]+=int(m.group(1))
        m=re.match(r'\+(\d+)% to all Elemental Resistances',l)
        if m:
            for k in ('fire','cold','light'): s[k]+=int(m.group(1))
        for k,w in (('str','Strength'),('dex','Dexterity'),('int','Intelligence')):
            m=re.match(r'\+(\d+) to %s$'%w,l)
            if m: s[k]+=int(m.group(1))
        if 'Energy Shield' in l: s['es']=1
    return s
BARE2={k:v for k,v in BARE.items() if k!='Amulet'}
base=ev(BARE2,False)
need=dict(rar=100-base['Rarity'],fire=75-base['FireResistTotal'],cold=75-base['ColdResistTotal'],light=75-base['LightningResistTotal'],str=base['ReqStr']-base['Str'],dex=base['ReqDex']-base['Dex'],int=base['ReqInt']-base['Int'])
print('faltan',need,flush=True)
cand=[]
for (r1,r2) in itertools.combinations(R,2):
  for h in H:
    for g in G:
      for b_ in B:
        tot={k:0 for k in need}
        for it in (r1,r2,h,g,b_):
            s=S(it[2]+it[3])
            for k in tot: tot[k]+=s[k]
        ok=all(tot[k]>=need[k] for k in need)
        if ok: cand.append((r1,r2,h,g,b_,tot))
print('combinaciones que cumplen (aprox. por texto):',len(cand),flush=True)
# medir en el motor (todas si son pocas, si no muestra)
res=[]; t=time.time()
import random; random.seed(1)
muestra=cand if len(cand)<=400 else random.sample(cand,400)
for r1,r2,h,g,b_,tot in muestra:
    its={'Ring 1':txt(*r1[:4]),'Ring 2':txt(*r2[:4]),'Helmet':txt(*h[:4],q=20),'Gloves':txt(*g[:4],q=20),'Belt':txt(*b_[:4])}
    o=ev(its,False)
    if o['Rarity']>=100 and min(o['FireResistTotal'],o['ColdResistTotal'],o['LightningResistTotal'])>=75 and o['Str']>=o['ReqStr'] and o['Dex']>=o['ReqDex'] and o['Int']>=o['ReqInt'] and o['SpiritUnreserved']>=0:
        res.append((o['DPS'],o['TotalEHP'],o['Rarity'],[x[0] for x in (r1,r2,h,g,b_)],[x[4] for x in (r1,r2,h,g,b_)],{k:o[k] for k in ('FireResistTotal','ColdResistTotal','LightningResistTotal','ChaosResistTotal','Str','Dex','Int','Life','EnergyShield')}))
print('válidas en el motor',len(res),'en %.0fs'%(time.time()-t),flush=True)
json.dump(res,open('/home/claude/mp/trade/resultado_combos.json','w'),ensure_ascii=False)
for key,lab in ((lambda r:-r[0],'MAX DAÑO'),(lambda r:-r[1],'MAX EHP'),(lambda r:-(r[0]/1e6+r[1]/2000),'EQUILIBRIO')):
    print('==',lab)
    for r in sorted(res,key=key)[:3]: print('%.2fM EHP %d rar %d | %s | %s | %s'%(r[0]/1e6,r[1],r[2],' + '.join(r[3]),', '.join(r[4]),r[5]))
