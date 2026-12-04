import json,subprocess,numpy as np,soundfile as sf,sys
from transformers import pipeline
asr=pipeline("automatic-speech-recognition",model="openai/whisper-small",device="cpu")
R=json.load(open("body_res.json")); OUTD="../shop/body_v"; SR=48000
ORDER=[("M1","W",1.08,0.1),("T1","T",1.0,0.7),("X1","X",1.1,0.2),("X2","X",1.12,0.3),("M2","W",1.05,0.1),("T2","T",1.05,0.5),("X3","X",1.12,0)]
def dur(f): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
def proc(src,dst,fix=None,nw=1,target=3.9,keep=0.15):
    base=(f"silenceremove=start_periods=1:start_threshold=-46dB,areverse,silenceremove=start_periods=1:start_threshold=-46dB,areverse,"
          f"silenceremove=stop_periods=-1:stop_duration={keep}:stop_threshold=-40dB:stop_silence=0.1,aresample=48000")
    subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-af",base,"-ac","1","tmpb.wav"],check=True)
    d=dur("tmpb.wav"); F=fix or min(1.38,max(1.05,target/(nw/d)))
    subprocess.run(["ffmpeg","-v","error","-y","-i","tmpb.wav","-af",f"rubberband=tempo={F:.3f}:transients=crisp:formant=preserved","-ac","1",dst],check=True)
    a,_=sf.read(dst); f=int(0.008*SR); a[:f]*=np.linspace(0,1,f); a[-f:]*=np.linspace(1,0,f); return a
v=np.zeros(90*SR); t=0.35; lines=[]
for rid,spk,fix,gap in ORDER:
    a=proc(R[rid]["file"],f"tmp_{rid}.wav",fix=fix,nw=len(R[rid]["text"].split()),keep=(0.25 if rid.startswith("D") else (0.6 if rid=="O1" else (0.1 if rid in ("A0","A1") else 0.15))))
    r=asr(f"tmp_{rid}.wav",return_timestamps="word",generate_kwargs={"language":"german"})
    lines.append({"id":rid,"spk":spk,"text":R[rid]["text"],"st":t,"dur":len(a)/SR,"chunks":[{"text":c["text"],"t":t+c["timestamp"][0]} for c in r["chunks"]]})
    print(rid,round(len(a)/SR,2),r["text"],flush=True)
    v[int(t*SR):int(t*SR)+len(a)]+=a; t+=len(a)/SR+gap
end=t; v=v[:int((end+0.8)*SR)]; sf.write(OUTD+"/voice_raw.wav",v,SR)
env={k:[] for k in "TWXO"}
for j in range(int(len(v)/SR*30)+1):
    seg=v[int(j*SR/30):int((j+1)*SR/30)]; tt=j/30; rr=float(np.sqrt(np.mean(seg**2))) if len(seg) else 0
    for k in env: env[k].append(rr if any(L["spk"]==k and L["st"]<=tt<L["st"]+L["dur"] for L in lines) else 0)
mx=max(max(x) for x in env.values()) or 1
for k in env: env[k]=[min(1,x/mx*1.5) for x in env[k]]
json.dump({"lines":lines,"env":env,"total":end+0.8},open(OUTD+"/timing.json","w"),ensure_ascii=False)
subprocess.run(f"ffmpeg -v error -y -i {OUTD}/voice_raw.wav -af 'highpass=f=80,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3000:t=q:w=1.5:g=1.5,deesser=i=0.3,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120:knee=6:makeup=2,alimiter=limit=0.93' -ar 48000 -ac 2 {OUTD}/voice.wav",shell=True,check=True)
print("TOTAL",round(end,2))
