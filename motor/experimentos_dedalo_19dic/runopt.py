import sys; sys.path.insert(0,'/home/claude/study/dedalo_enc')
from exp import *
N=open('/home/claude/study/now15/now15.xml').read()
AM,R1,R2,GL=18,14,6,8
A=lambda x: sub_in_item(x,AM,'19% of Damage taken Recouped as Life','30% increased Cast Speed')
B=lambda x: sub_in_item(x,R1,'{desecrated}3% increased Skill Speed','20% increased Cast Speed')
Bs=lambda x: sub_in_item(x,R1,'Adds 13 to 19 Cold damage to Attacks','40% increased Spell Damage')
C=lambda x: sub_in_item(x,R2,'+29 to Strength','20% increased Cast Speed')
Cs=lambda x: sub_in_item(x,R2,'26% increased Fire Damage','40% increased Spell Damage')
G=lambda x: sub_in_item(x,GL,'+205 to Accuracy Rating','+205 to Accuracy Rating')  # gloves corrupted: sin cambio
run('v10 actual',N)
run('A amuleto: recoup -> 30% Cast Speed',A(N))
run('B anillo1: Skill Speed -> 20% Cast Speed',B(N))
run('Bs anillo1: Adds Cold attacks -> 40% Spell Dmg',Bs(N))
run('C anillo2: Str -> 20% Cast Speed',C(N))
run('Cs anillo2: Fire Dmg -> 40% Spell Dmg',Cs(N))
run('TODO A+B+Bs+C+Cs',Cs(C(Bs(B(A(N))))))
run('Solo sufijos A+B+C',C(B(A(N))))
