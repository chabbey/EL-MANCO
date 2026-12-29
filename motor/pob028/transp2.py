import re,sys,pathlib
KW=set('and break do else elseif end false for function goto if in local nil not or repeat return then true until while'.split())
def tokens(s):
    i=0;n=len(s)
    while i<n:
        c=s[i]
        if s.startswith('--',i):
            m=re.match(r'--\[(=*)\[',s[i:])
            if m: j=s.find(']'+m.group(1)+']',i); i=(j+len(m.group(1))+2) if j>=0 else n
            else:
                j=s.find('\n',i); i=n if j<0 else j
            continue
        if c in '"\'':
            j=i+1
            while j<n and s[j]!=c:
                if s[j]=='\\': j+=1
                j+=1
            i=j+1; continue
        m=re.match(r'\[(=*)\[',s[i:])
        if m:
            j=s.find(']'+m.group(1)+']',i); i=(j+len(m.group(1))+2) if j>=0 else n; continue
        m=re.match(r'[A-Za-z_]\w*',s[i:])
        if m:
            yield (i,m.group(0)); i+=len(m.group(0)); continue
        i+=1
def fix_continue(s):
    stack=[]; ins=[]; reps=[]; pend_loop=False; k=0
    prev=None
    for pos,w in tokens(s):
        if w in ('for','while'): stack.append(['loop',None]); pend_loop=True
        elif w=='do':
            if pend_loop: pend_loop=False
            else: stack.append(['do',None])
        elif w=='repeat': stack.append(['repeat',None])
        elif w in ('function','if'): stack.append([w,None])
        elif w in ('end','until'):
            b=stack.pop() if stack else None
            if b and b[1]: ins.append((pos,'::%s:: '%b[1]))
        elif w=='continue' and prev!='goto' and not s[pos-2:pos]=='::':
            for b in reversed(stack):
                if b[0] in ('loop','repeat'):
                    if not b[1]: k+=1; b[1]='__cont%d'%k
                    reps.append((pos,len(w),'goto %s'%b[1])); break
                if b[0]=='function': break
        prev=w
    ed=[(p,0,t) for p,t in ins]+reps
    for p,l,t in sorted(ed,key=lambda e:-e[0]): s=s[:p]+t+s[p+l:]
    return s,len(reps)
LV=r'([A-Za-z_]\w*(?:(?:\.[A-Za-z_]\w*)|(?:\[[^\]\n]*\]))*)'
def mask(l):
    out=[];i=0;n=len(l)
    while i<n:
        c=l[i]
        if c in '"\'':
            j=i+1
            while j<n and l[j]!=c:
                if l[j]=='\\': j+=1
                j+=1
            out.append('\x01'*(min(j+1,n)-i)); i=j+1; continue
        if l.startswith('--',i): out.append('\x02'*(n-i)); break
        out.append(c); i+=1
    return ''.join(out)
def fix_line(l):
    m=mask(l)
    m2=re.sub(r'(^\s*|\bthen\s+|\bdo\s+|;\s*)const\s+',lambda mm: mm.group(1)+'local ',m)
    if m2!=m:
        # apply same edit to original: replace 'const ' at same positions
        res=[];i=0
        for mm in re.finditer(r'(^\s*|\bthen\s+|\bdo\s+|;\s*)const\s+',m):
            st=mm.start()+len(mm.group(1)); res.append(l[i:st]+'local '); i=mm.end()
        res.append(l[i:]); l=''.join(res); m=mask(l)
    pat=re.compile(LV+r'\s*(\+|-|\*|/|\.\.)=(?!=)\s*')
    while True:
        mm=pat.search(m)
        if not mm: break
        lv,op=mm.group(1),mm.group(2)
        rs=mm.end()
        t=re.search(r'\s+(?:end|elseif|else)\b|;',m[rs:])
        re_=rs+(t.start() if t else len(m[rs:].rstrip('\x02').rstrip()))
        rhs=l[rs:re_]
        repl='%s = %s %s (%s)'%(lv,lv,op,rhs.rstrip())
        l=l[:mm.start()]+repl+l[re_:]; m=mask(l)
    return l
def fix_lambda(s):
    k=0
    while True:
        m=re.search(r'\|([\w\s,\.]*)\|\s*->\s*',s)
        if not m: break
        i=m.end(); depth=0; j=i
        while j<len(s):
            c=s[j]
            if c in '({[': depth+=1
            elif c in ')}]':
                if depth==0: break
                depth-=1
            elif c==',' and depth==0: break
            elif c=='\n' and depth==0: break
            j+=1
        expr=s[i:j].rstrip()
        s=s[:m.start()]+'function(%s) return %s end'%(m.group(1),expr)+s[j:]; k+=1
    return s
root=pathlib.Path(sys.argv[1]); tot=0
for f in root.rglob('*.lua'):
    s=f.read_text(encoding='utf-8',errors='surrogateescape'); o=s
    if re.search(r'(\+|-|\*|/|\.\.)=(?!=)|\bconst\s|\bcontinue\b|->',s):
        lines=s.split('\n'); s='\n'.join(fix_line(l) if re.search(r'(\+|-|\*|/|\.\.)=(?!=)|\bconst\s',l) and not l.strip().startswith('--') else l for l in lines)
        s,nc=fix_continue(s)
    if '->' in s: s=fix_lambda(s)
    if s!=o: f.write_text(s,encoding='utf-8',errors='surrogateescape'); tot+=1
print('archivos cambiados',tot)
