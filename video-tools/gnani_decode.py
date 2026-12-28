# python3 -I gnani_decode.py <saved zapier result> <out.mp3> : joins base64 audio chunks from Gnani /tts/sse
import json,sys,base64,re
t=open(sys.argv[1]).read(); d,_=json.JSONDecoder().raw_decode(t[t.index('{'):])
r=d['results'][0]['response']; b=r['body']; b=b if isinstance(b,str) else json.dumps(b)
print(r['status'],len(b)); out=b''
for l in b.splitlines():
    if not l.startswith('data:'):
        if l.strip() and not l.startswith('event'): print('?',l[:120])
        continue
    try: j=json.loads(l[5:])
    except Exception: print('raw',l[:120]); continue
    if not out: print({k:(str(v)[:60]) for k,v in j.items()} if isinstance(j,dict) else str(j)[:80])
    s=next((v for k,v in j.items() if isinstance(v,str) and len(v)>200 and re.fullmatch(r'[A-Za-z0-9+/=\s]+',v)),None) if isinstance(j,dict) else None
    if s: out+=base64.b64decode(s)
open(sys.argv[2],'wb').write(out); print('bytes',len(out))
