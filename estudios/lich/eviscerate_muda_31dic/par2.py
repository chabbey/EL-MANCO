exec(open("/home/claude/study/dedalo_evis/ruta2.py").read().split("\nb=runx(X)")[0])
AS='{crafted}8% increased Attack Speed'
MQ='{fractured}{crafted}20% to Maximum Quality'
R2_40=add(R2.replace('CatalystQuality: 20','CatalystQuality: 40'),[MQ])
LIGHT='{tags:elemental_damage,damage,elemental,lightning,attack}Adds 1 to 35 Lightning damage to Attacks'
b=runx(X)
def L(lab,r1,r2):
    d=runx(put(put(X,'Ring 1',r1),'Ring 2',r2)); print('R|%-58s DPS %6.2fM (%+6.1f%%) EHP %6d | %s'%(lab,d['dc']/1e6,(d['dc']/b['dc']-1)*100,d['TotalEHP'],G.z_x()),flush=True)
print('R|muda 22.21M')
#L('a anillos del plan 31/12 (sin AS, anillo2 Reaver 20)',R1,R2)
#L('b  + Swift Alloy (8% AS) en anillo 1',add(R1,[AS]),R2)
#L('c  + Breach y Reaver 40 en anillo 2',R1,R2_40)
#L('d  = b + c',add(R1,[AS]),R2_40)
#L('e  d + 4.o prefijo rayo en anillo 2',add(R1,[AS]),add(R2_40,[LIGHT]))
#L('f  e con anillo 2 sufijo all Attributes (no all res)',add(R1,[AS]),add(R2_40,[LIGHT]).replace('{tags:elemental_resistance,resistance}+13% to all Elemental Resistances','{tags:attribute}+12 to all Attributes'))
L('g  e + anillo 2 con los DOS sufijos (all res + all Attributes)',add(R1,[AS]),add(R2_40,[LIGHT,'{tags:attribute}+12 to all Attributes']))
