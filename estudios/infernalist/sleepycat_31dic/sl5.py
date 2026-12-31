exec(open('/home/claude/study/fem/sl4.py').read().split("for gi,g in")[0])
D=open('/home/claude/study/p3012d/p.xml').read()
def Lx(lab,d): print('R|%-44s DC %6.2fM (%+6.1f%%) EHP %6d (%+6d) spirit %4s maná %5d res %s/%s/%s/%s'%(lab,d['dc']/1e6,(d['dc']/b['dc']-1)*100,d['TotalEHP'],d['TotalEHP']-b['TotalEHP'],d['SpiritUnreserved'],d.get('Mana',0),d.get('FireResist'),d.get('ColdResist'),d.get('LightningResist'),d.get('ChaosResist')))
Lx('SLEEPY tal cual',b)
for s in ['Helmet','Body Armour','Gloves','Boots','Belt','Amulet','Ring 1','Ring 2']:
    Lx('tu '+s,runx(put(S,s,itemtext(D,s))))
x=put(S,'Weapon 1',itemtext(D,'Weapon 1')); x=re.sub(r'<Slot itemId="\d+"( itemPbURL="[^"]*")? name="Weapon 2"/>','<Slot itemId="0" name="Weapon 2"/>',x)
Lx('tu Honour Spire (sin varita ni foco)',runx(x))
