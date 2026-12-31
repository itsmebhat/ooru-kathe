# python3 fullplan.py -> ../cutlist.md. Full video cut plan: every screen lasts 3.0 s at most, cuts land on word starts.
# (voice time, pictures in turn). The same picture twice = a different crop. x = still to be made.
import json,os
H=os.path.dirname(os.path.abspath(__file__)); W=[x for x in json.load(open(H+'/../voice/words.json')) if abs(x['s']-372.97)>.01]; MAX=3.0; MIN=1.0
from plan import SHOTS
M=[(31.42,'05 18'),(35.91,'05 06'),(37.93,'06 05'),(42.57,'07 10'),(46.95,'08'),(48.03,'07'),(49.51,'08'),(52.40,'25'),(55.52,'09'),(57.73,'09 28'),(60.52,'07 08'),(64.06,'10'),(66.92,'10 08'),(69.38,'20 10'),(72.30,'20'),(75.36,'08'),(77.88,'11'),(80.26,'12'),(84.32,'06'),(87.25,'12'),(90.32,'06'),(92.01,'12'),
(94.93,'13'),(98.74,'07 13'),(102.80,'14'),(105.50,'08'),(107.38,'14'),(110.26,'13 14'),(113.70,'15'),(119.21,'05 15'),(121.86,'15'),(123.24,'16'),(126.98,'16'),(129.02,'15 16'),(132.01,'02 16'),(134.89,'17'),(140.05,'05'),(142.33,'17 05'),(144.95,'17'),(147.21,'18'),(150.27,'18'),(153.53,'19'),(155.75,'20'),(158.05,'05 06'),
(163.01,'25'),(165.70,'25'),(168.05,'21'),(172.64,'21'),(175.18,'21 25'),(177.93,'25'),(179.94,'22'),(183.28,'22'),(185.66,'23'),(188.25,'23'),(191.61,'22 23'),(194.53,'24'),(197.18,'03'),(199.19,'24'),(202.18,'24 03'),(206.28,'25'),(208.89,'25'),(211.61,'25'),(213.47,'21'),(215.27,'03 24'),(217.55,'25'),(220.09,'25'),(222.61,'06 25'),(225.32,'24'),(226.77,'26'),(230.27,'26'),(233.27,'25'),(235.65,'01'),(236.89,'25'),(238.07,'06'),(239.41,'31'),
(240.91,'27'),(243.86,'27'),(245.40,'12'),(247.17,'27'),(250.05,'28'),(254.04,'22 23'),(258.77,'30'),(260.65,'29'),(264.72,'29'),(266.31,'29 02'),(270.37,'29'),(272.86,'25'),(275.18,'30'),(278.78,'30'),(281.28,'30 22'),
(287.02,'31'),(289.39,'31'),(295.32,'32'),(297.46,'32'),(298.96,'31 21'),(301.78,'33'),(304.53,'34'),(306.51,'34'),(308.53,'33'),(311.12,'35'),(313.20,'34 35'),(316.35,'01'),(317.41,'35'),(319.35,'35 36'),(321.74,'36'),(323.18,'24 25'),(325.74,'25'),(327.79,'06'),(330.58,'01'),(332.96,'26 01'),(337.36,'36'),(340.16,'01'),(343.27,'02 31'),
(347.27,'34 28'),(350.77,'28'),(353.58,'28'),(355.47,'28 04'),(358.85,'04'),(359.75,'37'),(361.85,'37 02'),(363.83,'04'),(366.50,'37'),(370.36,'04 37'),(373.8,'06'),(375.34,'05'),(377.75,'05 17'),(379.63,'05 02'),(382.33,'02'),(385.44,'05 06'),(388.02,'05'),(390.92,'05'),(393.36,'05 38'),(396.85,'14 40'),(401.00,'40'),
(403.82,'39'),(408.98,'39'),(414.55,'39'),(416.37,'39'),(420.68,'39 40'),(426.32,'31 07'),(430.32,'05 10'),(433.08,'40'),(436.76,'40'),(439.30,'40 02'),(442.07,'01'),(443.87,'02')]
END=446.70; DONE={f[:2] for f in os.listdir(H+'/../pictures') if f.endswith('.jpg')}; ws=[x['s']-.06 for x in W]
def split(a,b):                                  # fewest pieces, each MIN..MAX, cut on a word start, as even as possible
    P=[a]+[t for t in ws if a+.2<t<b-.2]+[b]; best={0:(0,0,None)}
    for j in range(1,len(P)):
        c=[(best[i][0]+1,best[i][1]+(P[j]-P[i])**2+(9 if P[j]-P[i]<MIN else 0),i) for i in range(j) if i in best and P[j]-P[i]<=MAX+1e-6]
        if c: best[j]=min(c)
    j=len(P)-1; o=[]
    if j not in best: n=int((b-a)//MAX)+1; return [a+(b-a)*i/n for i in range(n)]
    while j: j=best[j][2]; o.append(P[j])
    return o[::-1]
def full():
    out=[(s[1],s[0]) for s in SHOTS]; T=[31.375]+[t-.06 for t,_ in M[1:]]+[END]
    for i,(t,p) in enumerate(M):
        p=p.split(); q=split(T[i],T[i+1]); out+=[(c,p[k%len(p)]) for k,c in enumerate(q)]
    return out
if __name__=='__main__':
    S=full(); E=[s[0] for s in S[1:]]+[END]; seen={}; L=[]
    for (a,k),b in zip(S,E):
        assert b-a<=MAX+.02,(a,b,k); seen[k]=seen.get(k,0)+1; said=' '.join(x['w'] for x in W if a-.02<=x['s']<b-.02); L.append(f"| {int(a//60)}:{a%60:05.2f} | {b-a:.2f} | {k}{'' if k in DONE else ' x'} | {seen[k]} | {said} |")
    d=[b-a for (a,_),b in zip(S,E)]; miss=sorted({k for _,k in S}-DONE)
    head=f"# Cut list, full Kateel video\n\nGolden rule: a new screen every 3 seconds at most. {len(S)} screens, longest {max(d):.2f} s, average {sum(d)/len(d):.2f} s. x = picture not made yet ({len(miss)}: {', '.join(miss)}).\nUse = how many times that picture has been used; every use needs a different crop. 38 only cropped without the stone.\n\n| Start | Seconds | Picture | Use | Voice |\n|---|---|---|---|---|\n"
    open(H+'/../cutlist.md','w').write(head+'\n'.join(L)+'\n'); print(head[:420]); print('uses',dict(sorted(seen.items(),key=lambda x:-x[1]))); print('under 1 s',[(round(a,1),k) for (a,k),x in zip(S,d) if x<1]); print('unused',set('%02d'%i for i in range(1,41))-set(seen)); print('all times on a word', all(any(abs(t-.06-(x-.06))<.03 for x in [w['s'] for w in W]) for t,_ in M), [t for t,_ in M if not any(abs(t-w['s'])<.03 for w in W)])
