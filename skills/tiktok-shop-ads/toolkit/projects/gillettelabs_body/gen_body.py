import json,subprocess,re
from el import tts
from transformers import pipeline
asr=pipeline("automatic-speech-recognition",model="openai/whisper-small",device="cpu")
BEN="aTTiK3YzK3dXETpuDE2h"; JUAN="lx8LAX2EUAKftVz0Dk5z"; LUCY="KXxZd16DiBqt82nbarJx"; OMA="nztoarMvjgs3c0c5DINJ"
L=[("M1",LUCY,"[teasing] Tom, zieh doch mal den Pulli aus, es ist Sommer!"),
("T1",BEN,"[confused, looking down] ...Ich HAB keinen Pulli an."),
("X1",JUAN,"[laughing] Fang! GilletteLabs – Bodytrimmer UND Körperrasierer in einem Set!"),
("X2",JUAN,"Wasserdicht, hundert Minuten Akku, passt die Leistung an die Haardichte an – plus Sensitiv-Kammaufsatz und Rasierer für glatte Haut."),
("M2",LUCY,"[shocked, blushing] Seit wann hast du DAS denn?!"),
("T2",BEN,"[shy] Seit drei Jahren... hat nur keiner gesehen."),
("X3",JUAN,"[excited] Das komplette Set mit Coupon unter fünfundfünfzig Euro, Versand gratis – Link unten links!")]
res={}
for rid,v,txt in L:
    fn=f"body/{rid}_0"; tts(v,txt,fn+".mp3")
    subprocess.run(["ffmpeg","-v","error","-y","-i",fn+".mp3","-ar","48000","-ac","1",fn+".wav"],check=True)
    r=asr(fn+".wav",generate_kwargs={"language":"german"}); print(rid,r["text"],flush=True)
    res[rid]={"file":fn+".wav","text":re.sub(r"\[[^\]]*\]\s*","",txt)}
json.dump(res,open("body_res.json","w"),ensure_ascii=False); print("FERTIG")
