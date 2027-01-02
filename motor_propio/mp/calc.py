import math
"""Cálculo propio. v0: atributos, vida, maná, ES, evasión, armour, spirit, resistencias."""
import re,json,math,collections
from . import datos
from .traductor import Traductor
_TR=None
def tr():
    global _TR
    if _TR is None: _TR=Traductor()
    return _TR
DEF=json.load(open('/home/claude/mp/datos/personaje_defecto.json'))['stats']
LOCAL_SLOTS=('Weapon','Helmet','Body Armour','Gloves','Boots','Offhand')
def es_local(slot): return slot.startswith(LOCAL_SLOTS) and 'Jewel' not in slot
RANGE=re.compile(r'\{range:([\d.]+)\}')
def resolver(l):
    """devuelve (texto, flags) con rangos resueltos"""
    flags=set(re.findall(r'\{(\w+)(?::[^}]*)?\}',l))
    r=RANGE.search(l); x=float(r.group(1)) if r else 0.5
    t=re.sub(r'\{[^}]*\}','',l)
    def f(m):
        a,b=float(m.group(1)),float(m.group(2)); v=a+(b-a)*x
        return str(int(round(v))) if '.' not in m.group(1)+m.group(2) else ('%.2f'%v)
    t=re.sub(r'\((-?[\d.]+)-(-?[\d.]+)\)',f,t)
    t=t.strip()
    return t,flags
class Res:
    def __init__(s): s.st=collections.Counter(); s.no=[]; s.src=collections.defaultdict(list); s.afinidades=[]
    def add(s,d,src):
        for k,v in d.items(): s.st[k]+=v; s.src[k].append((src,v))
_BASE_CACHE={}
def base_de(nombre):
    if nombre in _BASE_CACHE: return _BASE_CACHE[nombre]
    r=None; mejor=''
    for k,v in datos.bases().items():
        if v.get('release_state')=='unreleased': continue
        n=v.get('name') or ''
        if n==nombre: r=v; break
        # objetos mágicos: el nombre lleva prefijo/sufijo («Aqua Trapper Hood of the Polar Bear») → la base más larga contenida
        if n and len(n)>len(mejor) and re.search(r'(^|\s)'+re.escape(n)+r'($|\s)',nombre): mejor=n; r=v
    _BASE_CACHE[nombre]=r; return r
CHARM=json.load(open('/home/claude/mp/datos/charms.json'))['buff']
AFI=json.load(open('/home/claude/mp/datos/afinidades_poe2db_2027-01-02.json'))['afinidades']
AFI={a['nombre']:a for a in AFI}
TAGMAP={'Energy Shield':'energy_shield'}
CATAL={'Flesh':('life',),'Neural':('mana',),'Carapace':('defences','armour','evasion','energy_shield'),"Uul-Netol's":('physical',),"Xoph's":('fire',),"Tul's":('cold',),"Esh's":('lightning',),"Chayula's":('chaos',),'Reaver':('attack',),'Sibilant':('caster',),'Skittering':('speed',),'Adaptive':('attribute',),'Necrotic':('minion',)}  # poe2db Catalysts 2027-01-02
def magnitudes(it):
    pre=suf=res=0.0
    for l in it.lines:
        t,_=resolver(l)
        m=re.match(r'(\d+)% increased Effect of Prefixes',t); pre+=float(m.group(1)) if m else 0
        m=re.match(r'(\d+)% increased Effect of Suffixes',t); suf+=float(m.group(1)) if m else 0
        m=re.match(r'(\d+)% increased Explicit Resistance Modifier magnitudes',t); res+=float(m.group(1)) if m else 0
    return pre,suf,res
def escalar(t,f):
    return re.sub(r'(?<![\d.])(\d+(?:\.\d+)?)',lambda m:str(int(math.floor(float(m.group(1))*f+1e-9))) if '.' not in m.group(1) else '%.2f'%(float(m.group(1))*f),t)
