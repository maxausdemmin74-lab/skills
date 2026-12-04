import json,sys,subprocess,os
def tts(vid,text,out,model="eleven_v3",stab=0.5):
    body=json.dumps({"text":text,"model_id":model,"language_code":"de","voice_settings":{"stability":stab,"similarity_boost":0.8}})
    r=subprocess.run(["curl","-s","-o",out,"-w","%{http_code}",f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128","-H","xi-api-key: proxy-injected","-H","Content-Type: application/json","-d",body],capture_output=True,text=True)
    return r.stdout
if __name__=="__main__":
    print(tts(sys.argv[1],sys.argv[2],sys.argv[3]))
