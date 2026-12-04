import numpy as np, soundfile as sf, sys, json
# Fröhlicher Werbe-Comedy-Beat: Ukulele-Strums, Glockenspiel-Hook, Pfeif-Lead, Claps, 124 BPM, Dur
SR=48000; DUR=float(sys.argv[1]); OUT=sys.argv[2]; ev=json.loads(sys.argv[3])
rng=np.random.default_rng(21); n=int(DUR*SR)
mix=np.zeros(n); sfx=np.zeros(n)
def add(buf,sig,start,g=1.0):
    i=int(start*SR)
    if i>=n: return
    s=sig
    if i<0: s=s[-i:]; i=0
    j=min(n,i+len(s)); buf[i:j]+=g*s[:j-i]
def midi(m): return 440*2**((m-69)/12)
def ks(f,L=0.4,damp=0.995,bright=0.6):
    N=max(2,int(SR/f)); buf=rng.uniform(-1,1,N); out=np.zeros(int(L*SR))
    for k in range(1,N): buf[k]=bright*buf[k]+(1-bright)*buf[k-1]
    for i in range(len(out)): out[i]=buf[i%N]; buf[i%N]=damp*0.5*(buf[i%N]+buf[(i+1)%N])
    return out
def uke(chord,L=0.35,down=True,a=0.12):
    s=np.zeros(int((L+0.05)*SR)); ns=chord if down else chord[::-1]
    for k,m in enumerate(ns):
        p=ks(midi(m),L,0.993,0.7); i=int(k*0.012*SR); s[i:i+len(p)]+=p[:len(s)-i]
    return a*s
def glock(f,L=0.6,a=0.12):
    x=np.arange(int(L*SR))/SR; return a*(np.sin(2*np.pi*f*x)+0.3*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*8))*np.exp(-x*4.5)
def whistle(f,L,a=0.07):
    x=np.arange(int(L*SR))/SR; vib=1+0.012*np.sin(2*np.pi*5.5*x)
    s=np.sin(2*np.pi*np.cumsum(f*vib)/SR)+0.02*rng.standard_normal(len(x))
    env=np.minimum(1,x/0.03)*np.minimum(1,(L-x)/0.05); return a*s*env
def kick(a=0.6):
    L=int(0.22*SR); x=np.arange(L)/SR; f=55+90*np.exp(-x*40); return a*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*16)
def clap(a=0.2):
    L=int(0.15*SR); x=np.arange(L)/SR; s=rng.standard_normal(L)
    e=np.exp(-x*40)+0.6*(x>0.01)*np.exp(-np.maximum(0,x-0.01)*40)+0.5*(x>0.02)*np.exp(-np.maximum(0,x-0.02)*25)
    return a*np.convolve(s*e,np.ones(4)/4,'same')
def shaker(a=0.03):
    L=int(0.06*SR); x=np.arange(L)/SR; s=np.diff(np.concatenate([[0],rng.standard_normal(L)])); return a*s*np.sin(np.pi*x/0.06)
def bassn(f,L,a=0.35):
    x=np.arange(int(L*SR))/SR; s=np.sin(2*np.pi*f*x)+0.3*np.sin(4*np.pi*f*x); return a*s*np.exp(-x*3)*np.minimum(1,x/0.005)
bpm=124; b=60/bpm; bar=4*b
CH=[[60,64,67,72],[55,59,62,67],[57,60,64,69],[53,57,60,65]]   # C G Am F
BS=[36,43,45,41]
MEL=[(0,76,0.5),(0.5,79,0.5),(1,81,0.5),(1.5,79,0.5),(2,76,1.0),(3,74,0.5),(3.5,72,0.5),
     (4,74,0.5),(4.5,76,0.5),(5,79,1.0),(6,77,0.5),(6.5,76,0.5),(7,74,1.0)]
