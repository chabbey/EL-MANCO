"""Afinidades de Pale Sovereign's Demand (PoE2 1.0). El motor PoB 0.26 no las modela.
Fuente: poe2db.tw/Pale_Sovereigns_Demand (copia 27/12/2026). Recuento de etiquetas = HEURÍSTICO por texto
(no sabemos al 100% qué mods llevan cada tag ni si cuentan únicos/runas)."""
import re
AFF={
 'Lesser Molten':('Fire',['10% increased Fire Damage','+12% to Fire Resistance','+1% to Maximum Fire Resistance']),
 'Moderate Liturgy':('Curse',['12% increased Mana Cost Efficiency of Curses','12% increased Area of Effect of Curses','Curse Skills have +1 to Limit','12% increased Curse Magnitudes','You have Arcane Surge while on Cursed Ground']),
 'Greater Entropy':('Chaos',['11% increased Withered Magnitude','+17% to Chaos Resistance','+1% to Maximum Chaos Resistance','Gain 11% of Damage as Extra Chaos Damage','37% increased Decay inflicted','Chaos Resistance of Enemies in your Presence is 0','+1 to Level of all Chaos Skills']),
}
TAGRE={'Fire':r'Fire','Chaos':r'Chaos|Wither','Curse':r'Curse'}
def _active_items(x):
    items=dict(re.findall(r'<Item id="(\d+)"[^>]*>(.*?)</Item>',x,re.S))
    aid=re.search(r'activeItemSet="(\d+)"',x).group(1)
    act=re.search(r'<ItemSet id="%s"[^>]*>(.*?)</ItemSet>'%aid,x,re.S).group(1)
    out=[]
    for iid,slot in re.findall(r'<Slot itemId="(\d+)"[^>]*name="([^"]+)"',act):
        if iid=='0' or 'Swap' in slot or 'Flask' in slot or 'Set 3' in slot: continue
        L=[l.strip() for l in items[iid].strip().split('\n')]
        k=[i for i,l in enumerate(L) if l.startswith('Implicits:')]
        if not k: continue
        n=int(L[k[0]].split(':')[1]); body=[l for l in L[k[0]+1:] if l and not l.startswith('<') and l!='Corrupted']
        out.append((slot,body[n:]))   # solo explícitos
    return out
def lineas(x, report=None):
    """Devuelve las líneas de mods a inyectar y un informe."""
    m=[t for t in re.findall(r'<Item id="\d+"[^>]*>(.*?)</Item>',x,re.S) if "Pale Sovereign" in t]
    used=set(i for i,n in re.findall(r'<Socket itemId="(\d+)" nodeId="(\d+)"/>',x) if i!='0')
    rep=[]; lines=[]
    if not m: return lines,rep
    its=_active_items(x)
    for t in m:
        for tier,name in re.findall(r'Grants (Lesser|Moderate|Greater) (\w+) Affinity',t):
            key=tier+' '+name
            if key not in AFF: rep.append('AFINIDAD NO MODELADA: '+key); continue
            tag,bon=AFF[key]
            n=sum(1 for s,b in its if any(re.search(TAGRE[tag],l) for l in b))
            got=bon[:min(n,len(bon))]; lines+=got
            rep.append('%s (%s): %d piezas -> %d/%d bonos'%(key,tag,n,len(got),len(bon)))
        break
    return lines,rep
