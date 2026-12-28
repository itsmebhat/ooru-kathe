import json,sys; sys.argv=['x','n']
exec(open('comp.py').read().split("if __name__")[0])
q=[]
for i,s in enumerate(S):
    if i: q.append(['whoosh',max(0,s[2]-.06),.45])
    for x in s[4]:
        if x[5]>0 and x[6]=='pop': q.append(['impact' if x[1]<230 else 'bass_impact',x[5],.55])
        elif x[5]>0: q.append(['pop',x[5],.5])
q+=[['bass_impact',A['accept'],1.0],['metallic_riser',A['has']-1.4,.5],['reveal',A['has']-.1,.9],['bell',A['lipi'],.45],['creak',A['lang'],.35],['click',A['twenty'],.8]]
json.dump(sorted(q,key=lambda v:v[1]),open('cues.json','w'))
