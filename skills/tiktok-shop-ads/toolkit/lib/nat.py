import json,subprocess
def tts(vid,text,out,model,stab,style=0.0):
    vs={"stability":stab,"similarity_boost":0.8}
    if model!="eleven_v3": vs.update({"style":style,"use_speaker_boost":True})
    body=json.dumps({"text":text,"model_id":model,"language_code":"de","voice_settings":vs})
    r=subprocess.run(["curl","-s","-o",out,"-w","%{http_code}",f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128","-H","xi-api-key: proxy-injected","-H","Content-Type: application/json","-d",body],capture_output=True,text=True); return r.stdout
v3t="[shouting] STOPP! [excited] Nur noch HEUTE: Das Partyspiel, bei dem wirklich ALLE durchdrehen – für unter sechzehn Euro!"
v2t="STOPP! Nur noch HEUTE: Das Partyspiel, bei dem wirklich ALLE durchdrehen – für unter sechzehn Euro!"
C=[("1_Lucy_v2","KXxZd16DiBqt82nbarJx","eleven_multilingual_v2",0.35,0.45,v2t),
   ("2_Ela_v2","NE7AIW5DoJ7lUosXV2KR","eleven_multilingual_v2",0.35,0.45,v2t),
   ("3_Lucy_v3","KXxZd16DiBqt82nbarJx","eleven_v3",0.5,0,v3t),
   ("4_Mila_v3","dCnu06FiOZma2KVNUoPZ","eleven_v3",0.5,0,v3t),
   ("5_Emilia_v2","N8RXoLEWQWUCCrT8uDK7","eleven_multilingual_v2",0.35,0.5,v2t),
   ("6_Alice_v2","3BJlzlfZWFVNGCc1ha9m","eleven_multilingual_v2",0.35,0.45,v2t)]
for n,v,m,s,st,t in C: print(n,tts(v,t,f"nat/{n}.mp3",m,s,st))
