import sys; sys.path.insert(0,'.')
import exp
from exp import *
B=open('/home/claude/el-manco-repo/pobs/now9/usuario_nv92_2026-12-19.xml').read()
BODY=8; R1=12; R2=5
def vtx(x,rune='Soul Core of Zalatl',rl='5% increased maximum Mana',**k):
    t=vertex(lose='crit',**k).replace('Rune: Soul Core of Zalatl','Rune: '+rune).replace('{enchant}{rune}5% increased maximum Mana','{enchant}{rune}'+rl)
    return set_item(x,HELM,t)
def body(x,n):
    for _ in range(n): x=sub_in_item(x,BODY,'Rune: Greater Mind Rune','Rune: Greater Glacial Rune')
    return x
run('nv92 base',B)
V=vtx(B); run('Vertex +4 (sin crit), sin arreglar',V)
VS=vtx(B,rune='Greater Storm Rune',rl='+18% to Lightning Resistance'); run('Vertex con Greater Storm en su hueco',VS)
run('VS + pecho 1 Glacial',body(VS,1))
run('VS + pecho 2 Glacial',body(VS,2))
x=sub_in_item(body(VS,1),R1,'{crafted}+35% to Cold Resistance','{crafted}+35% to Lightning Resistance'); run('VS + pecho 1 Glacial + anillo1 crafteo rayo',x)
x=sub_in_item(body(VS,2),R1,'{crafted}+35% to Cold Resistance','{crafted}+35% to Lightning Resistance'); run('VS + pecho 2 Glacial + anillo1 crafteo rayo',x)
