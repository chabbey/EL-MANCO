exec(open('run1.py').read().split("s=solve(V,base,req,0,0,mode='max')")[0])
for EH in (30000,38000,43876):
    et=EH-bp['TotalEHP']
    for k in range(3):
        s=solve(V,base,req,0,et,mode='max')
        if s is None: print('R|EHP %d: imposible'%EH); break
        o,pd,pe=show(s,'MAX DPS con EHP>=%d (it%d)'%(EH,k))
        if o['TotalEHP']>=EH: break
        ke=(o['TotalEHP']-bp['TotalEHP'])/max(1,pe-bp['TotalEHP']); et=et/max(ke,0.3)*1.02
