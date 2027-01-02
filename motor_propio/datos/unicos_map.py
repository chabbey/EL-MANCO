import json,re,collections
R='/home/claude/mp/fuentes/repoe-poe2/data/'
M=json.load(open(R+'mods.json'))
def clean(t): return re.sub(r'\[([^\]|]*\|)?([^\]]*)\]',r'\2',t)
def pat(t):
    p=re.escape(clean(t).replace('\u2014','-'))
    p=re.sub(r'\\\((-?[\d.]+)\\-(-?[\d.]+)\\\)','#',p)
    p=re.sub(r'(?<![\w#])-?\d+(?:\\\.\d+)?','#',p)
    return p
def key(line):
    l=line.replace('\u2014','-')
    l=re.sub(r'\((-?[\d.]+)-(-?[\d.]+)\)','#',l)
    l=re.sub(r'(?<![\w#])[+-]?\d+(?:\.\d+)?','#',l)
    return l.replace('+#','#')
IDX=collections.defaultdict(list)
for mid,m in M.items():
    if m['domain'] not in('item','misc') or not m.get('text'): continue
    for ln in clean(m['text']).split('\n'):
        IDX[key(ln)].append(mid)
U=json.load(open('/home/claude/mp/datos/unicos_poe2db_2027-01-02.json'))['items']
tot=ok=0; miss=collections.Counter(); out=[]
for u in U:
    rec=dict(u); rec['lineas']=[]
    for ln in u['impl']+u['expl']:
        tot+=1; k=key(ln); ids=IDX.get(k,[])
        uq=[i for i in ids if i.startswith('Unique')] or ids
        if uq: ok+=1
        else: miss[k]+=1
        rec['lineas'].append(dict(texto=ln,mods=uq[:5]))
    out.append(rec)
json.dump(out,open('/home/claude/mp/datos/unicos.json','w'),ensure_ascii=False,indent=0)
print('lineas',tot,'con stat id',ok,'%.1f%%'%(100*ok/tot)); print(miss.most_common(15))
