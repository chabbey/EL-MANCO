import sys,json,collections,traceback
sys.path.insert(0,'/home/claude/mp')
from mp.build import from_pob_xml
from mp import dano,datos,gemas
# Maldiciones que PoB pone en el enemigo (salida curseSlots, observada); mi motor elige por defecto las que más bajan resistencias
MALD_POB={'x_Lippe_CoW.xml':['Temporal Chains']}
OR=json.load(open('/home/claude/mp/oraculo/oraculo_pob.json'))
res=[];ign=[];nosop=collections.Counter()
for f,o in OR.items():
    try: b=from_pob_xml(open(f,encoding='utf-8',errors='ignore').read())
    except Exception: continue
    b.config['_phylactery']='pob'; b.config['_wither_golpes']='pob'; b.config['_banner_doble']='pob'; b.config['_etapas']='pob'; b.config['_ailment_crit_global']='pob'; b.config['_flam_vel']='pob'
    for k,v in MALD_POB.items():
        if f.endswith(k): b.config['_maldiciones']=v
    g=b.grupo_principal
    if g>=len(b.gemas) or not b.gemas[g]['gemas']: continue
    main=[x for x in b.gemas[g]['gemas'] if x['on'] and not datos.skills().get(dano.skill_de(x) or '',{}).get('is_support')]
    if not main: continue
    main=[main[min(len(main),b.gemas[g].get('activa',1))-1]]
    nm=main[0]['nombre']; sk=[dano.skill_de(main[0])] if dano.skill_de(main[0]) else None
    if not sk: nosop[nm+' (sin datos)']+=1; continue
    tipos=datos.skills()[sk[0]]['active_skill']['types']
    es_h='Spell' in tipos and 'Attack' not in tipos
    if 'Attack' not in tipos and not es_h: nosop['otro: '+nm]+=1; continue
    if o.get('TotalDot') and not o.get('TotalDPS'):
        # DoT propio de la skill (PoB muestra el stat set de DoT)
        b.config['_redondeo']='pob'; b.config['_inevitable']='pob'; b.config['_coste_vida']='pob'
        try:
            rd=dano.dps_dot(b,g)
            if rd: res.append((f.replace('/home/claude/study/','')[:42],b.asc,nm+' (DoT)',rd['dot'],o['TotalDot'],0,0)); continue
        except Exception as e: nosop['error DoT %s: %s'%(nm,repr(e)[:60])]+=1; continue
    if es_h and (o.get('SkillTriggerRate') or not o.get('TotalDPS')): nosop['hechizo activado o sin DPS: '+nm]+=1; continue
    try:
        if es_h:
            b.config['_redondeo']='pob'; b.config['_inevitable']='pob'; b.config['_coste_vida']='pob'
            if o.get('PowerChargesMax') is not None: b.config['_cargas_poder']=o['PowerChargesMax']  # máximo que usa PoB (su árbol)
            r=dano.dps_hechizo(b,g); r['velocidad']=r['vel']
        else:
            r=dano.dps_eviscerate(b,g) if nm=='Eviscerate' else dano.dps(b,g)
    except Exception as e:
        nosop['error %s: %s'%(nm,repr(e)[:60])]+=1; continue
    res.append((f.replace('/home/claude/study/','')[:42],b.asc,nm,r['dps'],o.get('TotalDPS',0),r['velocidad'],o.get('Speed',0)))
    if o.get('IgniteDPS') and r.get('ignite'): ign.append((f.replace('/home/claude/study/','')[:42],nm,r['ignite']['dps'],o['IgniteDPS']))
ok=sum(1 for x in res if x[4] and abs(x[3]-x[4])<=0.02*x[4])
print('medidas',len(res),'dentro de ±2%',ok)
for x in res: print('%-42s %-18s %-16s mio %12.0f PoB %12.0f (%+.1f%%) vel %.3f/%.3f'%(x[0],x[1],x[2],x[3],x[4],100*(x[3]/x[4]-1) if x[4] else 0,x[5],x[6]))
oki=sum(1 for x in ign if abs(x[2]-x[3])<=0.02*x[3])
print('ignite medidas',len(ign),'dentro de ±2%',oki)
for x in ign: print('IGN %-42s %-16s mio %12.0f PoB %12.0f (%+.1f%%)'%(x[0],x[1],x[2],x[3],100*(x[2]/x[3]-1)))
print('no soportadas:',nosop.most_common(25))