def item_tags(it):
    """Tags de los mods del objeto: los {tags:…} del export de PoB; si una línea no los trae (texto copiado del juego o
    piezas del optimizador), se deducen del texto [aprox.: Energy Shield→energy_shield; Attack/añadido de arma/niveles melee→attack; Speed→speed]"""
    tg=set()
    arma=it.slot.startswith('Weapon')
    for l in it.lines:
        ms=re.findall(r'\{tags:([^}]*)\}',l)
        for m in ms: tg.update(m.split(','))
        if ms or l.startswith('{enchant}') or '{rune}' in l: continue
        t=re.sub(r'\{[^}]*\}','',l)
        if 'Energy Shield' in t: tg.add('energy_shield')
        if re.search(r'Attack|Level of all Melee Skills',t) or (arma and re.search(r'^Adds \d+ to \d+ \w+ [Dd]amage$',t)): tg.add('attack')
        if re.search(r'(Attack|Movement|Cast|Skill) Speed',t): tg.add('speed')
    return tg
_KW={}
def legado(nombre,it):
    if not _KW:
        import json as _j; _KW.update(_j.load(open('/home/claude/mp/fuentes/repoe-poe2/data/keywords.json')))
    kw=_KW.get('LegacyOf'+nombre)
    if not kw: return {}
    txt=re.sub(r'\[(?:[^\]|]*\|)?([^\]]*)\]',r'\1',kw['definition'])
    m=re.search(r'which grants (.+?)(?:, and makes.*)?\.$',txt)
    if not m: return {}
    todos=[re.sub(r'\{[^}]*\}','',l).strip() for l in it.lines if re.sub(r'\{[^}]*\}','',l).strip().startswith('Legacy of ')]
    dup=len(todos)-len(set(todos))   # duplicados en total: el efecto sube para TODOS los legados (PoB: Diamond 75→104 con un Jade duplicado)
    ef=0
    for l in it.lines:
        mm=re.search(r"All Mage's Legacies have (\d+)% increased effect per duplicate",resolver(l)[0])
        if mm: ef=int(mm.group(1))*max(0,dup)
    out=collections.Counter()
    for parte in re.split(r' and (?=[+\d])',m.group(1)):
        t_=escalar(parte,1+ef/100) if ef else parte
        r=tr().linea(t_,local=False)
        if r:
            for k,v in r[0].items(): out[k]+=v
    return out
