exec(open('/home/claude/study/fem/sl1.py').read().split("G.f_load(S")[0])
eng.rt.execute(r'''function tdps() local o=build.calcsTab.mainOutput return (o.TotalDPS or 0) end
function gofft(i) build.skillsTab.socketGroupList[i].enabled=false end
function gemoff(i,j) build.skillsTab.socketGroupList[i].gemList[j].enabled=false end
function z_gl() local s='' for i,g in ipairs(build.skillsTab.socketGroupList) do local t={} for j,gm in ipairs(g.gemList) do t[#t+1]=j..':'..(gm.nameSpec or '?') end s=s..i..(g.enabled and '' or '(OFF)')..' ['..tostring(g.slot)..'] '..table.concat(t,', ')..'\n' end return s end
function z_spres() local s='' for _,a in ipairs(build.calcsTab.mainEnv.player.activeSkillList) do local r=a.skillData and (a.skillData.SpiritReservationFlat or a.skillData.spiritReservationFlat) local o=a.output or {} local v=o.SpiritReservedBase or o.SpiritReserved if v and v>0 then s=s..a.activeEffect.grantedEffect.name..'='..tostring(math.floor(v))..' ' end end return s end
function z_cfg() local t={} for k,v in pairs(build.configTab.input) do t[#t+1]=k..'='..tostring(v) end table.sort(t) return table.concat(t,'; ') end''')
def run(f=None):
    G.f_load(S,False)
    if f: f()
    try:
        d=json.loads(G.m_all()); d['dc']=float(G.tdps())
    except Exception as e:
        d={'dc':0,'TotalEHP':0,'SpiritUnreserved':'err','Mana':0}
    return d
b=run()
def L(lab,d): print('R|%-58s DC %6.2fM (%+6.1f%%) EHP %6d spirit %4s maná %5d'%(lab,d['dc']/1e6,(d['dc']/b['dc']-1)*100,d['TotalEHP'],d['SpiritUnreserved'],d['Mana']))
L('BASE',b)
n=len(G.z_gl().strip().split('\n'))
names=[l.split(' ',2)[2] if len(l.split(' ',2))>2 else l for l in G.z_gl().strip().split('\n')]
for i in range(1,n+1):
    L('sin grupo %d: %s'%(i,names[i-1][:45]),run(lambda i=i:G.gofft(i)))
