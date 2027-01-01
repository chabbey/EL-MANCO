exec(open("/home/claude/study/dedalo_evis/ruta2.py").read().split("\nb=runx(X)")[0])
BODY_B=BODY.replace('+97 to maximum Life','+97 to maximum Life')
LIFE_ES='{fractured}Gain 7% of maximum Life as Extra maximum Energy Shield'
AMB20=AMU.replace('+49 to Spirit','{desecrated}+48 to Spirit').replace('+12 to Strength','+15 to Strength')
AMB40=AMB20.replace('CatalystQuality: 20','CatalystQuality: 40')+'{fractured}{crafted}20% to Maximum Quality\n'
b=runx(X)
def L(lab,x):
    d=runx(x); print('R|%-52s DPS %6.2fM (%+6.1f%%) EHP %6d spirit %4s | %s'%(lab,d['dc']/1e6,(d['dc']/b['dc']-1)*100,d['TotalEHP'],d['SpiritUnreserved'],G.z_x()),flush=True)
L('muda (referencia)',X)
opts=[('A pechera 50 Spirit + Amber 48 (R20)',BODY,AMB20),
('B  + Life->ES (Bloodvial) en pechera',add(BODY,[LIFE_ES]),AMB20),
('C  + Breach y Reaver 40 en amuleto',BODY,AMB40),
('D  = B + C',add(BODY,[LIFE_ES]),AMB40),
('E  = D con pechera 57 Spirit',add(BODY.replace('+50 to Spirit','+57 to Spirit'),[LIFE_ES]),AMB40)]
for lab,bo,am in opts:
    L(lab,put(put(X,'Body Armour',bo),'Amulet',am))
