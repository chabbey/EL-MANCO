import re,sys,pathlib
root=pathlib.Path(sys.argv[1])
OPEN={')':'(',']':'['}
def start_of(s,i):
    j=i-1
    while j>=0:
        c=s[j]
        if c in ')]':
            depth=0; k=j
            while k>=0:
                if s[k] in ')]': depth+=1
                elif s[k] in '([': 
                    depth-=1
                    if depth==0: break
                k-=1
            j=k-1; continue
        if c.isalnum() or c in '_.:': j-=1; continue
        break
    return j+1
n=0
for f in root.rglob('*.lua'):
    s=f.read_text(encoding='utf-8',errors='surrogateescape')
    if '?.' not in s: continue
    out=s; changed=True
    while True:
        m=re.search(r'\?\.(:?)',out)
        # skip occurrences inside strings/comments roughly: require previous char be ident/)/]
        if not m: break
        i=m.start()
        if not (out[i-1].isalnum() or out[i-1] in '_)]'):
            out=out[:i]+'\x00'+out[i+1:]; continue
        st=start_of(out,i); expr=out[st:i]
        if m.group(1)==':':
            mm=re.match(r'\?\.:(\w+)\(\)',out[i:])
            rep='(function(__t) if __t then return __t:%s() end end)(%s)'%(mm.group(1),expr)
            out=out[:st]+rep+out[i+len(mm.group(0)):]
        elif out[i+2]=='[':
            out=out[:st]+'('+expr+' or {})'+out[i+2:]
        else:
            out=out[:st]+'('+expr+' or {}).'+out[i+2:]
        n+=1
    out=out.replace('\x00','?')
    f.write_text(out,encoding='utf-8',errors='surrogateescape')
print('reemplazos',n)
