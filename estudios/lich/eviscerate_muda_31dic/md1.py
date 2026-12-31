exec(open('/home/claude/study/fem/sl4.py').read().split("SK=re.findall")[0])
X=open('/home/claude/study/muda/m.xml').read()
eng.rt.execute(r'''function z_lin() local s='' for i,g in ipairs(build.skillsTab.socketGroupList) do for _,gm in ipairs(g.gemList) do local gd=gm.gemData if gd and gd.grantedEffect then local lin=gd.grantedEffect.isLineage and ' [LINEAGE]' or '' s=s..i..': '..tostring(gm.nameSpec)..' L'..tostring(gm.level)..'q'..tostring(gm.quality)..(gm.corruptLevel and gm.corruptLevel~=0 and ' c'..tostring(gm.corruptLevel) or '')..lin..'\n' end end end return s end''')
G.f_load(X,False); json.loads(G.m_all()); print('R| motor:',G.mo()); print(G.z_gl()); print(G.z_lin())
it=items(X); sm=slotmap(X)
cl=lambda t:' / '.join(re.sub(r'\{[^}]*\}','',l.strip()) for l in t.split('\n') if l.strip() and not l.strip().startswith(('Unique ID','Prefix','Suffix','<Mod','Item Level','LevelReq','Implicits','Catalyst','Crafted','Selected','Radius','Limited')))
for s in ['Weapon 1','Weapon 2','Weapon 1 Swap','Weapon 2 Swap','Helmet','Body Armour','Gloves','Boots','Belt','Amulet','Ring 1','Ring 2']:
    if s in sm and sm[s]!='0': print('I|',s,':',cl(it[sm[s]]))
for i,n in re.findall(r'<Socket itemId="(\d+)" nodeId="(\d+)"/>',X): print('J|',n,':',cl(it[i]))
