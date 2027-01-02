exec(open("/home/claude/study/dedalo_evis/amu_blood.py").read().split("\nb=runx(X)")[0])
def boot(base,lines,ilvl=80):
    return "Rarity: RARE\nB\n%s\nItem Level: %d\nQuality: 20\nImplicits: 0\n"%(base,ilvl)+''.join(l+'\n' for l in lines)
F=lambda v:'{tags:elemental_resistance,fire_resistance,resistance}+%d%% to Fire Resistance'%v
LI=lambda v:'{tags:elemental_resistance,lightning_resistance,resistance}+%d%% to Lightning Resistance'%v
V={'Vaal Greaves 5c (MS30, Spirit14, fuego37, rayo27)':boot('Vaal Greaves',['30% increased Movement Speed','+106 to maximum Mana',F(37),LI(27),'{crafted}+14 to Spirit']),
'Charmed Shoes 8c (MS30, 78% ev/ES, vida61, Int26, fuego27, Spirit12)':boot('Charmed Shoes',['30% increased Movement Speed','78% increased Evasion and Energy Shield','+61 to maximum Life','+26 to Intelligence',F(27),'{crafted}+12 to Spirit'],82),
'Luxurious Slippers 8c (MS30, 111% ES, fuego37, Spirit14)':boot('Luxurious Slippers',['{fractured}38% increased Energy Shield','73% increased Energy Shield',F(37),'{desecrated}30% increased Movement Speed','{crafted}+14 to Spirit'],79)}
b=runx(X)
def L(lab,x):
    d=runx(x); print('R|%-66s DPS %6.2fM EHP %6d spirit %4s | %s'%(lab,d['dc']/1e6,d['TotalEHP'],d['SpiritUnreserved'],G.z_x()),flush=True)
Y=put(put(X,'Body Armour',DOOM),'Amulet',BLOOD8)
L('Doom + Bloodstone + botas de muda',Y)
for k,v in V.items(): L(k,put(Y,'Boots',v))