t=0.0; k=0
while t<DUR:
    ch=CH[k%4]
    for s in range(8):
        tt=t+s*b/2
        if tt>=DUR: break
        add(mix,uke(ch,0.3,s%2==0),tt)
        if s in (0,4): add(mix,kick(),tt)
        if s in (2,6): add(mix,clap(),tt)
        add(mix,shaker(0.035 if s%2 else 0.02),tt)
        if s in (0,3,4,6): add(mix,bassn(midi(BS[k%4]),b*0.9),tt)
    # Melodie: Glockenspiel in Takt 1+2, Pfeifen in Takt 3+4 (8-Takt-Zyklus)
    ph=k%4
    for (bt,m,dl) in MEL:
        if ph in (0,1) and (bt<4)==(ph==0):
            add(mix,glock(midi(m)),t+(bt%4)*b)
        if ph in (2,3) and (bt<4)==(ph==2):
            add(mix,whistle(midi(m),dl*b*0.95),t+(bt%4)*b)
    t+=bar; k+=1
mix=np.tanh(mix*1.3)*0.7
fd=int(0.9*SR); mix[-fd:]*=np.linspace(1,0,fd); mix[:int(0.05*SR)]*=np.linspace(0,1,int(0.05*SR))
def pop():
    L=int(0.12*SR); x=np.arange(L)/SR; f=900*np.exp(-x*25)+300; return 0.35*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*30)
def whoosh():
    L=int(0.6*SR); x=np.arange(L)/SR; s=rng.standard_normal(L); out=np.zeros(L); a=0
    for i in range(L):
        c=0.02+0.25*np.sin(np.pi*x[i]/0.6); a+=c*(s[i]-a); out[i]=a
    return 0.25*out*np.sin(np.pi*x/0.6)
def ding():
    L=int(0.6*SR); x=np.arange(L)/SR; return 0.09*(np.sin(2*np.pi*1318.5*x)+0.6*np.sin(2*np.pi*1760*x)*(x>0.08))*np.exp(-x*5)
def wahwah():
    out=[]
    for k,(m,L) in enumerate(((58,0.15),(57,0.15),(56,0.15),(55,0.36))):
        x=np.arange(int(L*SR))/SR; f=midi(m)*(1+(0.03*np.sin(2*np.pi*6*x) if k==3 else 0*x))
        s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.5+np.sin(2*np.pi*np.cumsum(f)/SR)
        s=np.convolve(s,np.ones(30)/30,'same'); out.append(0.12*s*np.minimum(1,x/0.02)*np.minimum(1,(L-x)/0.08))
    return np.concatenate(out)
def rimshot():
    L=int(0.9*SR); out=np.zeros(L)
    def sn(a,st):
        l=int(0.18*SR); x=np.arange(l)/SR; s=a*(rng.standard_normal(l)*np.exp(-x*25)+0.5*np.sin(2*np.pi*190*x)*np.exp(-x*20)); i=int(st*SR); out[i:i+l]+=s[:L-i]
    sn(0.25,0.0); sn(0.3,0.16)
    l=int(0.7*SR); x=np.arange(l)/SR; cym=np.diff(np.concatenate([[0],rng.standard_normal(l)]))*0.18*np.exp(-x*5); i=int(0.32*SR); out[i:i+l]+=cym[:L-i]
    k=int(0.16*SR); kx=np.arange(int(0.2*SR))/SR; out[k:k+len(kx)]+=0.5*np.sin(2*np.pi*np.cumsum(55+80*np.exp(-kx*40))/SR)*np.exp(-kx*15)
    return out
def roomtone():
    s=rng.standard_normal(n); b=np.convolve(s,np.ones(40)/40,'same'); return 0.004*b
def fah():
    a,sr=sf.read("fah.wav"); return a.mean(1) if a.ndim>1 else a
