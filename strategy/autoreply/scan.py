# Run in the Composio workbench. Set MODE ('new' = latest 2 reels, 'full' = last 50 posts + Facebook) and CUT (UTC iso) before exec.
import io,contextlib,json
from concurrent.futures import ThreadPoolExecutor
IG='17841417608917706'; PG='1467259009804450'
def cap(s,a):
    try:
        r,e=run_composio_tool(s,a,account='instagram_leap-medina') if s.startswith('INSTAGRAM') else run_composio_tool(s,a); return ((r or {}).get('data') or {}) if not e else {'ERR':str(e)[:200]}
    except Exception as x: return {'ERR':str(x)[:200]}
un=lambda c:(c.get('from') or {}).get('username') or c.get('username') or '?'
def pull(m):
    out=[];af=None;err=None
    for _ in range(6):
        a={'ig_media_id':m['id'],'limit':50,'fields':'id,text,timestamp,from,username,parent_id'}
        if af:a['after']=af
        d=cap('INSTAGRAM_GET_IG_MEDIA_COMMENTS',a); err=err or d.get('ERR'); x=d.get('data') or []; out+=x
        af=((d.get('paging') or {}).get('cursors') or {}).get('after')
        if not af or not x or x[-1]['timestamp']<CUT[:10]: break
    return m,out,err
def fbpull(p):
    d=cap('FACEBOOK_GET_COMMENTS',{'object_id':p['id'],'limit':50}); return p,d.get('data') or [],d.get('ERR')
with contextlib.redirect_stdout(io.StringIO()):
    q=cap('INSTAGRAM_GET_IG_USER_MEDIA',{'ig_user_id':IG,'limit':50 if MODE=='full' else 2,'fields':'id,caption,timestamp,permalink'}); MM=q.get('data') or []
    with ThreadPoolExecutor(8) as ex: R=list(ex.map(pull,MM))
    FB=[]
    if MODE=='full':
        ps=cap('FACEBOOK_GET_PAGE_POSTS',{'page_id':PG,'limit':12}).get('data') or []
        with ThreadPoolExecutor(6) as ex: FB=list(ex.map(fbpull,ps))
al={}
for m,o,e in R:
    for c in o: c['m']=(m.get('caption') or '')[:30].replace('\n',' '); al[c['id']]=c
print('posts',len(MM),'comments',len(al),'errors',[e for _,_,e in R if e][:2],q.get('ERR'))
n=0
for c in sorted(al.values(),key=lambda c:c['timestamp']):
    u=un(c)
    if c['timestamp']<=CUT or u in('oorukathe','bijujoze'): continue
    root=c.get('parent_id') or c['id']
    if any(un(x)=='oorukathe' and x['timestamp']>c['timestamp'] and (x.get('parent_id')==root) and '@'+u in (x.get('text') or '') for x in al.values()): continue
    n+=1; print(c['timestamp'][11:16],'id',c['id'],'reply_to',root,'|',c['m'],'|',u,'|',(c.get('text') or '')[:500])
    if c.get('parent_id'):
        for x in sorted([y for y in al.values() if (y['id']==root or y.get('parent_id')==root) and y['timestamp']<c['timestamp']],key=lambda y:y['timestamp'])[-2:]: print('      ctx',un(x),(x.get('text') or '')[:200])
print('UNHANDLED',n)
for p,o,e in FB:
    if e: print('FBERR',p['id'],e[:100])
    for c in o:
        if c.get('created_time','')>CUT and str((c.get('from') or {}).get('id'))!=PG: print('FB',p['id'],c.get('id'),c.get('created_time'),(c.get('from') or {}).get('name'),'|',(c.get('message') or '')[:400])
def reply(P):
    with contextlib.redirect_stdout(io.StringIO()): out=[(i,cap('INSTAGRAM_POST_IG_COMMENT_REPLIES',{'ig_comment_id':i,'message':t})) for i,t in P]
    for i,r in out: print(i,r.get('id') or r)
