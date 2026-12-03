import json,sys,time,urllib.parse,subprocess
UA="OoruKathe/1.0 (https://instagram.com/oorukathe; reel research)"
def get(url):
    for t in range(5):
        r=subprocess.run(['curl','-s','-A',UA,'--max-time','40',url],capture_output=True)
        try: return json.loads(r.stdout)
        except: time.sleep(4+t*4)
    return None
def search(q,n=10):
    d=get("https://commons.wikimedia.org/w/api.php?action=query&list=search&srnamespace=6&format=json&srlimit=%d&srsearch=%s"%(n,urllib.parse.quote(q)))
    return [x['title'] for x in d['query']['search']] if d else []
def info(titles,width=2000):
    d=get("https://commons.wikimedia.org/w/api.php?action=query&prop=imageinfo&iiprop=url|size|extmetadata&iiurlwidth=%d&format=json&titles=%s"%(width,urllib.parse.quote("|".join(titles))))
    out=[]
    for p in d['query']['pages'].values():
        ii=p['imageinfo'][0]; em=ii.get('extmetadata',{})
        out.append(dict(title=p['title'],url=ii.get('thumburl') or ii['url'],w=ii['width'],h=ii['height'],lic=em.get('LicenseShortName',{}).get('value'),artist=em.get('Artist',{}).get('value','')[:80]))
    return out
def dl(url,out):
    for t in range(5):
        subprocess.run(['curl','-sL','-A',UA,'--max-time','120','-o',out,url])
        if b'html' not in open(out,'rb').read(200).lower(): return True
        time.sleep(5+t*5)
    return False
if __name__=="__main__":
    cmd=sys.argv[1]
    if cmd=="search":
        for q in sys.argv[2:]:
            print("==",q); [print(t) for t in search(q)]; time.sleep(2)
