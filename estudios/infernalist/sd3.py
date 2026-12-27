exec(open('/home/claude/study/pob2712/sd2.py').read().split('for t,f in')[0])
eng.rt.execute(r'''function s_info() local env=build.calcsTab.mainEnv; local sk=env.player.mainSkill; local o=env.player.output
 local s='lvl='..tostring(sk.activeEffect.level)..' sup='
 for _,e in ipairs(sk.effectList or {}) do s=s..tostring(e.grantedEffect.name)..'('..tostring(e.level)..'),' end
 s=s..string.format(' cast=%.2f hit=%.0f crit=%.1f%% critmult=%.0f',o.Speed or 0,o.AverageHit or 0,o.CritChance or 0,(o.CritMultiplier or 0)*100)
 return s end''')
G=eng.rt.globals()
for t,f in [('TU','/home/claude/study/pob2712/p.xml'),('DRSTR','/home/claude/study/pob2712/drstr.xml'),('WITCHC','/home/claude/study/pob2712/witchc.xml')]:
    S.load(open(f).read()); S.calc('Dark Consequences')
    print('R|',t,G.s_info(),flush=True)
    for k in ['MORE','INC']:
        s=G.s_tab(k); 
        items=[p for p in s.split('; ') if p]
        if k=='INC':
            tot={}
            for p in items:
                a,b=p.rsplit('=',1); cat=a.split(':')[0]; tot[cat]=tot.get(cat,0)+float(b)
            print('R|',t,'INC por tipo:',tot,'TOTAL',sum(tot.values()),flush=True)
        else: print('R|',t,'MORE:',s,flush=True)
