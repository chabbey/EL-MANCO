"""Lectura de builds: XML de PoB (solo como formato de intercambio) o equipo generado. Produce un objeto Build propio."""
import re,html,json
from dataclasses import dataclass,field
@dataclass
class Item:
    slot:str; rarity:str; name:str; base:str; lines:list; implicits:int; quality:int=0; ilvl:int=0
    corrupted:bool=False; catalyst:str=''; catq:int=0; runes:list=field(default_factory=list); raw:str=''; radio:str=''
@dataclass
class Build:
    clase:str=''; asc:str=''; nivel:int=1; nodos:list=field(default_factory=list); items:dict=field(default_factory=dict)
    variantes:dict=field(default_factory=dict); joyas:dict=field(default_factory=dict); set_armas:int=1; grupo_principal:int=0; gemas:list=field(default_factory=list); config:dict=field(default_factory=dict)
HDR=('Rarity:','Item Level:','Quality:','Implicits:','Sockets:','Rune:','LevelReq:','Catalyst','Unique ID:','Crafted:','Prefix:','Suffix:','Energy Shield:','Evasion:','Armour:','Radius:','Limited to:','Charm Slots:','Variant:','Selected Variant:','League:','Has Alt Variant','Item Class:','Requires','Source:','Upgrade:','Talisman Tier:','Spirit:','Ward:','Block:')
def parse_item(slot,txt):
    txt=html.unescape(txt)
    L=[l.strip() for l in txt.strip().split('\n') if l.strip() and not l.strip().startswith('<')]
    rar=L[0].split(':',1)[1].strip() if L and L[0].startswith('Rarity:') else ''
    i=1; name=L[i] if len(L)>i else ''
    base=L[i+1] if rar in('RARE','UNIQUE','RELIC') and len(L)>i+1 else name
    it=Item(slot,rar,name,base,[],0,raw=txt)
    body=[]; imp=None
    for l in L[1:]:
        if l.startswith('Quality:'): it.quality=int(re.findall(r'\d+',l)[0])
        elif l.startswith('Item Level:'): it.ilvl=int(re.findall(r'\d+',l)[0])
        elif l.startswith('Implicits:'): imp=int(re.findall(r'\d+',l)[0]); body=[]
        elif l.startswith('CatalystQuality:'): it.catq=int(re.findall(r'\d+',l)[0])
        elif l.startswith('Catalyst:'): it.catalyst=l.split(':',1)[1].strip()
        elif l.startswith('Rune:'): it.runes.append(l.split(':',1)[1].strip())
        elif l=='Corrupted': it.corrupted=True
        elif l.startswith('Radius:'): it.radio=l.split(':',1)[1].strip()
        elif l.startswith(HDR) or l in(it.name,it.base) and imp is None: continue
        else: body.append(l)  # líneas del objeto (si no hay «Implicits:», todo lo que no es cabecera)
    it.implicits=imp or 0; it.lines=body
    return it
def set_de_slot(s):
    """Set de armas de una ranura de PoB: 'Swap' = 2, 'Set N' = N, si no 1."""
    m=re.search(r'Set (\d+)',s)
    return int(m.group(1)) if m else (2 if 'Swap' in s else 1)
