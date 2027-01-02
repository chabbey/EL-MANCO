import re,json
D='/home/claude/skilltest/engine/v0.28.0p/src/Data/'
ILVL=82
def parse_mods(fn):
    M={}
    for ln in open(D+fn,encoding='utf-8'):
        m=re.match(r'\s*\["([^"]+)"\] = \{ type = "(\w+)", affix = "[^"]*", (.*?)statOrder',ln)
        if not m: continue
        mid,typ,rest=m.groups()
        lines=re.findall(r'"((?:[^"\\]|\\.)*)"',rest)
        g=lambda k:re.search(k+r' = ([^,]+),',ln)
        lvl=int(re.search(r'level = (\d+)',ln).group(1))
        grp=re.search(r'group = "([^"]*)"',ln).group(1)
        wk=re.findall(r'"([^"]+)"',re.search(r'weightKey = \{([^}]*)\}',ln).group(1))
        wv=[int(x) for x in re.findall(r'-?\d+',re.search(r'weightVal = \{([^}]*)\}',ln).group(1))]
        tags=re.findall(r'"([^"]+)"',re.search(r'modTags = \{([^}]*)\}',ln).group(1))
        M[mid]=dict(id=mid,type=typ,lines=[l.replace('\\n','\n') for l in lines],level=lvl,group=grp,wk=wk,wv=wv,tags=tags)
    return M
def weight(mod,btags):
    for k,v in zip(mod['wk'],mod['wv']):
        if k in btags: return v
    return 0
def parse_bases(fn):
    B=[]
    txt=open(D+'Bases/'+fn,encoding='utf-8').read()
    for blk in re.findall(r'itemBases\["[^"]+"\] = \{(.*?)\n\}',txt,re.S):
        n=re.search(r'name = "([^"]+)"',blk).group(1)
        tags=re.findall(r'(\w+) = true',re.search(r'tags = \{([^}]*)\}',blk).group(1))
        imp=re.search(r'implicit = "([^"]*)"',blk); lv=re.search(r'req = \{[^}]*level = (\d+)',blk)
        arm={k:int(v) for k,v in re.findall(r'(Armour|Evasion|EnergyShield)Base(?:Min|Max)? = (\d+)',blk)} if 'armour' in blk else {}
        arm2=re.search(r'armour = \{([^}]*)\}',blk)
        B.append(dict(name=n,tags=tags,implicit=imp.group(1).replace('\\n','\n') if imp else '',req=int(lv.group(1)) if lv else 1,armour=arm2.group(1).strip() if arm2 else '',unique='Unique' in blk or 'not_for_sale' in tags))
    return B
def ess_mods():
    txt=open(D+'Essence.lua',encoding='utf-8').read(); out={}
    for name,mods in re.findall(r'name = "((?:Greater|Perfect) Essence[^"]*)".*?mods = \{(.*?)\}, \},',txt):
        for slot,mid in re.findall(r'\["([^"]+)"\] = "([^"]+)"',mods): out.setdefault(slot,[]).append((name,mid))
    return out
if __name__=='__main__':
    M=parse_mods('ModItem.lua'); print(len(M))
    for f in ('ring.lua','belt.lua','helmet.lua','gloves.lua'):
        B=[b for b in parse_bases(f) if not b['unique']]; print(f,len(B),[ (b['name'],b['req'],b['armour'][:60]) for b in B][-6:])
    E=ess_mods(); print({k:len(v) for k,v in E.items() if k in('Ring','Belt','Helmet','Gloves')})
