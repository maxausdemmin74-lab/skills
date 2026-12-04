import subprocess, math, sys, json, random
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,"../duo")
from figs import kevin, sarah
PREVIEW=len(sys.argv)>1 and sys.argv[1]=="preview"
OUT=sys.argv[2] if len(sys.argv)>2 else "../GilletteLabs_Body_Entwurf.mp4"
W,H=1080,1920; FPS=30
I="/usr/share/fonts/opentype/inter/"; EMO="/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
OSW="../fonts/x_fontsource-oswald-5.0.0.tgz/package/files/oswald-latin-700-normal.woff"
FB=I+"Inter-Black.otf"; FX=I+"Inter-ExtraBold.otf"
PNK=(255,110,170); YEL=(255,214,60); ORA=(255,120,30); GRN=(40,190,110); WHITE=(255,255,255); RED=(235,35,50); BLK=(20,18,28); BLU=(90,170,255)
T=json.load(open("timing.json")); L=T["lines"]; TOTAL=T["total"]; ENV=T["env"]
LI={l["id"]:k for k,l in enumerate(L)}
def font(f,s,_c={}):
    if (f,s) not in _c: _c[(f,s)]=ImageFont.truetype(f,s)
    return _c[(f,s)]
def ease(p): p=max(0,min(1,p)); return 1-(1-p)**3
def pop(p):
    p=max(0,min(1,p)); c=1.70158; return 1+(c+1)*(p-1)**3+c*(p-1)**2
_ec={}
def emoji(ch,size):
    if ch not in _ec:
        e=Image.new("RGBA",(160,160),(0,0,0,0)); ImageDraw.Draw(e).text((80,80),ch,font=font(EMO,109),embedded_color=True,anchor="mm"); _ec[ch]=e
    return _ec[ch].resize((max(1,int(size)),max(1,int(size))),Image.LANCZOS)
def paste_c(img,el,cx,cy,sc=1.0,rot=0,alpha=1.0):
    if sc<=0.02 or alpha<=0.01: return
    e=el.resize((max(1,int(el.width*sc)),max(1,int(el.height*sc))),Image.LANCZOS)
    if rot: e=e.rotate(rot,expand=True,resample=Image.BICUBIC)
    if alpha<1: e.putalpha(e.getchannel("A").point(lambda v:int(v*alpha)))
    img.alpha_composite(e,(int(cx-e.width/2),int(cy-e.height/2)))
