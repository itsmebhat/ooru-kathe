# python3 get.py < list : "num job tail" -> pic/num.png
import sys,base64,json,urllib.request
CO='009a846f-574d-43dc-8e49-fec6d93af905'
for l in sys.stdin:
    if not l.strip(): continue
    n,j,t=l.split()
    head='{"co":"%s","j":"%s","u":"gs://porter-mcp-higgsfield-prod/%s/%s'%(CO,j,CO,j)
    assert len(head)%3==0,len(head)
    u='https://mcp.portermetrics.com/creative/asset/'+base64.b64encode(head.encode()).decode()+t
    try:
        d=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'curl/8'}),timeout=60).read(); open(f'pic/{n}.png','wb').write(d); print(n,len(d))
    except Exception as e: print(n,e)
    open('jobs.txt','a').write(f'{n} {j} {t}\n')
