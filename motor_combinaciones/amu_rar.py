exec(open("/home/claude/study/dedalo_evis/estado.py").read().split("\nY=put(")[0])
AMU=BL15b.replace('CatalystQuality: 40','CatalystQuality: 20').replace('{enchant}Allocates The Frenzied Bear\n','').replace('Implicits: 2','Implicits: 1')
Y=put(put(X,'Body Armour',DOOM),'Boots',EMB)
def A(base,impl,mods,il=80): return "Rarity: RARE\nA\n%s\nItem Level: %d\nImplicits: 1\n%s\n"%(base,il,impl)+''.join(m+'\n' for m in mods)
C={
'Bloodstone ACTUAL (R20)':AMU,
'#0 Jade 18c (+2M, sp37, rar14)':A('Jade Amulet','+13 to Dexterity',['+28 to maximum Mana','+37 to Spirit','14% increased Rarity of Items found','+2 to Level of all Melee Skills','18% increased Cast Speed','2.8 Life Regeneration per second']),
'#1 Gold 30c (+2M, sp36, critdmg25)':A('Gold Amulet','13% increased Rarity of Items found',['23% increased Spell Damage','+36 to Spirit','+2 to Level of all Melee Skills','25% increased Critical Damage Bonus','21% increased Mana Regeneration Rate']),
'#4 Gold 2div (+2M, sp42, acc126)':A('Gold Amulet','14% increased Rarity of Items found',['+126 to Accuracy Rating','+131 to maximum Mana','+42 to Spirit','+2 to Level of all Melee Skills','17% increased Cast Speed','24% increased Mana Regeneration Rate']),
'#5 Amber 2div (+2M, sp43, rar15)':A('Amber Amulet','+11 to Strength',['+62 to maximum Mana','+43 to Spirit','15% increased Rarity of Items found','+2 to Level of all Melee Skills']),
'#8 Azure 2div (+2M, sp37, rar18, Int28)':A('Azure Amulet','24% increased Mana Regeneration Rate',['35% increased Spell Damage','+37 to Spirit','18% increased Rarity of Items found','+2 to Level of all Melee Skills','+28 to Intelligence','10% increased Cooldown Recovery Rate']),
'#9 Gold 2div (+2M, sp40, rar20, critdmg21)':A('Gold Amulet','20% increased Rarity of Items found',['+149 to Accuracy Rating','23% increased Evasion Rating','+40 to Spirit','+2 to Level of all Melee Skills','21% increased Critical Damage Bonus','20% of Damage taken Recouped as Mana']),
'#10 Gold 10div (+3M, sp36, rar14)':A('Gold Amulet','14% increased Rarity of Items found',['38% increased Evasion Rating','+80 to maximum Mana','20% increased Cast Speed','15% of Damage taken Recouped as Mana','+3 to Level of all Melee Skills','+36 to Spirit']),
'#17 Stellar 12div (+3M, sp36, rar17, ES75)':A('Stellar Amulet','+8 to all Attributes',['40% increased Spell Damage','+75 to maximum Energy Shield','22% of Damage taken Recouped as Life','17% increased Rarity of Items found','+3 to Level of all Melee Skills','+36 to Spirit']),
}
print('R|amuleto|DPS|EHP|spirit|fuego|frio|rayo|Str|Dex|Int|def_res|def_attr')
for n,t in C.items():
    d=runx(put(Y,'Amulet',t)); o=G.z_x(); m=re.search(r'res (\S+)/(\S+)/(\S+)/(\S+).*Str (\d+)/(\d+) Dex (\d+)/(\d+) Int (\d+)/(\d+)',o)
    f,c,l,ch=[float(x) for x in m.groups()[:4]]; S,SR,D,DR,I,IR=[int(x) for x in m.groups()[4:]]
    print('R|%s|%.2f|%d|%s|%.0f|%.0f|%.0f|%d|%d|%d|%.0f|%d'%(n,d['dc']/1e6,d['TotalEHP'],d['SpiritUnreserved'],f,c,l,S,D,I,max(0,75-f)+max(0,75-c)+max(0,75-l),max(0,SR-S)+max(0,DR-D)+max(0,IR-I)),flush=True)