def pill(txt,bg,fg=WHITE,size=46,emo=None):
    f=font(FB,size); tw=ImageDraw.Draw(Image.new("RGB",(1,1))).textlength(txt,font=f); ew=int(size*1.25) if emo else 0
    w=int(tw+ew+64); h=int(size*1.9)
    s=Image.new("RGBA",(w+14,h+16),(0,0,0,0)); d=ImageDraw.Draw(s)
    d.rounded_rectangle((7,12,w+7,h+12),h//2,fill=(0,0,0,90)); d.rounded_rectangle((2,2,w+2,h+2),h//2,fill=bg+(255,),outline=WHITE,width=5)
    x=34
    if emo: s.alpha_composite(emoji(emo,int(size*1.1)),(x,int(h/2+2-size*0.55))); x+=ew
    d.text((x,h/2+2),txt,font=f,fill=fg,anchor="lm"); return s
VW,VH=880,920; VY=330
def contain(fn,bg=(20,20,28)):
    im=Image.open(fn).convert("RGB"); s=min(VW/im.width,VH/im.height); im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS)
    c=Image.new("RGB",(VW,VH),bg); c.paste(im,((VW-im.width)//2,(VH-im.height)//2)); return c
IMG={}
PRICE=Image.open("listing.png").convert("RGB")
MAIN=Image.open("main.png").convert("RGB"); SK_T=Image.open("skin_tom.png").convert("RGB"); SK_M=Image.open("skin_mo.png").convert("RGB")
def skincard(fn):
    im=Image.open(fn).convert("RGB"); tw,th=320,330; s_=max(tw/im.width,th/im.height); im=im.resize((int(im.width*s_)+1,int(im.height*s_)+1),Image.LANCZOS)
    im=im.crop(((im.width-tw)//2,(im.height-th)//2,(im.width-tw)//2+tw,(im.height-th)//2+th)).convert("RGBA")
    m=Image.new("L",(tw,th),0); ImageDraw.Draw(m).rounded_rectangle((0,0,tw-1,th-1),24,fill=255); im.putalpha(m)
    c=Image.new("RGBA",(tw,th),(0,0,0,0)); c.alpha_composite(im); ImageDraw.Draw(c).rounded_rectangle((0,0,tw-1,th-1),24,outline=WHITE,width=5); return c

BG=Image.new("RGBA",(W,H)); bd=ImageDraw.Draw(BG)
for y in range(H):
    q=y/H; bd.line((0,y,W,y),fill=(int(30+20*q),int(60+30*q),int(110+30*q),255))
RAYS=Image.new("RGBA",(1800,1800),(0,0,0,0)); rd=ImageDraw.Draw(RAYS)
for k in range(20):
    a=math.radians(k*18); b=math.radians(k*18+8)
    rd.polygon([(900,900),(900+1300*math.cos(a),900+1300*math.sin(a)),(900+1300*math.cos(b),900+1300*math.sin(b))],fill=(255,255,255,22))
FIX={"strähnerein":"Strähne rein","frist":"Frizz","scheißoma":"Scheiß, Oma","schmack":"SPIEL–","huchu":"HUHU","profuel":"ProFuel","profiul":"ProFuel","profil":"ProFuel","creaproove":"Creaproof","crea-proof":"Creaproof","pro-fuel":"ProFuel","creaproof":"Creaproof","kreaproof":"Creaproof","esn":"ESN","sandalmask":"Sandal Musk","sandle":"Sandal Musk","extraidepuffer":"Extrait","extrait":"Extrait","exträ":"Extrait","extra":"Extrait","extre":"Extrait","luftöl":"Duftöl"}
WORDS=[]
for li,l in enumerate(L):
    for c in l["chunks"]:
        w=c["text"].strip()
        for a_,b_ in FIX.items():
            if a_ in w.lower(): w=b_+("!" if w.endswith("!") else "")
        if WORDS and WORDS[-1][2]==li and (w[:1] in ",.€%" or w in ("€","€.","€,")):
            pt,pw,pl=WORDS[-1]; WORDS[-1]=(pt,pw+(" " if w.startswith("€") else "")+w,pl)
        else: WORDS.append((c["t"],w,li))
def wt(lid,sub):
    li=LI[lid]
    for t,w,l in WORDS:
        if l==li and sub.lower() in w.lower(): return t
    return L[li]["st"]
def st(lid): return L[LI[lid]]["st"]
def cur(t):
    c=0
    for k,l in enumerate(L):
        if t>=l["st"]-0.05: c=k
    return L[c]["id"]
HL={"hier":YEL,"pulli":ORA,"sommer":YEL,"fang":YEL,"gillettelabs":GRN,"bodytrimmer":GRN,"körperrasierer":GRN,"wasserdicht":BLU,"hundert":YEL,"akku":YEL,"sensitiv":GRN,"glatte":PNK,"das":RED,"drei":YEL,"set":GRN,"fünfundfünfzig":GRN,"gratis":GRN,"nein":RED,"bastard":RED,"billigding":RED,"schleifpapier":RED,"du":YEL,"rasurbrand":RED,"pickel":RED,"glatt":PNK,"gillette":ORA,"fusion":ORA,"braun":WHITE,"wasserdicht":BLU,"zweiundzwanzig":GRN,"gratis":GRN,"link":YEL,"flaches":RED,"foto":YEL,"pinsel":ORA,"dreck":RED,"operieren":RED,"wangenknochen":ORA,"stift":ORA,"zwölf":GRN,"sparst":GRN,"glow":YEL,"kontur":ORA,"sechs":YEL,"hautton":ORA,"weihnachtsgeschenk":PNK,"operiert":PNK,"vierzig":RED,"40":RED,"30":GRN,"dreißig":GRN,"nicht":RED,"hundert":RED,"euro":RED,"spinnst":RED,"nein":GRN,"selbst":PNK,"gemacht":PNK,"hier":YEL,"friseur":PNK,"locken":PNK,"zehn":YEL,"10":YEL,"föhn":RED,"beeil":RED,"schnell":RED,"weg":RED,"bewertungen":YEL,"kundenfotos":YEL,"fertig":GRN,"fünf":YEL,"ionen":BLU,"seniorenheim":PNK,"schönste":PNK,"29,63":RED,"kostenloser":GRN,"orange":ORA,"weiß":WHITE,"keine":RED,"meroda":ORA,"hautton":ORA,"weiss":WHITE,"meiner":ORA,"sekunden":GRN,"natürliches":GRN,"ganzen":GRN,"fünfundsechzig":YEL,"gratis":GRN,"39,96":RED,"link":YEL,"huhu":PNK,"kinder":PNK,"spiel–":YEL,"oma":PNK,"scheißoma":RED,"nein":RED,"nicht":RED,"monopoly":RED,"scheiß":RED,"geschnauft":PNK,"snort":PNK,"funny":PNK,"verloren":RED,"schweinenase":PNK,"achterbahn":YEL,"runde":YEL,"150":YEL,"gratis":GRN,"easy":WHITE,"hurensohn":RED,"dummer":RED,"scheiß":RED,"premium":YEL,"guckt":YEL,"kreatin":BLU,"derselbe":RED,"99,6":GRN,"dreifache":RED,"lauch":GRN,"angebot":YEL,"17,94":RED,"12,88":GRN,"kilo":GRN,"laborgeprüft":GRN,"vegan":GRN,"esn":YEL,"beste":YEL,"black":RED,"17,94":RED,"kilo":GRN,"12,88":GRN,"angebot":GRN,"bekanntere":YEL,"marke":YEL,"creatin-monohydrat":BLU,"namen":RED,"billig":RED,"qualität":RED,"labor":GRN,"geprüft":GRN,"rein":GRN,"vegan":GRN,"cooler":YEL,"doppelt":GRN,"billiger":GRN,"dreifache":RED,"cent":GRN,"hilfe":RED,"überall":RED,"hiiilfe":RED,"alle":RED,"frauen":PNK,"mirage":RED,"sandal":RED,"musk":RED,"black":RED,"zehn":YEL,"euro":YEL,"gut":PNK,"extrait":GRN,"dreißig":YEL,"prozent":YEL,"intensiv":RED,"sinnlich":PNK,"vanille":YEL,"dreiundzwanzigtausend":YEL,"spaß":ORA,"gespart":GRN,"heute":RED,"zuschlagen":YEL,"motoröl":RED,"kapseln":YEL,"black":RED,"week":RED,"zwanzig":YEL,"hunderttausend":YEL,"bestseller":YEL,"bio":GRN,"kaltgepresst":GRN,"ungefiltert":GRN,"deutschland":GRN,"zehn":YEL,"cent":YEL,"bastard":RED,"dummer":RED,"gillette":ORA,"fusion":ORA,"trimmer":YEL,"rasierer":YEL,"braun":WHITE,"gesicht":BLU,"körper":BLU,"wasserdicht":BLU,"dusche":BLU,
    "wochen":YEL,"heute":RED,"week":RED,"morgen":RED,"weg":RED,"monate":YEL,"30,39":WHITE,"22,79":YEL,"gratis":GRN,"versand":GRN,"link":YEL,"links":YEL,"viel":RED}
def bigword(img,t):
    cand=[x for x in WORDS if x[0]<=t+0.02]
    if not cand: return
    i=len(cand)-1; w=cand[i][1]; end=L[cand[i][2]]["st"]+L[cand[i][2]]["dur"]+0.15
    if t>end: return
    txt=w.rstrip(",.!?").lstrip("-"); key=txt.lower(); col=WHITE
    for k,v in HL.items():
        if k==key or (len(k)>4 and k in key): col=v
    size=150 if len(txt)<=7 else (118 if len(txt)<=11 else 88)
    s=pop((t-cand[i][0])/0.12)
    ImageDraw.Draw(img).text((W/2,180),txt.upper(),font=font(OSW,max(20,int(size*(0.85+0.15*s)))),fill=col,anchor="mm",stroke_width=12,stroke_fill=BLK)

PNK=(255,110,170)
CH={"T":dict(beard=True,beardc=(200,95,40),hoodie=(200,60,60),capc=(250,210,40),tag="TOM"),
    "X":dict(beard=False,cap=False,hairstyle="quiff",stubble=True,earring=True,specs=True,sk=(222,170,128),hoodie=(25,25,30),tag="MAX",buff=True)}
GIRLS=[dict(hair=(95,50,30),pulli=(110,205,185),glasses=True),dict(hair=(240,200,90),pulli=(255,140,180),glasses=False),dict(hair=(30,25,30),pulli=(170,120,230),glasses=False)]
def ftalk(k,t): e=ENV[k]; return e[min(int(t*30),len(e)-1)]
def ln_end(i): return L[LI[i]]["st"]+L[LI[i]]["dur"]
def spray(S,x,y,t,t0):
    if not (t0<=t<t0+1.0): return
    q=(t-t0)/1.0; d=ImageDraw.Draw(S); rr=random.Random(int(t0*100))
    for k in range(40):
        a=rr.uniform(-0.5,0.5); v=rr.uniform(150,420)*q; px=x+v*math.cos(a+math.pi); py=y+v*math.sin(a)-30*q
        r=rr.uniform(3,9)*(1+q); d.ellipse((px-r,py-r,px+r,py+r),fill=(255,255,255,int(170*(1-q))))
def hearts(S,x,y,t,n=3,seed=0,sz=70):
    for k in range(n):
        ph=(t*0.9+k/n+seed*0.37)%1
        paste_c(S,emoji("😍" if k%3==2 else "💕",sz),x+40*math.sin(ph*6+k)+(k-1)*50,y-ph*220,0.6+0.5*ph,alpha=1-ph)
def girl(k,W_,t,mood="flirty",talk=0,run=True):
    g=GIRLS[k]; return sarah(W_,mood,talk,(t+k)%3.1<0.12,t,None,hy=(-18*abs(math.sin(t*9+k)) if run else 0),tilt=(5*math.sin(t*9+k) if run else 0),**g)
def logo(S):
    ImageDraw.Draw(S).rounded_rectangle((20,20,170,62),18,fill=(255,255,255,200)); ImageDraw.Draw(S).text((95,41),"Werbung",font=font(FX,24),fill=(90,90,90),anchor="mm")
def card(S,img,cid,t,p=1.0):
    zz=1+0.03*((t-L[LI[cid]]["st"])/max(1,L[LI[cid]]["dur"]))
    c=Image.new("RGBA",(VW+20,VH+20),(0,0,0,0)); ImageDraw.Draw(c).rounded_rectangle((0,0,VW+19,VH+19),40,fill=WHITE)
    im=img.resize((int(VW*zz),int(VH*zz)),Image.BILINEAR).crop((int(VW*(zz-1)/2),int(VH*(zz-1)/2),int(VW*(zz-1)/2)+VW,int(VH*(zz-1)/2)+VH))
    m=Image.new("L",(VW,VH),0); ImageDraw.Draw(m).rounded_rectangle((0,0,VW-1,VH-1),32,fill=255); vv=im.convert("RGBA"); vv.putalpha(m); c.alpha_composite(vv,(10,10))
    paste_c(S,c,W/2,VY+VH/2,p)

def flex(S,x,y,g,mirror,sleeve,SKc=(242,192,150)):
    if g<=0.02: return
    A=Image.new("RGBA",(420,420),(0,0,0,0)); d=ImageDraw.Draw(A); OU=(28,24,36)
    # Oberarm (Ärmel) waagerecht, Unterarm senkrecht nach oben, Faust
    d.rounded_rectangle((20,250,250,340),40,fill=sleeve,outline=OU,width=8)
    d.rounded_rectangle((200,90,290,330),40,fill=SKc,outline=OU,width=8)
    d.ellipse((180,40,310,150),fill=SKc,outline=OU,width=8)
    for k in range(3): d.arc((195+k*30,55,245+k*30,110),180,360,fill=OU,width=6)
    b=0.35+0.65*g; bw=int(170*b); bh=int(150*b)
    d.ellipse((150-bw/2,255-bh,150+bw/2,265),fill=SKc,outline=OU,width=8)
    d.arc((150-bw/3,255-bh*0.8,150+bw/6,255-bh*0.3),200,290,fill=(255,255,255),width=8)
    if mirror: A=A.transpose(Image.FLIP_LEFT_RIGHT)
    paste_c(S,A,x,y,0.7)
    if g>0.95: paste_c(S,emoji("💥",80),x+(-40 if mirror else 30),y-130,0.9)

PL=(15,215,525,1895); PR=(555,215,1065,1895)
def panel(S,box,col):
    d=ImageDraw.Draw(S); d.rounded_rectangle(box,40,fill=col+(215,),outline=WHITE,width=6)
def iqmeter(S,cx,y,val,col,p,label):
    if p<=0.02: return
    c=Image.new("RGBA",(470,150),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((0,0,469,149),30,fill=(255,255,255,240),outline=BLK,width=5)
    d.text((24,48),"IQ",font=font(OSW,70),fill=BLK,anchor="lm")
    d.text((440,48),str(int(val)),font=font(OSW,78),fill=col,anchor="rm")
    fr=min(1,val/180); d.rounded_rectangle((24,100,446,130),14,fill=(220,220,225)); d.rounded_rectangle((24,100,24+max(30,int(422*fr)),130),14,fill=col)
    d.text((235,48),label,font=font(EMO if False else FB,34),fill=(90,90,90),anchor="mm")
    paste_c(S,c,cx,y,p)
def pcard(S,img,cx,cy,lab,price,col,pp,cutout=False,sub=None):
    w,h=470,680; c=Image.new("RGBA",(w,h),(0,0,0,0)); d=ImageDraw.Draw(c)
    d.rounded_rectangle((0,0,w-1,h-1),34,fill=WHITE,outline=BLK,width=5)
    im=img.copy(); im.thumbnail((w-40,420),Image.LANCZOS)
    if cutout: c.alpha_composite(im,((w-im.width)//2,20+(420-im.height)//2))
    else:
        m=Image.new("L",im.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,im.width-1,im.height-1),24,fill=255); im=im.convert("RGBA"); im.putalpha(m); c.alpha_composite(im,((w-im.width)//2,20))
    d.text((w/2,475),lab,font=font(FB,42),fill=BLK,anchor="mm")
    if pp>0.02:
        pc=Image.new("RGBA",(w,140),(0,0,0,0)); ImageDraw.Draw(pc).text((w/2,70),price,font=font(OSW,110),fill=col,anchor="mm",stroke_width=3,stroke_fill=BLK)
        paste_c(c,pc,w/2,555,pop(pp))
        if sub and pp>0.5: d.text((w/2,645),sub,font=font(FX,28),fill=(90,90,90),anchor="mm")
    paste_c(S,c,cx,cy,1.0)

from PIL import ImageFilter
OMA=dict(hair=(215,215,222),pulli=(150,100,170),oma=True)
GIRL=dict(hair=(240,200,90),pulli=(255,140,180),glasses=False)
TY=1400   # Tischkante
def table(S,t):
    d=ImageDraw.Draw(S)
    d.rounded_rectangle((-40,TY,W+40,H+40),60,fill=(150,95,55,255),outline=(90,55,30,255),width=8)
    for k in range(6): d.line((0,TY+60+k*90,W,TY+40+k*95),fill=(135,85,48,255),width=6)

from PIL import ImageFilter
MILA=dict(hair=(240,200,90),pulli=(255,140,180),glasses=False)
SKC=(242,192,150)
CHK={"T":dict(beard=True,beardc=(200,95,40),hoodie=SKC,capc=(60,110,200),tag="TOM"),
     "X":dict(beard=False,cap=False,hairstyle="quiff",stubble=True,earring=True,sk=(222,170,128),hoodie=(25,25,30),tag="MAX",buff=True)}
SET=Image.open("set.png").convert("RGB"); TOOLS=Image.open("tools.png").convert("RGB"); TRIM=Image.open("trimmer.png").convert("RGBA")
def photo(img,w):
    im=img.copy(); im.thumbnail((w,int(w*1.4)),Image.LANCZOS)
    c=Image.new("RGBA",(im.width+24,im.height+24),(255,255,255,255)); c.paste(im,(12,12))
    m=Image.new("L",c.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,c.width-1,c.height-1),22,fill=255); c.putalpha(m); return c
SETP=photo(SET,520); TOOLSP=photo(TOOLS,560)
SETCUT=SET.copy().convert("RGBA")
_a=SETCUT.load()
for y in range(SETCUT.height):
    for x in range(SETCUT.width):
        r,g,b,_=_a[x,y]
        if r>238 and g>238 and b>238: _a[x,y]=(r,g,b,0)
def phone_ph(S,cx,cy,sc):
    pw,ph=330,600; p=Image.new("RGBA",(pw,ph),(0,0,0,0)); d=ImageDraw.Draw(p)
    d.rounded_rectangle((0,0,pw-1,ph-1),44,fill=(25,25,30),outline=(120,120,130),width=6)
    d.rounded_rectangle((16,56,pw-16,ph-56),24,fill=(60,60,70)); d.rounded_rectangle((pw/2-46,22,pw/2+46,38),8,fill=(50,50,58))
    d.text((pw/2,ph/2-40),"▶",font=font(FB,90),fill=(200,200,210),anchor="mm")
    d.multiline_text((pw/2,ph/2+60),"HIGGSFIELD\nCLIP",font=font(OSW,42),fill=(255,214,60),anchor="mm",align="center")
    d.text((pw/2,ph-90),"Echter Clip folgt",font=font(FX,22),fill=(200,200,210),anchor="mm")
    paste_c(S,p,cx,cy,sc,rot=-4)
def hookbar(S,txt,p):
    if p<=0.02: return
    c=Image.new("RGBA",(1020,140),(0,0,0,0)); d=ImageDraw.Draw(c); d.rounded_rectangle((0,0,1019,139),30,fill=(20,20,28,235))
    d.text((510,70),txt,font=font(FB,42),fill=WHITE,anchor="mm"); paste_c(S,c,W/2,190,pop(p))
_rr=random.Random(11)
HAIRS=[(_rr.uniform(-170,170),_rr.uniform(235,520),_rr.uniform(0,6.28)) for _ in range(700)]
def hairy_tom(W_,t,mood,talk,hy,tilt,hq,tat):
    """hq: 1=voller Haar-Pulli, 0=glatt (von oben nach unten abrasiert)"""
    im=kevin(W_,mood,talk,False,t,None,hy=hy,tilt=tilt,**CHK["T"]); s=W_/520; cx=W_/2; cy=350*s+5*s*math.sin(t*3)
    d=ImageDraw.Draw(im)
    cut=235+(520-235)*(1-hq)
    if tat>0:
        d.text((cx,cy+330*s),"MILA",font=font(OSW,int(70*s)),fill=(40,60,140),anchor="mm")
        d.text((cx,cy+400*s),"♥",font=font(FB,int(60*s)),fill=(210,30,50),anchor="mm")
    for (dx,dy,a) in HAIRS:
        if dy<cut: continue
        if (dx/175)**2+((dy-380)/150)**2>1: continue
        x=cx+dx*s; y=cy+dy*s
        d.line((x,y,x+12*s*math.cos(a),y+12*s*math.sin(a)),fill=(70,40,20),width=max(3,int(5*s)))
    return im,cx,cy+cut*s,s
def frame(t):
    S=BG.copy(); r=RAYS.rotate(t*6,resample=Image.BILINEAR); S.alpha_composite(r,(int(W/2-900),int(H/2-900)))
    cid=cur(t); shk=0; d=ImageDraw.Draw(S)
    BY=H-60
    # Pool
    d.rectangle((0,H-170,W,H-140),fill=(235,235,240,255)); d.rectangle((0,H-140,W,H),fill=(70,170,230,255))
    for k in range(10): d.arc((k*120-40+20*math.sin(t*2+k),H-120+(k%3)*30,k*120+80+20*math.sin(t*2+k),H-80+(k%3)*30),200,340,fill=(200,235,255,255),width=5)
    paste_c(S,emoji("☀️",120),W-120,320,1.0,rot=t*20)
    x2=st("X2"); x2e=ln_end("X2")
    tt0=st("X1")+0.25; tt1=tt0+0.75; jt0=tt1-0.38; jt1=tt1+0.30
    def jump(tq): return 190*math.sin(math.pi*(tq-jt0)/(jt1-jt0)) if jt0<tq<jt1 else 0
    hq=1.0 if t<x2+0.6 else max(0,1-(t-x2-0.6)/(x2e-x2-0.4))
    tat=1 if t>x2+0.6 else 0
    # --- oben ---
    if cid=="X1":
        tc=st("X1")+0.25+0.75   # gefangen
        if t>tc-0.05:
            paste_c(S,SETP,W/2,560,pop((t-tc)/0.3),rot=-2)
            for k in range(8): a_=k*0.8+t*1.5; paste_c(S,emoji("✨",50),W/2+300*math.cos(a_),560+330*math.sin(a_),0.9)
    if cid=="X2":
        phone_ph(S,W/2+240,600,pop((t-st("X2"))/0.3))
        its=[("wasserdicht","Wasserdicht","💧",BLU),("hundert","100 Min. Akku","🔋",YEL),("haardichte","AutoSense","⚡",WHITE),("sensitiv","Sensitiv-Kamm","🌿",GRN),("rasierer","+ Rasierer","🪒",WHITE)]
        vis=[x for x in its if t>wt("X2",x[0])-0.1]
        for k,(wd,txt,em,col) in enumerate(vis): paste_c(S,pill(txt,col,fg=BLK,size=36,emo=em),260,330+k*92,pop((t-wt("X2",wd)+0.1)/0.25),rot=(-2 if k%2 else 2))
    if cid in ("M2","T2"):
        paste_c(S,pill("Was war DA drunter?!",WHITE,fg=RED,size=50,emo="😳"),W/2,420,pop((t-st("M2"))/0.25),rot=-3)
    if cid=="X3":
        paste_c(S,TOOLSP,W/2,560,pop((t-st("X3"))/0.3),rot=-2)
        tp=wt("X3","fünfundfünfzig") if any("fünfund" in w.lower() or "55" in w for _,w,l in WORDS if l==LI["X3"]) else st("X3")+1.0
        if t>tp-0.2:
            pc=Image.new("RGBA",(520,180),(0,0,0,0)); pd=ImageDraw.Draw(pc)
            pd.rounded_rectangle((0,0,519,179),34,fill=RED,outline=WHITE,width=6)
            pd.text((260,52),"mit Coupon",font=font(FX,36),fill=(255,215,215),anchor="mm")
            pd.text((260,122),"unter 55 €",font=font(OSW,92),fill=WHITE,anchor="mm",stroke_width=3,stroke_fill=BLK)
            paste_c(S,pc,W/2,990,pop((t-tp+0.2)/0.25)*(1+0.04*math.sin(t*9)),rot=-3)
        tg=wt("X3","gratis")
        if t>tg-0.1: paste_c(S,pill("Versand gratis · Offizieller Gillette Shop",GRN,fg=BLK,size=32,emo="🚚"),W/2,1110,pop((t-tg+0.1)/0.25),rot=2)
        tl=wt("X3","link")
        if t>tl-0.1:
            ar=Image.new("RGBA",(240,240),(0,0,0,0)); ad=ImageDraw.Draw(ar); ad.polygon([(40,20),(200,180),(90,180),(40,230),(15,205),(60,160),(25,125)],fill=YEL,outline=BLK)
            paste_c(S,ar,110+12*math.sin(t*10),1810+12*math.sin(t*10),pop((t-tl)/0.25),rot=90)
    # --- Figuren ---
    tm={"M1":"happy","T1":"shock","X1":"shock","X2":"happy","M2":"shock","T2":"sad","X3":"happy"}.get(cid,"happy")
    ttilt=(-10*ease((t-st("T1"))/0.3) if cid=="T1" else 0)
    ft,hx,hy_,s4=hairy_tom(470,t,tm,ftalk("T",t),-4*abs(math.sin(t*5)) if cid in ("T1","T2") else 0,ttilt,hq,tat)
    TX=-20; TY=H-752
    JY=jump(t); S.alpha_composite(ft,(TX,int(TY-JY)))
    if jt1-0.02<t<jt1+0.35: paste_c(S,emoji("💨",90),TX+120,H-60,1.0,alpha=1-(t-jt1)/0.35); paste_c(S,emoji("💨",90),TX+330,H-60,1.0,alpha=1-(t-jt1)/0.35)
    if cid=="T1": paste_c(S,emoji("❓",90),TX+380,TY+140,pop((t-st("T1"))/0.2))
    if 0<hq<1:
        rx=TX+hx+80*s4*math.sin(t*14); ry=TY+hy_
        paste_c(S,TRIM,rx+30,ry+10,0.24,rot=95+6*math.sin(t*20))
        rr=random.Random(int(t*30))
        for k in range(10): paste_c(S,emoji("🟫",16),rx+rr.uniform(-70,70),ry+rr.uniform(20,160)+((t*300)%80),1.0)
        shk=max(shk,2)
    mood={"M1":"smug","T1":"happy","X1":"happy","X2":"happy","M2":"shock","T2":"flirty","X3":"happy"}.get(cid,"happy")
    g=sarah(360,mood,ftalk("W",t),(t%3.1)<0.12,t,None,hy=-4*abs(math.sin(t*5)),tilt=(6*math.sin(t*3) if cid=="M2" else 0),**MILA)
    S.alpha_composite(g.crop((0,0,360,576)),(W//2-120,H-576))
    paste_c(S,emoji("🕶️",110),W//2+60,H-576+(390-35)*360/520,1.0) if cid in ("M1","T1","X1") else None
    if cid in ("M2","T2"):
        for ex in (-1,1): ImageDraw.Draw(S).ellipse((W//2+60+ex*75-32,H-576+270,W//2+60+ex*75+32,H-576+298),fill=(240,90,120,200))
        for k in range(4):
            ph=((t*0.9)+k/4)%1; paste_c(S,emoji("💕",60),W//2+60+(k-1.5)*60,H-620-ph*250,1.0,alpha=1-ph)
    xm=kevin(400,"happy" if cid in ("X1","X2","X3") else "smug",ftalk("X",t),(t%3.3)<0.12,t,None,hy=-5*abs(math.sin(t*5)),tilt=3*math.sin(t*3),**CHK["X"])
    S.alpha_composite(xm.crop((0,120,400,640)),(W-380,H-520))
    if cid=="T1" and t>ln_end("T1")-0.3:
        paste_c(S,emoji("🤣",110),W-200,BY-650,pop((t-ln_end("T1")+0.3)/0.2))

    # --- Wurf: Max -> Tom (sauberer Bogen, eine halbe Drehung, Bewegungsspur) ---
    sx,sy=W-230,H-380; ex,ey=TX+410,H-300-190
    def tpos(q): return sx+(ex-sx)*q, sy+(ey-sy)*q-380*math.sin(math.pi*q), -25+385*q
    if tt0<=t<tt1:
        q=(t-tt0)/(tt1-tt0)
        for k in range(5,0,-1):
            qk=max(0,q-k*0.045); x,y,r_=tpos(ease(qk)) if False else tpos(qk)
            paste_c(S,TRIM,x,y,0.26,rot=r_,alpha=0.12*(6-k))
        x,y,r_=tpos(q); paste_c(S,TRIM,x,y,0.26,rot=r_)
    elif tt1<=t<st("X2")+0.6:
        q=min(1,(t-tt1)/0.15); bob=6*math.sin(t*5)
        paste_c(S,TRIM,ex,ey+190-jump(t)+bob,0.26*(1+0.15*(1-q)),rot=-8*q)
        if t<tt1+0.4: paste_c(S,emoji("💥",70),ex+40,ey+150-jump(t),pop((t-tt1)/0.12)*(1-(t-tt1)/0.4+0.2))
    logo(S)
    if t<ln_end("T1"): hookbar(S,"Männer, ihr tragt einen Pulli, ohne es zu wissen",(t-0.05)/0.25)
    elif cid!="X3": bigword(S,t)
    if cid in ("M2",) and t<st("M2")+1.2:
        z=1+0.2*ease((t-st("M2"))/0.2)*(1-ease((t-st("M2")-0.9)/0.3)); fx,fy=TX+235,H-330
        cw,ch=int(W/z),int(H/z); x0=int(min(W-cw,max(0,fx-cw*0.3))); y0=int(min(H-ch,max(0,fy-ch*0.6)))
        S=S.crop((x0,y0,x0+cw,y0+ch)).resize((W,H),Image.BILINEAR)
    if shk>0.5:
        rr=random.Random(int(t*30)); o=Image.new("RGBA",S.size,(20,20,30,255)); o.alpha_composite(S,(int(rr.uniform(-shk,shk)),int(rr.uniform(-shk,shk)))); S=o
    return S
if PREVIEW:
    ts=[float(x) for x in sys.argv[3].split(",")]
    ims=[frame(x).convert("RGB").resize((540,960)) for x in ts]
    out=Image.new("RGB",(540*len(ims),960))
    for k,im in enumerate(ims): out.paste(im,(540*k,0))
    out.save(OUT); sys.exit()
ev={"rimshot":[ln_end("T1")+0.05],"whoosh":[st("X1")+0.25,st("X2")-0.2,st("X3")-0.2],"pop_a":[st("X1")+0.2,st("X2")],"buzz":[st("X2")+0.6],"ding":[st("M2")],"laughs":[ln_end("T2")],"pop_b":[st("X3")]}
subprocess.run(["../../cb/venv/bin/python","../duo/music4.py",f"{TOTAL:.2f}","music.wav",json.dumps(ev)],check=True)
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgba","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-i","voice.wav","-i","music.wav","-i","music_sfx.wav",
  "-filter_complex","[1:a]apad,asplit=2[v][vsc];[2:a]volume=0.05[m0];[m0][vsc]sidechaincompress=threshold=0.02:ratio=6:attack=15:release=300[m];[3:a]volume=0.3[x];[v][m][x]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1:LRA=5[a]",
  "-map","0:v","-map","[a]","-t",f"{TOTAL:.2f}","-c:v","libx264","-preset","slow","-crf","18","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",OUT],stdin=subprocess.PIPE)
for k in range(int(TOTAL*FPS)): p.stdin.write(frame(k/FPS).tobytes())
p.stdin.close(); p.wait(); print("done",TOTAL)
