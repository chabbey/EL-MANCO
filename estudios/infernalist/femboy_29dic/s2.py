exec(open('/home/claude/study/fem/m28.py').read())
b=M(F); line('FEMBOY tal cual',b)
pr=M(P); line('PABLO actual',pr,b)
print('R| F gloves jewel:', items(F).get(slotmap(F).get('Gloves Jewel Socket 1'),'')[:80].replace('\n',' | '))
res={}
for s in ['Weapon 1','Helmet','Amulet','Ring 1','Ring 2','Gloves','Belt']:
    x=put(F,s,itemtext(P,s)); a=M(x); res[s]=a; line('F + tu '+s,a,b)
# anillos: los dos tuyos
a=M(put(put(F,'Ring 1',itemtext(P,'Ring 1')),'Ring 2',itemtext(P,'Ring 2'))); line('F + tus 2 anillos',a,b)
# Pale tuyo
_,myPale=jewel_by_name(P,"Pale Sovereign"); a=M(put_jewel(F,"Pale Sovereign",myPale)); line('F + tu Pale Sovereign',a,b)
print('R| F anillos:',[itemtext(F,s).split('\n')[1:4] for s in ('Ring 1','Ring 2')])