def item_stats(it,R,efecto=0,extra=None):
    if it.slot.startswith('Charm'):
        bn=[k for k in CHARM if k in it.base or k in it.name]
        if bn:
            for l in CHARM[bn[0]]:
                r=tr().linea(l,local=False)
                if r: R.add(r[0],'charm '+bn[0])
    loc=es_local(it.slot)
    if loc and (base_de(it.base) or {}).get('item_class') == 'Quiver': loc=False  # carcaj: sus mods son globales
    L=collections.Counter()
    pre,suf,resm=magnitudes(it)
    for idx,l in enumerate(it.lines):
        t,fl=resolver(l)
        if re.match(r'\d+% increased (Effect of (Prefixes|Suffixes)|Explicit Resistance Modifier magnitudes)',t): continue
        expl=idx>=it.implicits and not ({'enchant','rune','implicit'}&fl)
        f=1.0
        # «increased Effect of Prefixes/Suffixes», «Explicit Resistance Modifier magnitudes»: solo se recalcula si la línea trae su rango
        # ({range:…}, texto de PoB); un texto sin rango ya es el valor final mostrado (PoB no lo vuelve a escalar; observado en Dedalo Belt 42)
        rng='{range:' in l
        if expl and rng and 'prefix' in fl and pre: f*=1+pre/100
        if expl and rng and 'suffix' in fl and suf: f*=1+suf/100
        if expl and rng and resm and 'Resistance' in t: f*=1+resm/100
        if efecto: f*=1+efecto/100
        if it.catq and it.catalyst and not ({'enchant','rune'}&fl):  # PoB aplica el catalizador también a implícitos con el tag (observado)
            ct=CATAL.get(it.catalyst.replace('Refined ','').replace(' Catalyst',''),())
            tl=set(sum([m.split(',') for m in re.findall(r'\{tags:([^}]*)\}',l)],[]))
            if not tl:   # texto sin {tags:} (juego/optimizador): se deducen del texto [aprox.]
                if re.search(r'Attack|Level of all Melee',t): tl.add('attack')
                for k_,w_ in (('fire','Fire'),('cold','Cold'),('lightning','Lightning'),('chaos','Chaos'),('physical','Physical')):
                    if re.search(w_+r' [Dd]amage',t): tl.add(k_)
                if 'Life' in t: tl.add('life')
                if 'Mana' in t: tl.add('mana')
                if re.search(r'Energy Shield|Evasion|Armour',t): tl.add('defences')
                if re.search(r'Speed',t): tl.add('speed')
                if re.search(r'Strength|Dexterity|Intelligence|Attributes',t): tl.add('attribute')
            if tl & set(ct): f*=1+it.catq/100
        if f!=1.0: t=escalar(t,f)
        m=re.match(r'Allocates (.+)$',t)
        if m:
            P=datos.pasivos()['passives']
            hit=[p for p in P.values() if p['name']==m.group(1) and not p.get('ascendancy')]
            if hit: R.add(hit[0]['stats'],'megalomaniac %s'%m.group(1)); continue
        m=re.match(r'Grants ((?:Lesser|Moderate|Greater) \w+ Affinity)$',t)
        if m and m.group(1) in AFI: R.afinidades.append(AFI[m.group(1)]); continue
        if t.startswith('Bonded:'): R.no.append(('bonded',it.slot,t)); continue
        m=re.match(r'Legacy of (\w+)$',t)
        if m:   # Mageblood: «Mage's Legacy» (definición en keywords.json del juego), × efecto por duplicado
            for st_,v_ in legado(m.group(1),it).items(): R.add({st_:v_},'legacy '+m.group(1))
            continue
        r=tr().linea(t,local=loc)
        if r and loc and not it.slot.startswith('Weapon') and any(k.startswith('local_') and not re.search(r'(energy_shield|evasion|armour|physical_damage_reduction|spirit|block|ward)',k) for k in r[0]):
            r=tr().linea(t,local=False) or r
        if not r: R.no.append(('sin_traduccion',it.slot,t)); continue
        for k,v in r[0].items():
            if loc and k.startswith('local_'): L[k]+=v
            else: R.add({k:v},it.slot)
    # defensas locales
    b=base_de(it.base) if loc else None; out={}
    if b and loc and b['item_class'] not in('One Hand Sword','Two Hand Sword'):
        p=b['properties']; q=it.quality
        inc_all=L['local_armour_and_evasion_and_energy_shield_+%']
        for nm,key,fl,inc in (('energy_shield','energy_shield',['local_energy_shield','local_base_energy_shield'],['local_energy_shield_+%','local_armour_and_energy_shield_+%','local_evasion_and_energy_shield_+%']),
                              ('evasion','evasion',['local_evasion_rating','local_base_evasion_rating'],['local_evasion_rating_+%','local_armour_and_evasion_+%','local_evasion_and_energy_shield_+%']),
                              ('armour','armour',['local_base_physical_damage_reduction_rating','local_physical_damage_reduction_rating'],['local_physical_damage_reduction_rating_+%','local_armour_and_evasion_+%','local_armour_and_energy_shield_+%'])):
            base=(p.get(key) or {}).get('min') or 0
            if not base: continue
            flat=sum(L[f] for f in fl); pct=sum(L[i] for i in inc)+inc_all+(extra or {}).get(nm,0)
            out[nm]=round((base+flat)*(1+pct/100)*(1+q/100))
    bb=base_de(it.base) if loc else None
    if bb and ((bb.get('properties') or {}).get('ward') or {}).get('min'):
        # Runic Ward de la base (datos del juego) + plano local, × increased local × calidad
        wb=bb['properties']['ward']['min']+L['local_ward']+L['local_base_ward']
        out['ward']=round(wb*(1+(L['local_ward_+%']+L['local_armour_and_ward_+%']+L['local_evasion_and_ward_+%']+L['local_energy_shield_and_ward_+%'])/100)*(1+it.quality/100))
    if bb and (bb.get('properties') or {}).get('block'):
        # bloqueo del escudo: base + adicional local, × increased local (PoB redondea hacia abajo: 26×1.3→33)
        out['block']=(bb['properties']['block']+L['local_additional_block_chance_%'])*(1+L['local_block_chance_+%']/100)
    bs=base_de(it.base) if it.slot.startswith('Weapon') else None
    basesp=100 if (bs and bs.get('item_class')=='Sceptre') else 0   # poe2db Sceptres: Spirit 100 (2027-01-02)
    if L['local_spirit'] or basesp: out['spirit']=round((basesp+L['local_spirit'])*(1+L['local_spirit_+%']/100))
    return out,L
