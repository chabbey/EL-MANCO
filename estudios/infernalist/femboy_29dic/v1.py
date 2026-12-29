import os
import json,sys
sys.path.insert(0,'/home/claude/study/val'); from fit import *
import afinidades
eng.rt.execute(r'''function d_full() for _,g in ipairs(build.skillsTab.socketGroupList) do g.includeInFullDPS=true end end
function d_dc() build.buildFlag=true; runCallback("OnFrame"); local o=build.calcsTab.mainOutput local m=0 for _,x in ipairs(o.SkillDPS or {}) do if x.name=='Dark Consequences' and x.dps>m then m=x.dps end end
 return string.format('%.0f',m)..' | boss='..tostring(build.configTab.input.enemyIsBoss)..' pen='..tostring(build.configTab.input.resistancePenalty)..' | EHP '..string.format('%.0f',o.TotalEHP or 0) end''')
def run(xml,st,label):
    x=xml; c={'d':st['d'],'a':st['a']}
    G.f_load(x,False); pre={k:G.f_get(k) for k in FIXED+list(CHOICE)}
    for k in FIXED:
        if pre[k]=='nil': G.f_set(k,True)
    l,rep=([],['nativo 0.28']) if os.environ.get('NOAFIN') else afinidades.lineas(x,{k.lower():v for k,v in st['a'].items()}); G.f_afin('\n'.join(l))
    t=tgt(st['d']); g=ev(); e0=err(t,g); chosen={}
    for p in range(2):
        for k in FIXED:
            best=(err(t,ev()),G.f_get(k))
            for o in (True,False):
                G.f_set(k,o); e=err(t,ev())
                if e<best[0]-1e-9: best=(e,str(o))
            G.f_set(k,str(best[1]).lower()=='true')
            if str(best[1]).lower()=='false': chosen[k]=False
        for k,opts in CHOICE.items():
            if pre[k] not in ('nil','None'): continue
            best=(err(t,ev()),G.f_get(k))
            for o in ['None']+opts:
                G.f_set(k,o); e=err(t,ev())
                if e<best[0]-1e-9: best=(e,o)
            G.f_set(k,best[1]); chosen[k]=best[1]
    g=ev(); print('R|',label,'err %.0f -> %.0f'%(e0,err(t,g)),'diff',diffs(t,g)); print('R| afin',rep)
    print('R| elecciones',{k:v for k,v in chosen.items() if v not in ('None','nil')})
    G.d_full(); print('R| DC motor (config export):',G.d_dc(),' poe.ninja:',st['sk'][0][1])
    return {k:v for k,v in chosen.items() if v not in ('None','nil')}
st=json.load(open('/home/claude/study/fem/stats.json'))
ch=run(open('/home/claude/study/fem/fem.xml').read(),st,'FEMBOY')
json.dump(ch,open('/home/claude/study/fem/elecciones.json','w'),ensure_ascii=False)
