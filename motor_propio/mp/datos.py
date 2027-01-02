"""Carga de datos del juego (RePoE PoE2) y árbol oficial GGG. Sin código ni tablas de PoB."""
import json,os,pickle,functools
R='/home/claude/mp/fuentes/repoe-poe2/data/'
GGG='/home/claude/mp/fuentes/poe2-skilltree-export/data.json'
CACHE='/home/claude/mp/cache'
os.makedirs(CACHE,exist_ok=True)
def _j(p): return json.load(open(R+p,encoding='utf-8'))
def cached(fn):
    @functools.wraps(fn)
    def w():
        p=os.path.join(CACHE,fn.__name__+'.pkl')
        if os.path.exists(p): return pickle.load(open(p,'rb'))
        v=fn(); pickle.dump(v,open(p,'wb')); return v
    return functools.lru_cache(None)(w)
@cached
def mods(): return _j('mods.json')
@cached
def bases(): return _j('base_items.json')
@cached
def pasivos(): return _j('passive_skill_trees/Default.json')
@cached
def skills(): return _j('skills.json')
@cached
def gemas(): return _j('skill_gems.json')
@cached
def ascendencias(): return _j('ascendancies.json')
@cached
def personajes(): return _j('characters.json')
@cached
def traducciones():
    out=[]
    base=R+'stat_translations/'
    for root,_,fs in os.walk(base):
        for f in fs:
            if f.endswith('.json'):
                try: d=json.load(open(os.path.join(root,f),encoding='utf-8'))
                except Exception: continue
                if isinstance(d,list):
                    for e in d: e['_file']=os.path.relpath(os.path.join(root,f),base); out.append(e)
    return out
@cached
def handlers(): return _j('stat_value_handlers.json')
@cached
def arbol_ggg(): return json.load(open(GGG,encoding='utf-8'))
