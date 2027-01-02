import sys,json,collections,traceback
sys.path.insert(0,'/home/claude/mp')
from mp.build import from_pob_xml
from mp.calc import calcular
OR=json.load(open(sys.argv[1] if len(sys.argv)>1 else '/home/claude/mp/oraculo/oraculo_sin_skills.json'))
K=['Str','Dex','Int','Life','Mana','EnergyShield','Evasion','Armour','Spirit','FireResistTotal','ColdResistTotal','LightningResistTotal','ChaosResistTotal']
ok=collections.Counter(); tot=collections.Counter(); err=collections.defaultdict(list); fallos=0
for f,o in OR.items():
    try:
        b=from_pob_xml(open(f,encoding='utf-8',errors='ignore').read()); b.config['_phylactery']='pob'; b.config['_skills']=('no' if 'sin_skills' in sys.argv[1:2][0] else 'si') if len(sys.argv)>1 else 'no'
        O,_=calcular(b)
    except Exception as e:
        fallos+=1; continue
    for k in K:
        if k not in o: continue
        tot[k]+=1; p=o[k]; m=O.get(k,0)
        if abs(m-p)<=max(1,abs(p)*0.01): ok[k]+=1
        else: err[k].append((f.replace('/home/claude/study/',''),m,p))
print('builds',len(OR),'fallos',fallos)
for k in K: print('%-22s %3d/%3d = %5.1f%%'%(k,ok[k],tot[k],100*ok[k]/max(1,tot[k])), err[k][:2])
