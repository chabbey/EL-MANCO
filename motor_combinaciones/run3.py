exec(open('run1.py').read().split("s=solve(V,base,req,0,0,mode='max')")[0])
ke=1.84
for EH in (43876,):
    for k in range(4):
        et=(EH-bp['TotalEHP'])/ke*1.01
        s=solve(V,base,req,0,et,mode='max')
        if s is None: print('R|imposible'); break
        o,pd,pe=show(s,'MAX DPS con EHP>=%d (it%d, ke=%.2f)'%(EH,k,ke)); json.dump(s,open('sol_ehp.json','w'))
        ke=(o['TotalEHP']-bp['TotalEHP'])/max(1,pe-bp['TotalEHP'])
        if o['TotalEHP']>=EH and o['TotalEHP']<EH*1.04: break
