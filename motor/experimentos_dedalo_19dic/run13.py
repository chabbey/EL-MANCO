import sys; sys.path.insert(0,'/home/claude/study/dedalo_enc')
from exp import *
N=open('/home/claude/study/now13/now13.xml').read()
BODY=8
def r(x,iid,old,new): return sub_in_item(x,iid,'Rune: '+old,'Rune: '+new)
g2=r(r(N,BODY,'Greater Mind Rune','Greater Glacial Rune'),BODY,'Greater Mind Rune','Greater Glacial Rune')
sun=r(g2,OFF,'Greater Mind Rune','Greater Storm Rune')
run('actual (sin arreglar)',N)
run('a) C2: Storm en Vertex (pierde Egrin)',r(sun,19,'Idol of Egrin','Greater Storm Rune'))
run('b) Egrin se queda; Medved->Storm',r(sun,BODY,'Medved&apos;s Tending','Greater Storm Rune'))
run('c) solo 2 Glacial + Sunsplinter Storm (rayo 69)',sun)