def from_pob_xml(x):
    b=Build()
    m=re.search(r'<Build [^>]*>',x); a=m.group(0)
    g=lambda k,s=a:(re.search(k+r'="([^"]*)"',s) or [None,''])[1]
    b.grupo_principal=max(0,int(g('mainSocketGroup') or 1)-1)
    b.clase=g('className'); b.asc=g('ascendClassName'); b.nivel=int(g('level') or 1)
    act=re.search(r'<Tree activeSpec="(\d+)"',x); specs=re.findall(r'<Spec [^>]*>.*?</Spec>|<Spec [^>]*/>',x,re.S)
    sp=specs[int(act.group(1))-1] if act and specs else (specs[0] if specs else '')
    nodes=re.search(r'nodes="([^"]*)"',sp); b.nodos=[int(n) for n in nodes.group(1).split(',') if n] if nodes else []
    for eff,nid in re.findall(r'<VariantOverride effectId="(\d+)" nodeId="(\d+)"',sp): b.variantes[int(nid)]=int(eff)
    ao=re.search(r'<AttributeOverride ([^>]*)/>',sp)
    if ao:
        for k,v in (('strNodes',26297),('dexNodes',14927),('intNodes',57022)):
            mm=re.search(k+r'="([^"]*)"',ao.group(1))
            for n in (mm.group(1).split(',') if mm and mm.group(1) else []): b.variantes[int(n)]=v
    b.joyas={int(n):i for i,n in re.findall(r'<Socket itemId="(\d+)" nodeId="(\d+)"',sp) if i!='0'} if sp else {}
    items={i:t for i,t in re.findall(r'<Item id="(\d+)"[^>]*>(.*?)</Item>',x,re.S)}
    ws=re.search(r'<Items [^>]*weaponSet="(\d+)"',x); b.set_armas=int(ws.group(1)) if ws else 1
    # pasivos de set de armas (PoE2): los nodos del set inactivo no cuentan
    ws_nodos={int(k_):{int(n) for n in ns_.split(',') if n} for k_,ns_ in re.findall(r'<WeaponSet(\d) nodes="([^"]*)"',sp)}
    ise=re.search(r'<Items [^>]*activeItemSet="(\d+)"',x); sets=re.findall(r'<ItemSet [^>]*id="(\d+)"[^>]*>(.*?)</ItemSet>',x,re.S)
    st=dict(sets).get(ise.group(1)) if ise and sets else (sets[0][1] if sets else x)
    for tag in re.findall(r'<Slot [^>]*/?>',st):
        gg=lambda k:(re.search(k+r'="([^"]*)"',tag) or [None,None])[1]
        iid,name,act=gg('itemId'),gg('name'),gg('active')
        if not iid or iid=='0' or iid not in items or not name: continue
        name=html.unescape(name)
        if (name.startswith('Charm') or name.startswith('Flask')) and act!='true': continue
        b.items[name]=parse_item(name,items[iid])
    b.joyas={n:parse_item('Jewel',items[i]) for n,i in b.joyas.items() if i in items}
    for sk in re.findall(r'<Skill [^>]*>.*?</Skill>',x,re.S):
        en=re.search(r'enabled="(\w+)"',sk); grp=[]; mas=re.search(r'mainActiveSkill="(\d+)"',sk)
        for gm in re.findall(r'<Gem [^>]*/?>',sk):
            gg=lambda k:(re.search(k+r'="([^"]*)"',gm) or [None,''])[1]
            from . import gemas as _g; _g.alias(html.unescape(gg('nameSpec')),gg('skillId'))
            grp.append(dict(nombre=html.unescape(gg('nameSpec')),id=gg('gemId'),skill=gg('skillId'),nivel=int(gg('level') or 1)+(int(gg('corruptLevel')) if (gg('corruptLevel') or '').lstrip('-').isdigit() else 0),calidad=int(gg('quality') or 0),on=gg('enabled')!='false',corrupta=gg('corrupted')=='true'))
        on_=(en.group(1)!='false') if en else True
        # grupo concedido por un objeto («source="Item:N:Nombre"»): solo cuenta si ese objeto sigue equipado en su ranura (PoB descarta los obsoletos)
        src=re.search(r'source="Item:\d+:([^",]+)',sk); slt=re.search(r'slot="([^"]+)"',sk)
        if src and slt and on_:
            it_=b.items.get(html.unescape(slt.group(1)))
            nombres=[g_['nombre'] for g_ in grp]
            if it_ is None or not any(re.search(r'Grants Skill:.*'+re.escape(n_),re.sub(r'\{[^}]*\}','',l)) for l in it_.lines for n_ in nombres[:1]): on_=False
        b.gemas.append(dict(on=on_,gemas=grp,activa=int(mas.group(1)) if mas else 1,**({'item_slot':html.unescape(slt.group(1)),'on_xml':(en.group(1)!='false') if en else True} if (src and slt) else {})))
    # PoB usa el set de armas que permite la skill principal (weapon_restrictions de skills.json) si el activo no la permite
    try:
        from . import datos as _d, dano as _dn
        g0=b.gemas[b.grupo_principal]; act0=[y for y in g0['gemas'] if y['on'] and not _d.skills().get(y.get('skill') or '',{}).get('is_support')]
        sk0=_d.skills().get(act0[min(len(act0),g0.get('activa',1))-1].get('skill') or '',{}) if act0 else {}
        rest=(sk0.get('active_skill') or {}).get('weapon_restrictions') or []
        def clases(n):
            out=[]
            for s_,it_ in b.items.items():
                if s_.startswith('Weapon') and 'Jewel' not in s_ and set_de_slot(s_)==n:
                    w_=_dn.arma(it_); out.append(w_['clase'] if w_ else '')
            return out
        if rest and not any(c in rest for c in clases(b.set_armas)):
            for n_ in (1,2,3):
                if n_!=b.set_armas and any(c in rest for c in clases(n_)): b.set_armas=n_; break
    except Exception: pass
    for k_,fuera in ws_nodos.items():
        if k_!=b.set_armas: b.nodos=[n for n in b.nodos if n not in fuera]   # pasivos del set de armas inactivo no cuentan
    cfg=re.search(r'<Config[^>]*>(.*?)</Config>',x,re.S)
    if cfg:
        for k,v in re.findall(r'<Placeholder name="([^"]+)" (?:boolean|number|string)="([^"]*)"',cfg.group(1)): b.config.setdefault(k,v)
        for tag in re.findall(r'<Input [^>]*>',cfg.group(1)):
            n=re.search(r'name="([^"]+)"',tag); v=re.search(r'(?:boolean|number|string)="([^"]*)"',tag)
            if n and v: b.config[n.group(1)]=v.group(1)
    return b

def revalidar_grupos_objeto(b):
    """Tras cambiar objetos: un grupo concedido por un objeto solo está activo si el objeto de su ranura lo concede («Grants Skill: …»)."""
    for g in b.gemas:
        sl=g.get('item_slot')
        if not sl: continue
        it_=b.items.get(sl); n_=g['gemas'][0]['nombre'] if g['gemas'] else ''
        g['on']=bool(g.get('on_xml',True) and it_ is not None and any(re.search(r'Grants Skill:.*'+re.escape(n_),re.sub(r'\{[^}]*\}','',l)) for l in it_.lines))
