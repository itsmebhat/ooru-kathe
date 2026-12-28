# python3 -I gnani_clone_decode.py <saved zapier result> <out.mp3>
import json,sys,base64
d,_=json.JSONDecoder().raw_decode(open(sys.argv[1]).read()); x=d['results']['data'].get('data') or d['results']['data']
if 'audio_base64' not in x: sys.exit(str(x)[:400])
open(sys.argv[2],'wb').write(base64.b64decode(x['audio_base64'])); print('bytes',x['audio_bytes'])
