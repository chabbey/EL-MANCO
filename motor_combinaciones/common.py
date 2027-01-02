import re,json,sys
sys.path.insert(0,'/home/claude/study/motor')
from pool import *
ILVL=82
NUM=re.compile(r'\((-?[\d.]+)-(-?[\d.]+)\)')
def fill(lines,r=0.0):
    def f(m):
        a,b=float(m.group(1)),float(m.group(2)); v=a+(b-a)*r
        return ('%d'%round(v)) if ('.' not in m.group(1)+m.group(2)) else ('%.2f'%v).rstrip('0').rstrip('.')
    out=[]
    for l in lines:
        for s in l.split('\n'): out.append(NUM.sub(f,s))
    return out
def firstnum(lines):
    for l in lines:
        m=re.search(r'-?\d+(?:\.\d+)?',l)
        if m: return abs(float(m.group(0)))
    return 1.0
EL=('Fire','Cold','Lightning')
def stats(lines):
    s=dict(fire=0,cold=0,lightning=0,chaos=0,str=0,dex=0,int=0,rar=0,spirit=0)
    for l in lines:
        m=re.match(r'\+?(-?\d+)% to (.*) Resistances?$',l)
        if m:
            v=int(m.group(1)); t=m.group(2)
            if 'all Elemental' in t:
                for e in EL: s[e.lower()]+=v
            else:
                for e in EL+('Chaos',):
                    if e in t: s[e.lower()]+=v
        m=re.match(r'\+(\d+) to (.*)$',l)
        if m and ('Strength' in m.group(2) or 'Dexterity' in m.group(2) or 'Intelligence' in m.group(2) or 'all Attributes' in m.group(2)):
            v=int(m.group(1)); t=m.group(2)
            if 'all Attributes' in t: t='Strength Dexterity Intelligence'
            for k,w in (('str','Strength'),('dex','Dexterity'),('int','Intelligence')):
                if w in t: s[k]+=v
        m2=re.match(r'\+(\d+) to Spirit$',l)
        if m2: s['spirit']+=int(m2.group(1))
        if 'increased Rarity of Items found' in l: s['rar']+=int(re.search(r'\d+',l).group(0))
    return s
M=parse_mods('ModItem.lua'); ESS=ess_mods()
SLOTS={'Ring':'ring.lua','Belt':'belt.lua','Helmet':'helmet.lua','Gloves':'gloves.lua','Amulet':'amulet.lua'}
def cand_bases(slot):
    B=[b for b in parse_bases(SLOTS[slot]) if not b['unique'] and not b['name'].startswith(('Runeforged','Runemastered','Veridical','Corona','Enriched'))]
    if slot in('Helmet','Gloves'):
        best={}
        for b in B:
            if b['req']<65 or not b['armour']: continue
            tot=sum(int(v) for k,v in re.findall(r'(Armour|Evasion|EnergyShield) = (\d+)',b['armour']))
            cls=tuple(sorted(k for k in re.findall(r'(Armour|Evasion|EnergyShield) =',b['armour'])))
            if cls not in best or tot>best[cls][0]: best[cls]=(tot,b)
        B=[v[1] for v in best.values()]
    return B
def pool_for(slot,base):
    bt=set(base['tags']); P={}
    for mid,m in M.items():
        if m['level']>ILVL or weight(m,bt)<=0 or m['type'] not in('Prefix','Suffix'): continue
        P.setdefault((m['group'],m['type']),[]).append(m)
    for k in P: P[k].sort(key=lambda m:-m['level'])   # T1 primero
    C={}
    key=slot
    for name,mid in ESS.get(key,[]):
        m=M.get(mid)
        if m: C[(name,mid)]=m
    if slot=='Ring': C[('Swift Alloy','AlloyAttackSpeedRing1')]=M['AlloyAttackSpeedRing1']
    return P,C
