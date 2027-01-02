"""Texto de objeto/nodo -> {stat_id: valor}. Inverso de las traducciones del juego."""
import re,collections
from . import datos
MK=re.compile(r'\[([^\]|]*\|)?([^\]]*)\]')
def limpio(s): return MK.sub(r'\2',s)
NUM=r'([+-]?\d+(?:\.\d+)?)'
def _inv(v,hs):
    for h in reversed(hs or []):
        if h=='negate': v=-v
        elif h=='negate_and_double': v=-v/2
        elif h=='double': v=v/2
        elif h in('divide_by_one_hundred','divide_by_one_hundred_and_negate'): v=v*100*(-1 if 'negate' in h else 1)
        elif h=='divide_by_ten_0dp': v=v*10
        elif h=='divide_by_two_0dp': v=v*2
        elif h=='divide_by_three': v=v*3
        elif h=='divide_by_four': v=v*4
        elif h=='divide_by_five': v=v*5
        elif h=='divide_by_six': v=v*6
        elif h=='divide_by_twelve': v=v*12
        elif h=='divide_by_fifteen_0dp': v=v*15
        elif h=='divide_by_twenty_then_double_0dp': v=v*10
        elif h=='divide_by_fifty': v=v*50
        elif h=='divide_by_one_thousand': v=v*1000
        elif h=='milliseconds_to_seconds' or h.startswith('milliseconds_to_seconds'): v=v*1000
        elif h=='deciseconds_to_seconds': v=v*10
        elif h=='per_minute_to_per_second' or h.startswith('per_minute_to_per_second'): v=v*60
        elif h=='times_twenty': v=v/20
        elif h=='multiplicative_damage_modifier': v=v-100
        elif h=='60%_of_value': v=v/0.6
        elif h=='30%_of_value': v=v/0.3
        elif h=='multiply_by_four': v=v/4
        elif h=='plus_two_hundred': v=v-200
        elif h=='old_leech_percent' or h=='old_leech_permyriad': v=v*(5 if 'percent' in h else 500)
        elif h=='canonical_stat' or h=='canonical_line' or h=='reminderstring': pass
        else: pass
    return v
PRIO=['stat_descriptions.json','advanced_mod_stat_descriptions.json','passive_skill_stat_descriptions.json','gem_stat_descriptions.json','skill_stat_descriptions.json','active_skill_gem_stat_descriptions.json','meta_gem_stat_descriptions.json','utility_flask_buff_stat_descriptions.json','passive_skill_aura_stat_descriptions.json']
BAD=('atlas','map_','monster','sanctum','heist','expedition','sentinel','leaguestone','chest','primordial','endgame_map','tablet','character_panel')
def canon(s):
    s=re.sub(r'[+-]?\d+(?:\.\d+)?','#',s)
    return s.replace('+#','#')
class Traductor:
    def __init__(self,idioma='English'):
        self.tab={}
        for e in datos.traducciones():
            f=e['_file']
            if any(b in f.split('/')[-1] for b in BAD): continue
            pr=PRIO.index(f) if f in PRIO else (50 if f.startswith('specific_skill') else 20)
            for t in (e.get(idioma) or []):
                s=limpio(t['string'])
                if '\n' in s: continue
                order=[int(x) for x in re.findall(r'\{(\d+)\}',s)]
                parts=re.split(r'\{\d+\}',s)
                rx=re.compile('^'+NUM.join(re.escape(p) for p in parts)+'$')
                key=canon(re.sub(r'\{\d+\}','#',s))
                self.tab.setdefault(key,[]).append((pr,rx,order,e['ids'],t['format'],t['index_handlers'],t['condition'],f))
        for k in self.tab: self.tab[k].sort(key=lambda x:x[0])
    def linea(self,l,local=None):
        """local: True para armas/armaduras con stats locales, False para joyería/globales, None sin preferencia"""
        l=limpio(l).strip()
        cands=self.tab.get(canon(l),[])
        res=[]
        for pr,rx,order,ids,fmts,hs,cond,f in cands:
            m=rx.match(l)
            if not m: continue
            vals={}; okc=True
            for gi,i in enumerate(order): vals[i]=float(m.group(gi+1))
            for i,c in enumerate(cond):
                if i in vals:
                    iv=_inv(vals[i],hs[i] if i<len(hs) else [])
                    if c.get('min') is not None and iv<c['min']: okc=False
                    if c.get('max') is not None and iv>c['max']: okc=False
                    if c.get('negated') and c.get('min') is not None and c.get('max') is not None and c['min']<=iv<=c['max']: okc=False
            if not okc: continue
            out={ids[i]:_inv(v,hs[i] if i<len(hs) else []) for i,v in vals.items() if i<len(ids)}
            if not vals and ids: out={ids[0]:1}
            res.append((out,f))
        if not res: return None
        if local is not None:
            pref=[r for r in res if any(k.startswith('local_') for k in r[0])==local]
            if pref: return pref[0]
        return res[0]
