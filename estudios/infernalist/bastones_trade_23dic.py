exec(open('/home/claude/study/prism23/p.py').read().split("BASE=None")[0])
import json
wid=re.search(r'<Slot itemId="(\d+)"[^>]*name="Weapon 1"',U).group(1)
def staff(base,corr,ench,rune,mods):
    rl=[r for r in rune.split(';;') if r and r!='Forged by the Betrayal of Aldur']
    el=[e for e in ench.split(';;') if e]
    L=['Rarity: RARE','T',base,'Item Level: 82','Quality: 20','Sockets: S S','Implicits: %d'%(len(rl)+len(el))]+['{enchant}'+r for r in rl]+['{enchant}'+e for e in el]+[m for m in mods.split(';;') if m]+(['Corrupted'] if corr else [])
    return '\n'.join(L)
BASE=None; BASE=r('HOY Empyrean corrupto',U)['main']
r('Brimstone (tuyo?)',set_item(U,wid,item_text(B22,'11').group(2).strip()))
for i,(p,b,c,e,ru,m) in enumerate(json.load(open('/home/claude/study/prism23/staves.json'))):
    r('%d %s %s'%(i,p,b),set_item(U,wid,staff(b,c,e,ru,m)))
eng.rt.execute(r'''function s_mods2(slot) local it=build.itemsTab.items[build.itemsTab.slots[slot].selItemId] local n=0 for _,m in ipairs(it.enchantModLines or {}) do n=n+1 end for _,m in ipairs(it.runeModLines or {}) do n=n+1 end return n end''')
for i,(p,b,c,e,ru,m) in enumerate(json.load(open('/home/claude/study/prism23/staves.json'))):
    rl=[x for x in ru.split(';;') if x and x!='Forged by the Betrayal of Aldur']; el=[x for x in e.split(';;') if x]
    S.load(set_item(U,wid,staff(b,c,e,ru,m))); S.calc('Dark Consequences'); n=G.s_mods2('Weapon 1')
    if n!=len(rl)+len(el): print('R|AVISO #%d lineas esperadas %d leidas %d'%(i,len(rl)+len(el),n))
print('R|comprobacion de lineas hecha')
