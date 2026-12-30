import json,sys; sys.argv=['x','n']
exec(open('full.py').read().split("if __name__")[0])
q=[]
for i,s in enumerate(S):
    if i: q.append(['whoosh',max(0,s[2]-.06),.45])
    for x in s[4]:
        if x[5]>0 and x[6]=='pop': q.append(['impact' if x[1]<230 else 'bass_impact',x[5],.55])
        elif x[5]>0: q.append(['pop',x[5],.5])
q+=[['metallic_riser',46.7,.4],['reveal',48.04,.8],['metallic_riser',66.2,.4],['reveal',67.94,.9],['reveal',57.34,.4]]
json.dump(sorted(q,key=lambda v:v[1]),open('cues.json','w')); print(len(q))
