exec(open('/home/claude/study/fem/m28.py').read())
b=M(F); line('FEMBOY tal cual',b)
x=put(F,'Belt',itemtext(P,'Belt')); line('F + tu cinturón',M(x),b)
x2=put(x,'Helmet',itemtext(P,'Helmet')); line('F + tu cinturón + tu Vertex',M(x2),b)
x3=put(F,'Helmet',itemtext(P,'Helmet')); 
x4=put(x2,'Weapon 1',itemtext(P,'Weapon 1')); line('F + cinturón + Vertex + Brimstone',M(x4),b)
x5=put(x,'Weapon 1',itemtext(P,'Weapon 1')); line('F + cinturón + Brimstone',M(x5),b)