def conectados(b):
    t=datos.arbol_ggg(); N=t['nodes']
    alloc=set(str(n) for n in b.nodos)
    if any('without being connected' in ' '.join(it.lines) for it in b.joyas.values()): return set(b.nodos)
    ci=[i for i,c in enumerate(t['classes']) if c['name']==b.clase]
    starts=[k for k,v in N.items() if v.get('classStartIndex') and ci and ci[0] in v['classStartIndex']]
    starts+=[k for k,v in N.items() if v.get('isAscendancyStart')]
    seen=set(); st=[x for x in starts]
    adj=lambda k:[str(x) for x in N.get(k,{}).get('out',[])+N.get(k,{}).get('in',[])]
    while st:
        k=st.pop()
        if k in seen: continue
        seen.add(k)
        for j in adj(k):
            if j in alloc and j not in seen: st.append(j)
    return set(int(x) for x in seen if x in alloc)
def arbol_stats(b,R):
    P=datos.pasivos()['passives']
    ok=conectados(b)
    R.desconectados=[n for n in b.nodos if n not in ok]
    cl=[c for c in datos.arbol_ggg()['classes'] if c['name']==b.clase]
    OVR=cl[0].get('overridePairs',{}) if cl else {}
    SO=datos.arbol_ggg()['skillOverrides']
    # «X% increased effect of Small Passive Skills» (Titan: Hulking Form): se aplica a los nodos pequeños y se redondea hacia abajo (PoB: 25→37)
    ef_peq=sum((P.get(str(n)) or {}).get('stats',{}).get('small_passives_effect_+%',0) for n in b.nodos)
    Tn=datos.arbol_ggg()['nodes']
    # «X% increased Effect of Notable/Small Passive Skills in Radius» (joyas): aumenta los stats de esos nodos, redondeo hacia abajo (PoB: 15×1.21→18)
    ef_radio=collections.Counter()
    for nj,it in b.joyas.items():
        if nj not in b.nodos: continue
        efj={'Notable':0,'Small':0}
        for l in it.lines:
            m=re.match(r'(\d+)% increased Effect of (Notable|Small) Passive Skills in Radius',resolver(l)[0])
            if m: efj[m.group(2)]+=int(m.group(1))
        if not any(efj.values()): continue
        nota,peq=nodos_en_radio(b,nj,RADIO.get(it.radio or 'Small',800))
        for x in nota: ef_radio[int(x)]+=efj['Notable']
        for x in peq: ef_radio[int(x)]+=efj['Small']
    def es_peq(n):
        t=Tn.get(str(n),{})
        return not (t.get('isNotable') or t.get('isKeystone') or t.get('ascendancyId') or t.get('isJewelSocket') or t.get('isMastery') or t.get('isFree') or t.get('isGenericAttribute' if PEQ_SIN_ATRIB else '_'))
    for n in b.nodos:
        if b.config.get("_conectividad")=="si" and n not in ok: continue
        if str(n) in OVR:
            o=SO.get(str(OVR[str(n)]))
            if o:
                for l in o.get('stats',[]):
                    r=tr().linea(l,local=False)
                    if r: R.add(r[0],'nodo %s'%o['name'])
                    else: R.no.append(('override',o['name'],l))
                continue
        p=P.get(str(n))
        if not p: R.no.append(('nodo_desconocido',n,'')); continue
        if p.get('variants'):
            v=b.variantes.get(n)
            if v is None and p['variants']==[26297,14927,57022]: v=57022
            if v is not None and str(v) in P: p=P[str(v)]
        st_=p['stats']
        efn=(ef_peq if es_peq(n) else 0)+ef_radio.get(int(n),0)
        if efn: st_={k:(math.floor(v*(1+efn/100)) if isinstance(v,(int,float)) else v) for k,v in st_.items()}
        R.add(st_,'nodo %s'%p['name'])
