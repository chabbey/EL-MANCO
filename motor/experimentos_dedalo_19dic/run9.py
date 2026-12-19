import sys; sys.path.insert(0,'/home/claude/study/dedalo_enc')
from exp import *
exec(open('/home/claude/study/dedalo_enc/run4.py').read().split("go('base'")[0].replace("B=BASE","B=open('/home/claude/el-manco-repo/pobs/now9/usuario_nv92_2026-12-19.xml').read()"))
a=sub_in_item(B,AMU,'+3 to Level of all Spell Skills','+4 to Level of all Spell Skills')
a=sub_in_item(a,AMU,'+36 to maximum Energy Shield','+1 to Accuracy Rating')
go('A vida+mana+Breach(+4)',a)
b=sub_in_item(a,AMU,'+121 to maximum Mana','+42 to Spirit').replace(V1,V2)
go('B vida+Spirit+Breach(+4) VitII (sin Blasphemy: jefe con Despair lanzada)',b)
go('B + Blasphemy(Despair) mapas',b.replace(DES,BL+'\t\t\t\t'+DES,1))
