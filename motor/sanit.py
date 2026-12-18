import re, sys, hashlib
for f in sys.argv[1:]:
    x = open(f, encoding='utf-8').read()
    x = re.sub(r'\n\s*Unique ID: [0-9a-f]{64}', '', x)
    x = re.sub(r'\s*<URL>.*?</URL>', '', x, flags=re.S)
    o = f.replace('.xml', '.drive.xml'); open(o, 'w', encoding='utf-8').write(x)
    print(hashlib.sha256(x.encode()).hexdigest(), o, len(x))
