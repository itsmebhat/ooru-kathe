import parselmouth,numpy as np,sys,subprocess,os,tempfile
from parselmouth.praat import call
def m(f):
    t=tempfile.mktemp('.wav'); subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','1','-ar','24000',t]); s=parselmouth.Sound(t); os.remove(t)
    p=s.to_pitch_ac(time_step=.005,pitch_floor=75,pitch_ceiling=400); pp=call([s,p],'To PointProcess (cc)')
    j=call(pp,'Get jitter (local)',0,0,.0001,.02,1.3)*100; sh=call([s,pp],'Get shimmer (local)',0,0,.0001,.02,1.3,1.6)*100
    h=call(s.to_harmonicity_cc(.01,75,.1,1),'Get mean',0,0); f0=p.selected_array['frequency']; seg=[];cur=[]
    for x in f0:
        if x>0: cur.append(12*np.log2(x/100))
        else:
            if len(cur)>=40: seg.append(np.array(cur))
            cur=[]
    if len(cur)>=40: seg.append(np.array(cur))
    tr=[]
    for g in seg:
        k=np.ones(25)/25; low=np.convolve(np.pad(g,12,'edge'),k,'valid'); hf=g-low; hf=np.convolve(np.pad(hf,2,'edge'),np.ones(5)/5,'valid'); tr.append((hf.std(),len(g)))
    w=sum(a*b for a,b in tr)/max(1,sum(b for _,b in tr)); med=np.median(f0[f0>0]); breaks=len(seg)/s.duration
    # octave/pitch jumps per second of voiced
    d=np.abs(np.diff(12*np.log2(np.where(f0>0,f0,np.nan)/100))); jumps=np.nansum(d>1.5)/((f0>0).sum()*.005)
    return dict(jitter=round(j,2),shimmer=round(sh,1),hnr=round(h,1),tremor_st=round(float(w),3),jumps=round(float(jumps),2),pitch=round(float(med)))
if __name__=='__main__':
    for f in sys.argv[1:]: print(os.path.basename(f)[:46].ljust(46),m(f))