def snort():
    L=int(0.55*SR); x=np.arange(L)/SR; s=np.zeros(L)
    for k,(t0,dur,f0) in enumerate(((0,0.16,95),(0.2,0.14,110),(0.36,0.18,85))):
        i=int(t0*SR); l=int(dur*SR); xx=np.arange(l)/SR
        nz=rng.standard_normal(l); am=0.5+0.5*np.sign(np.sin(2*np.pi*f0*xx))
        b=np.convolve(nz*am,np.ones(12)/12,'same'); env=np.sin(np.pi*xx/dur)**0.7
        s[i:i+l]+=0.55*b*env
    return s
def boing():
    L=int(0.4*SR); x=np.arange(L)/SR; f=300+250*np.exp(-x*6)*np.sin(2*np.pi*9*x); return 0.18*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*6)
def crash():
    L=int(0.8*SR); x=np.arange(L)/SR; s=rng.standard_normal(L)*np.exp(-x*6)*0.35; k=int(0.25*SR); s[:k]+=0.6*np.sin(2*np.pi*np.cumsum(60+80*np.exp(-x[:k]*30))/SR)*np.exp(-x[:k]*12); return s
def pigfx():
    a,sr=sf.read("pig.wav"); a=(a.mean(1) if a.ndim>1 else a); return 2.6*a/max(1e-6,np.abs(a).max())
def laugh():
    a,sr=sf.read("laugh.wav"); a=(a.mean(1) if a.ndim>1 else a); return 1.6*a/max(1e-6,np.abs(a).max())
def scratch():
    L=int(0.35*SR); x=np.arange(L)/SR; f=900*np.exp(-x*9)+150
    s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.25+rng.standard_normal(L)*0.25
    s=np.convolve(s,np.ones(6)/6,'same'); return 0.45*s*np.minimum(1,x/0.01)*np.exp(-x*5)
def boom():
    L=int(1.1*SR); x=np.arange(L)/SR; f=46*(1+0.6*np.exp(-x*30))
    ph=2*np.pi*np.cumsum(f)/SR; s=np.sin(ph)+0.45*np.sin(2*ph)+0.2*np.sin(3*ph)
    env=np.minimum(1,x/0.004)*np.exp(-x*2.6); click=np.exp(-x*400)*rng.standard_normal(L)*0.3
    return 1.1*np.tanh(1.6*(s*env))+click
def laughs():
    a,sr=sf.read("laugh.wav"); a=(a.mean(1) if a.ndim>1 else a); return 0.9*a/max(1e-6,np.abs(a).max())
def duun():
    L=int(0.47*SR); x=np.arange(L)/SR; f0=45.0
    s=sum((1.0/k)*np.sin(2*np.pi*f0*k*x+k) for k in range(1,24))
    s=np.tanh(2.2*s)+0.15*np.sin(2*np.pi*f0*7*x)
    env=np.minimum(1,x/0.006)*np.minimum(1,(x[-1]-x)/0.012)
    return 0.95*s/np.abs(s).max()*env
def buzz():
    L=int(1.4*SR); x=np.arange(L)/SR; f=118+6*np.sin(2*np.pi*3*x)
    s=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*0.5+0.3*np.sin(2*np.pi*np.cumsum(f*2)/SR)+0.08*rng.standard_normal(L)
    s=np.convolve(s,np.ones(8)/8,'same'); env=np.minimum(1,x/0.05)*np.minimum(1,(x[-1]-x)/0.1)
    return 0.22*s*env
F={"buzz":buzz,"duun":duun,"boom":boom,"laughs":laughs,"scratch":scratch,"laugh":laugh,"pigfx":pigfx,"snort":snort,"boing":boing,"crash":crash,"pop":pop,"whoosh":whoosh,"ding":ding,"wahwah":wahwah,"rimshot":rimshot,"fah":fah}
for kk,v in ev.items():
    for tm in v: add(sfx,F[kk.split("_")[0]](),tm)
sfx+=roomtone()
sf.write(OUT,np.stack([mix,mix],1).astype(np.float32),SR)
sf.write(OUT.replace(".wav","_sfx.wav"),np.stack([sfx,sfx],1).astype(np.float32),SR)
