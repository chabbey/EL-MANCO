# ORÁCULO: usa PoB SOLO para sacar estadísticas de salida de builds de referencia
import sys,glob,json,re,os,hashlib
exec(open('/home/claude/study/fem/sl4.py').read().split("SK=re.findall")[0])
eng.rt.execute(r'''function z_dump()
 local o=build.calcsTab.mainOutput local t={}
 for k,v in pairs(o) do if type(v)=='number' then t[#t+1]=k..'\t'..string.format('%.6g',v) elseif type(v)=='boolean' then t[#t+1]=k..'\t'..(v and '1' or '0') end end
 local s=build.spec
 t[#t+1]='__class\t'..tostring(s.curClassName)..'|'..tostring(s.curAscendClassName)
 t[#t+1]='__level\t'..tostring(build.characterLevel)
 return table.concat(t,'\n') end''')
files=sorted(set(f for f in glob.glob('/home/claude/study/**/*.xml',recursive=True) if os.path.getsize(f)>20000))
seen=set(); out={}
for f in files:
    x=open(f,encoding='utf-8',errors='ignore').read()
    h=hashlib.md5(x.encode()).hexdigest()
    if h in seen: continue
    seen.add(h)
    try:
        x=re.sub(r"<Skill ([^>]*?)enabled=\"true\"",r"<Skill \1enabled=\"false\"",x); G.f_load(x,False); s=G.z_dump()
    except Exception as e:
        print('R|FAIL',f,str(e)[:80],flush=True); continue
    d={}
    for ln in s.split('\n'):
        k,v=ln.split('\t',1); d[k]=v if k.startswith('__') else float(v)
    out[f]=d; print('R|',f,d['__class'],len(d),flush=True)
json.dump(out,open('/home/claude/mp/oraculo/oraculo_sin_skills.json','w'))
print('R|total',len(out))