PEQ_SIN_ATRIB=True
def calcular(b):
    from .build import revalidar_grupos_objeto; revalidar_grupos_objeto(b)
    R=Res(); C={c['name']:c for c in datos.personajes()}[b.clase]['base_stats']
    dfs={}
    R0=Res(); arbol_stats(b,R0)
    for n,it in b.joyas.items(): item_stats(it,R0)
    for s_,it in b.items.items():
        if s_ in('Amulet','Ring 1','Ring 2','Belt'): item_stats(it,R0)
    S0=R0.st
    EXTRA={'Body Armour':{'evasion':S0['body_armour_evasion_rating_+%'],'armour':S0['body_armour_+%'],'energy_shield':S0['maximum_energy_shield_from_body_armour_+%']},
           'Helmet':{'energy_shield':S0['energy_shield_from_helmet_+%']}}
    nch=0
    if 'Belt' in b.items:
        for l in b.items['Belt'].lines:
            m=re.search(r'Has (\d+) Charm Slot',resolver(l)[0])
            if m: nch=int(m.group(1))
    import copy as _c
    for a_,b_ in (('Ring 1','Ring 2'),('Ring 2','Ring 1')):
        if a_ in b.items and b_ in b.items and any('Reflects opposite Ring' in l for l in b.items[a_].lines):
            it=_c.copy(b.items[b_]); it.lines=b.items[b_].lines[b.items[b_].implicits:]; it.implicits=0; it.slot=a_; b.items=dict(b.items); b.items[a_]=it
    def activo(s):
        if s.startswith('Flask'): return False
        if s.startswith('Charm'): return int(s.split()[1])<=nch
        if not s.startswith('Weapon'): return True
        from .build import set_de_slot
        return set_de_slot(s)==b.set_armas
    EXT={}
    for s,it in b.items.items():
        if not activo(s): continue
        ex=dict(EXTRA.get(s,{}))
        if s in('Gloves','Boots'):
            ex['energy_shield']=ex.get('energy_shield',0)+S0['energy_shield_from_gloves_and_boots_+%']
            ex['armour']=ex.get('armour',0)+S0['armour_from_gloves_and_boots_+%']
        if s in('Helmet','Gloves'): ex['armour']=ex.get('armour',0)+S0['armour_from_helmet_and_gloves_+%']
        if s in('Helmet','Boots'): ex['evasion']=ex.get('evasion',0)+S0['evasion_rating_from_helmet_and_boots_+%']
        if s.startswith('Weapon'):
            cls=(base_de(it.base) or {}).get('item_class')
            if cls=='Focus': ex['energy_shield']=ex.get('energy_shield',0)+S0['energy_shield_from_focus_+%']
            if cls in('Shield','Buckler'):
                for k in ('energy_shield','evasion','armour'): ex[k]=ex.get(k,0)+S0['shield_armour_evasion_energy_shield_+%']
                ex['evasion']=ex.get('evasion',0)+S0['shield_evasion_rating_+%']
        d,_=item_stats(it,R); dfs[s]=d; EXT[s]=ex   # «increased X from Equipped <slot>»: PoB lo suma al increased global solo para esa pieza (trapik: cuerpo 2831×(1+3.22+1.00))
    P=datos.pasivos()['passives']
    for n,it in b.joyas.items():
        if not zocalo_activo(b,n): continue  # una joya solo cuenta si su zócalo está asignado (o es un zócalo especial dado por un objeto)
        ef=P.get(str(n),{}).get('stats',{}).get('phylactery_jewel_socket_effect_+%',0) if (n in b.nodos and b.config.get('_phylactery','juego')=='juego') else 0
        item_stats(it,R,efecto=ef)
    joyas_radio(b,R)
    arbol_stats(b,R)
    if b.config.get('_skills','si')=='si':
        from . import gemas; gemas.buffs(b,R)
    # afinidades: cada objeto equipado con un mod del tag cuenta una vez
    eq=[it for s,it in b.items.items() if activo(s)]
    for a in R.afinidades:
        tag=TAGMAP.get(a['tag'],a['tag'].lower())
        n=sum(1 for it in eq if tag in item_tags(it))
        for bono in a['bonos'][:n]:
            r=tr().linea(bono,local=False)
            if r:
                R.add(r[0],a['nombre'])
                for k_,x_ in r[0].items():   # «increased X from Equipped Body Armour» de la afinidad: va a esa pieza (el EXTRA se calculó antes)
                    if k_=='maximum_energy_shield_from_body_armour_+%' and 'Body Armour' in dfs: EXT.setdefault('Body Armour',{}); EXT['Body Armour']['energy_shield']=EXT['Body Armour'].get('energy_shield',0)+x_
            else: R.no.append(('afinidad',a['nombre'],bono))
    # Gem Enthusiast y similares: «if you have at least 10 Red/Blue/Green Support Gems Socketed» (skill_gems.json: color r/b/g)
    if any(k.endswith('_supports_socketed') for k in R.st):
        G=datos.gemas_repoe() if hasattr(datos,'gemas_repoe') else None
        col=collections.Counter()
        import json as _j
        global _SKG
        try: _SKG
        except NameError: _SKG=_j.load(open('/home/claude/mp/fuentes/repoe-poe2/data/skill_gems.json'))
        for g in b.gemas:
            if not g['on']: continue
            for x in g['gemas']:
                if not x['on']: continue
                d=_SKG.get(x.get('id',''))
                if d and d.get('gem_type')=='support': col[d.get('color')]+=1
        for cc,nm in (('r','red'),('b','blue'),('g','green')):
            if col[cc]>=10:
                for k,v in list(R.st.items()):
                    if k.endswith('_if_10_%s_supports_socketed'%nm): R.add({k.replace('_if_10_%s_supports_socketed'%nm,''):v},'10 soportes '+nm)
    S=R.st; O={}
    pen=float(b.config.get('resistancePenalty',-60))
    allat=S['additional_all_attributes']
    for a,k in (('Str','strength'),('Dex','dexterity'),('Int','intelligence')):
        flat=C[k]+S['additional_'+k]+S['base_'+k]+allat+sum(v for kk,v in S.items() if kk.startswith(('additional_','base_')) and k in kk and '_and_' in kk)
        O[a]=round(flat*(1+(S[k+'_+%']+S['all_attributes_+%'])/100))
    lvl=b.nivel
    strlife=1 if S['keystone_giants_blood'] else 2
    bodyes=dfs.get('Body Armour',{}).get('energy_shield',0)*S['gain_%_life_from_body_es']/100
    life_flat=C['life']+DEF['life_per_level']*lvl+strlife*O['Str']+S['base_maximum_life']+bodyes
    life0=round(life_flat*(1+S['maximum_life_+%']/100))
    conv=S['maximum_life_%_to_convert_to_maximum_energy_shield']
    O['Life']=round(life0*(1-conv/100))
    manabase=C['mana']+DEF['mana_per_level']*lvl+2*O['Int']+S['base_maximum_mana']
    if S['ascendancy_beidats_gaze_mana_+_per_X_maximum_life']: manabase+=math.floor(O['Life']/S['ascendancy_beidats_gaze_mana_+_per_X_maximum_life'])  # Beidat's Gaze (texto GGG)
    O['Mana']=round(manabase*(1+S['maximum_mana_+%']/100))
    g=S['global_armour_evasion_energy_shield_+%']
    body=dfs.get('Body Armour',{})
    es_items=sum(d.get('energy_shield',0) for d in dfs.values())
    es_base=es_items+S['base_maximum_energy_shield']
    if S['maximum_energy_shield_+1_per_x_body_armour_evasion_rating']: es_base+=math.floor(body.get('evasion',0)/S['maximum_energy_shield_+1_per_x_body_armour_evasion_rating'])
    if S['ascendancy_beidats_hand_energy_shield_+_per_X_maximum_life']: es_base+=math.floor(O['Life']/S['ascendancy_beidats_hand_energy_shield_+_per_X_maximum_life'])
    # PoB: la conversión y el «gain as» de vida a ES se calculan sobre la vida BASE (antes de increased): ruta1 1917×(5%+7%)=230 [observado en PoB; Sin confirmar en juego]
    es_base+=life_flat*(conv+S['maximum_life_%_to_gain_as_maximum_energy_shield'])/100
    def _ext(k): return sum(dfs[s_].get(k,0)*EXT.get(s_,{}).get(k,0) for s_ in dfs)/100
    O['EnergyShield']=round(es_base*(1+(S['maximum_energy_shield_+%']+g+S['maximum_life_mana_and_energy_shield_+%'])/100)+_ext('energy_shield'))
    ev_items=sum(d.get('evasion',0) for d in dfs.values())
    ev_base=ev_items+S['base_evasion_rating']+float(b.config.get('_ev_base',7))+S['evasion_rating_+_per_1_helmet_energy_shield']*dfs.get('Helmet',{}).get('energy_shield',0)
    ev_inc=S['evasion_rating_+%']+g+S['evasion_and_physical_damage_reduction_rating_+%']+S['evasion_+%_per_10_intelligence']*(O['Int']//10)
    if b.config.get('conditionBeenHitRecently')!='true': ev_inc+=S['evasion_rating_+%_if_have_not_been_hit_recently']   # PoB: «not hit recently» por defecto
    ev_more=1.0
    if b.config.get('_skills','si')=='si' and b.config.get('conditionBeenHitRecently')!='true' and any(g['on'] and any(x['on'] and x.get('skill')=='WindDancerPlayer' for x in g['gemas']) for g in b.gemas):
        ev_more*=1+0.10*min(3,float(b.config.get('windDancerStacks',3)))   # Wind Dancer: 10% more Evasion por stage, máx 3 (skills.json); pierde los stages al recibir un golpe → 0 si «hit recently»
    O['Evasion']=round((ev_base*(1+ev_inc/100)+_ext('evasion'))*ev_more)
    ar_items=sum(d.get('armour',0) for d in dfs.values())
    pc=S['armour_+_from_%_strength_requirements_from_boots_gloves_helmets']   # Heavy Armour: +X% del requisito de Str de casco/guantes/botas como armadura base
    if pc:
        for s_ in ('Helmet','Gloves','Boots'):
            if s_ in dfs: ar_items+=round(((base_de(b.items[s_].base) or {}).get('requirements') or {}).get('strength',0)*pc/100)
    ar_inc_extra=S['armour_+%_if_you_havent_been_hit_recently'] if b.config.get('conditionBeenHitRecently')!='true' else 0
    O['Armour']=round((ar_items+S['base_physical_damage_reduction_rating'])*(1+(S['physical_damage_reduction_rating_+%']+g+S['evasion_and_physical_damage_reduction_rating_+%']+ar_inc_extra)/100)+_ext('armour'))
    O['Ward']=round((sum(d.get('ward',0) for d in dfs.values())+S['base_maximum_ward']+S['maximum_ward'])*(1+(S['maximum_ward_+%']+S['ward_+%'])/100))
    sp=S['base_spirit']+sum(d.get('spirit',0) for d in dfs.values())
    # ranuras de charm: cinturón + «+N Charm Slot» (objetos y árbol); vacías = total − charms equipados (PoB CharmLimit)
    n_charm=nch+S['num_charm_slots']
    vacias=max(0,int(n_charm)-sum(1 for s_ in b.items if s_.startswith('Charm')))
    O['CharmSlots']=int(n_charm)
    sp+=S['spirit_+_per_empty_charm_slot']*vacias   # Prospero's Coin
    n_stack=sum(1 for it_ in b.joyas.values() if any(re.search(r'per socketed Grand Spectrum|per Stackable Unique Jewel',resolver(l)[0]) for l in it_.lines))
    S['spirit_+%']+=S['spirit_+%_per_stackable_unique_jewel']*n_stack   # Grand Spectrum: cada joya da su valor × nº de Grand Spectrum (PoB: 2%×3 por joya)
    if S['ascendancy_beidats_will_spirit_+_per_X_maximum_life']: sp+=math.floor(O['Life']/S['ascendancy_beidats_will_spirit_+_per_X_maximum_life'])
    O['Spirit']=round(sp*(1+S['spirit_+%']/100)*(0.5 if S['keystone_lord_of_the_wilds'] else 1))
    if S['keystone_darkness']: O['Spirit']=0
    # Bloqueo: escudo del set activo × increased global (+ «while surrounded», modo efectivo), tope 50 + adicional [PoB: 33×1.3→43]
    blk=sum(d.get('block',0) for s_,d in dfs.items() if s_.startswith('Weapon'))
    if blk:
        blk=blk*(1+(S['block_chance_+%']+S['block_chance_+%_while_surrounded'])/100)+S['additional_block_%']
        O['BlockChance']=min(50+S['additional_maximum_block_%'],math.floor(blk))
    else: O['BlockChance']=0
    # keystones de conversión
    mm=1+S['_defensas_more_%']/100
    if mm!=1:
        for k in ('EnergyShield','Evasion','Armour'): O[k]=round(O[k]*mm)
    if S['keystone_eldritch_battery']:
        O['Mana']=round((manabase+es_base)*(1+S['maximum_mana_+%']/100)); O['EnergyShield']=0
    if S['keystone_iron_reflexes']: O['Armour']+=O['Evasion']; O['Evasion']=0
    if S['keystone_chaos_inoculation']: O['Life']=1
    if S['keystone_blood_magic']: O['Mana']=0
    def hib(k):
        v=0
        for kk,vv in S.items():
            m=re.match(r'^(?:base_)?([a-z_]+)_damage_resistance_%$',kk)
            if m and '_and_' in m.group(1) and k in m.group(1).split('_and_'): v+=vv
        return v
    for e,k in (('Fire','fire'),('Cold','cold'),('Lightning','lightning')):
        O[e+'ResistTotal']=S['base_%s_damage_resistance_%%'%k]+S['base_resist_all_elements_%']+hib(k)+pen
    O['ChaosResistTotal']=S['base_chaos_damage_resistance_%']+hib('chaos')
    if S['chaos_damage_resistance_is_doubled']: O['ChaosResistTotal']*=2
    return O,R

# Radios de joya en unidades del árbol. Valores de PoE1 (wiki: Small 800, Medium 1200, Large 1500); en PoE2 1.0.1 SIN confirmar.
# Comprobación con el oráculo: joya Small en el zócalo 33631 (SKYRAY): notables a 443, 448, 598 dentro; el siguiente a 1816 fuera (PoB cuenta 3).
RADIO={'Small':800,'Medium':1200,'Large':1500,'Very Large':1800,'Massive':2400}
def nodos_en_radio(b,socket,radio):
    T=datos.arbol_ggg()['nodes']; P=datos.pasivos()['passives']
    s=T.get(str(socket)); 
    if not s or 'x' not in s: return [],[]
    nota=[];peq=[]
    for n in b.nodos:
        t=T.get(str(n)); p=P.get(str(n)) or {}
        if not t or 'x' not in t or n==socket or p.get('is_jewel_socket') or p.get('is_keystone') or p.get('ascendancy_name'): continue
        if math.hypot(t['x']-s['x'],t['y']-s['y'])<=radio:
            (nota if p.get('is_notable') else peq).append(n)
    return nota,peq
def joyas_radio(b,R):
    """«Notable/Small Passive Skills in Radius also grant …» y «increased Effect of … in Radius»."""
    for n,it in b.joyas.items():
        if n not in b.nodos: continue
        lineas=[resolver(l)[0] for l in it.lines]
        if not any('in Radius' in l for l in lineas): continue
        r=RADIO.get(it.radio or 'Small',800)
        for l in lineas:
            m=re.match(r'Upgrades Radius to (\w[\w ]*)',l)
            if m: r=RADIO.get(m.group(1).strip(),r)
        nota,peq=nodos_en_radio(b,n,r)
        ef={'Notable':0,'Small':0}
        for l in lineas:
            m=re.match(r'(\d+)% increased Effect of (Notable|Small) Passive Skills in Radius',l)
            if m: ef[m.group(2)]+=int(m.group(1))
        for l in lineas:
            m=re.match(r'(Notable|Small) Passive Skills in Radius also grant (.+)$',l)
            if not m: continue
            cnt=len(nota) if m.group(1)=='Notable' else len(peq)
            if not cnt: continue
            tr_=tr().linea(m.group(2),local=False)
            if not tr_: R.no.append(('radio',it.name,l)); continue
            # cada nodo del radio recibe el bono aumentado por «Effect of … in Radius», redondeado hacia abajo (PoB: 9×1.23→11, 1×1.23→1)
            R.add({st:math.floor(v*(1+ef[m.group(1)]/100))*cnt for st,v in tr_[0].items()},'radio %s'%it.name)

def zocalo_activo(b,n):
    """Zócalo asignado en el árbol, o zócalo especial sin conexiones (Sinister Jewel Sockets, Zarokh's Gift…) que da un objeto único."""
    if n in b.nodos: return True
    t=datos.arbol_ggg()['nodes'].get(str(n),{})
    return bool(t) and not t.get('in') and not t.get('out')
