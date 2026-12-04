import math, random
from PIL import Image, ImageDraw, ImageFont
OUT=(28,24,36)
def O(d,box,fill,w,kind="e",r=0):
    if kind=="e": d.ellipse(box,fill=fill,outline=OUT,width=w)
    elif kind=="r": d.rounded_rectangle(box,r,fill=fill,outline=OUT,width=w)
    elif kind=="p": d.polygon(box,fill=fill,outline=OUT,width=w)
def eyes(d,cx,cy,s,mood,blink,gap=62,R=30,pupil=(28,24,36),raise_right=False):
    for ex in (-1,1):
        x=cx+ex*gap*s; y=cy
        if blink: d.arc((x-R*s,y-R*0.6*s,x+R*s,y+R*0.6*s),20,160,fill=OUT,width=int(7*s)); continue
        r=R*s*(1.25 if mood=="shock" else 1)
        d.ellipse((x-r,y-r*1.1,x+r,y+r*1.1),fill=(255,255,255),outline=OUT,width=int(6*s))
        pr=r*(0.32 if mood=="shock" else 0.45); dx=0; dy=0
        if mood in ("smug","flirty"): dx=-ex*0+r*0.25; dy=r*0.2
        if mood=="annoyed": dy=-r*0.35
        d.ellipse((x-pr+dx,y-pr+dy,x+pr+dx,y+pr+dy),fill=pupil); d.ellipse((x-pr*0.35+dx+pr*0.3,y-pr*0.35+dy-pr*0.3,x+pr*0.15+dx+pr*0.3,y+pr*0.15+dy-pr*0.3),fill=(255,255,255))
        lid=None
        if mood in ("smug","flirty"): lid=0.45
        if mood=="annoyed": lid=0.55
        if mood=="sad": lid=0.3
        if lid: d.chord((x-r-2,y-r*1.1-2,x+r+2,y+r*1.1+2),180,360,fill=None) ; d.pieslice((x-r,y-r*1.1,x+r,y-r*1.1+2*r*1.1*lid*1.6),180,360,fill=(0,0,0,0))
def lids(d,cx,cy,s,mood,skin,gap=62,R=30):
    for ex in (-1,1):
        x=cx+ex*gap*s; y=cy; r=R*s
        f={"smug":0.5,"flirty":0.55,"annoyed":0.62,"sad":0.35}.get(mood)
        if f:
            d.rectangle((x-r-3,y-r*1.12-3,x+r+3,y-r*1.12+2*r*1.12*f),fill=skin)
            d.line((x-r-2,y-r*1.12+2*r*1.12*f,x+r+2,y-r*1.12+2*r*1.12*f),fill=OUT,width=int(7*s))
def mouth(d,cx,my,s,mood,talk,teeth_gap=False,lip=None,w=48):
    if talk>0.05:
        h=(18+40*talk)*s; ww=w*s*(0.8+0.3*talk)
        d.ellipse((cx-ww,my-h/2,cx+ww,my+h/2),fill=(110,25,45),outline=OUT,width=int(6*s))
        d.chord((cx-ww*0.75,my-h/2+3*s,cx+ww*0.75,my+h*0.05),180,360,fill=(255,255,255))
        if teeth_gap: d.rectangle((cx-4*s,my-h/2+3*s,cx+4*s,my),fill=(110,25,45))
        d.ellipse((cx-ww*0.4,my+h*0.1,cx+ww*0.4,my+h/2-3*s),fill=(230,90,110))
        if lip: d.ellipse((cx-ww,my-h/2,cx+ww,my+h/2),outline=lip,width=int(7*s))
        return
    if mood in ("smug","flirty"):
        d.arc((cx-w*1.1*s,my-30*s,cx+w*0.7*s,my+16*s),15,150,fill=lip or OUT,width=int(9*s))
    elif mood=="shock":
        d.ellipse((cx-22*s,my-26*s,cx+22*s,my+26*s),fill=(110,25,45),outline=OUT,width=int(6*s))
    elif mood=="annoyed":
        d.line((cx-34*s,my+2*s,cx+30*s,my-6*s),fill=lip or OUT,width=int(9*s))
    elif mood=="sad":
        d.arc((cx-36*s,my,cx+36*s,my+40*s),200,340,fill=lip or OUT,width=int(9*s))
    else:
        d.chord((cx-w*s,my-30*s,cx+w*s,my+34*s),0,180,fill=(110,25,45),outline=OUT,width=int(6*s))
        d.chord((cx-w*0.8*s,my-6*s,cx+w*0.8*s,my+10*s),0,180,fill=(255,255,255))
        if teeth_gap: d.rectangle((cx-4*s,my+1*s,cx+4*s,my+12*s),fill=(110,25,45))
def hand(d,x,y,s,SK,rot=0,point=None):
    s=s*1.5
    O(d,(x-38*s,y-32*s,x+38*s,y+32*s),SK,int(7*s))
    for k in range(4):
        a=math.radians(rot-60+k*30); fx=x+48*s*math.cos(a); fy=y+48*s*math.sin(a)
        d.line((x+20*s*math.cos(a),y+20*s*math.sin(a),fx,fy),fill=OUT,width=int(22*s)); d.line((x+20*s*math.cos(a),y+20*s*math.sin(a),fx,fy),fill=SK,width=int(13*s))
def gestures(im,d,g,cx,cy,s,SK,sarah=False):
    if not g: return
    if g=="facepalm":
        d.line((cx+170*s,cy+460*s,cx+10*s,cy+20*s),fill=OUT,width=int(110*s)); d.line((cx+170*s,cy+460*s,cx+10*s,cy+20*s),fill=(110,205,185) if sarah else (255,135,40),width=int(94*s))
        O(d,(cx-90*s,cy-90*s,cx+60*s,cy+10*s),SK,int(7*s))
        for k in range(4): d.line((cx-70*s+k*38*s,cy-80*s,cx-80*s+k*38*s,cy-150*s),fill=OUT,width=int(26*s)); d.line((cx-70*s+k*38*s,cy-80*s,cx-80*s+k*38*s,cy-148*s),fill=SK,width=int(16*s))
    elif g=="shrug":
        for ex in (-1,1): hand(d,cx+ex*215*s,cy+200*s,s,SK,rot=-90)
    elif g=="point_down":
        x=cx-190*s if sarah else cx+190*s; y=cy+240*s; s=s*1.5
        O(d,(x-36*s,y-32*s,x+36*s,y+32*s),SK,int(7*s)); d.line((x,y+20*s,x,y+90*s),fill=OUT,width=int(24*s)); d.line((x,y+20*s,x,y+88*s),fill=SK,width=int(14*s))
    elif g=="wink":
        x=cx+66*s; y=cy-35*s+(0 if sarah else -27*s)
        d.ellipse((x-40*s,y-42*s,x+40*s,y+40*s),fill=SK); d.arc((x-30*s,y-16*s,x+30*s,y+16*s),20,160,fill=OUT,width=int(8*s))
    elif g=="fist":
        hand(d,cx+(170 if not sarah else -170)*s,cy+180*s,s,SK,rot=-90)

def kevin(W=520,mood="happy",talk=0.0,blink=False,t=0.0,hold=None,hx=0,hy=0,tilt=0,gesture=None,cap=True,beard=True,hoodie=None,capc=None,skin=None,tag="KEV",hairstyle=None,stubble=False,specs=False,beardc=None,sk=None,earring=False,hairc=(25,22,30),buff=False):
    s=W/520; H=int(W*1.6); im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    cx=W/2; cy=350*s+5*s*math.sin(t*3)
    SK=sk or (242,192,150); SH=tuple(max(0,c-22) for c in SK); BE=beardc or (110,70,35); BE2=tuple(max(0,c-30) for c in BE)
    if hairstyle=="quiff": BE2=hairc
    if buff:
        SKb=sk or (242,192,150); SKd=tuple(max(0,c-35) for c in SKb); TK=hoodie or (25,25,30); w9=int(9*s)
        # Arme seitlich (prall)
        for ex in (-1,1):
            O(d,(cx+ex*200*s-55*s,cy+300*s,cx+ex*200*s+55*s,H+60),SKb,w9,"r",int(55*s))
            O(d,(cx+ex*198*s-60*s,cy+370*s,cx+ex*198*s+60*s,cy+520*s),SKb,w9)
            d.arc((cx+ex*198*s-40*s,cy+395*s,cx+ex*198*s+30*s,cy+470*s),200,300,fill=(255,235,215),width=int(7*s))
        # Trapez/Nacken
        d.polygon([(cx-70*s,cy+150*s),(cx+70*s,cy+150*s),(cx+190*s,cy+265*s),(cx-190*s,cy+265*s)],fill=SKb,outline=OUT,width=w9)
        # Tanktop V-Form
        d.polygon([(cx-185*s,cy+270*s),(cx-95*s,cy+260*s),(cx,cy+330*s),(cx+95*s,cy+260*s),(cx+185*s,cy+270*s),(cx+150*s,H+60),(cx-150*s,H+60)],fill=TK,outline=OUT,width=w9)
        for ex in (-1,1):
            d.arc((cx+ex*80*s-90*s,cy+300*s,cx+ex*80*s+90*s,cy+430*s),0 if ex<0 else 90,90 if ex<0 else 180,fill=tuple(min(255,c+45) for c in TK),width=int(8*s))
        for k in range(3): d.line((cx-40*s,cy+460*s+k*55*s,cx+40*s,cy+460*s+k*55*s),fill=tuple(min(255,c+30) for c in TK),width=int(6*s))
        d.line((cx,cy+430*s,cx,H),fill=tuple(min(255,c+30) for c in TK),width=int(6*s))
        # Schultern (Deltas)
        for ex in (-1,1): O(d,(cx+ex*185*s-72*s,cy+235*s,cx+ex*185*s+72*s,cy+375*s),SKb,w9)
    else:
        O(d,(cx-200*s,cy+230*s,cx+200*s,H+80),hoodie or (255,135,40),int(9*s),"r",int(110*s))
        d.rounded_rectangle((cx-200*s+10,cy+300*s,cx-120*s,H),40,fill=tuple(max(0,c-20) for c in (hoodie or (255,135,40))))
    if tag=="KEV": d.ellipse((cx+40*s,cy+330*s,cx+120*s,cy+390*s),fill=(200,30,40)); d.ellipse((cx+95*s,cy+370*s,cx+125*s,cy+400*s),fill=(200,30,40))  # Ketchup
    if not buff: d.line((cx-40*s,cy+235*s,cx-50*s,cy+330*s),fill=OUT,width=int(7*s)); d.line((cx+40*s,cy+235*s,cx+50*s,cy+330*s),fill=OUT,width=int(7*s))
    # Goldkette
    d.arc((cx-90*s,cy+150*s,cx+90*s,cy+300*s),20,160,fill=(240,190,40),width=int(10*s))
    O(d,(cx-40*s,cy+270*s,cx+40*s,cy+320*s),(250,200,50),int(5*s),"r",int(10*s))
    d.text((cx,cy+296*s),tag,font=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf",int(26*s)),fill=OUT,anchor="mm")
    body=im; im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    # Ohren
    for ex in (-1,1): O(d,(cx+ex*175*s-28*s,cy-20*s,cx+ex*175*s+28*s,cy+60*s),SK,int(7*s))
    # Kopf (breit)
    O(d,(cx-180*s,cy-190*s,cx+180*s,cy+170*s),SK,int(9*s))
    d.chord((cx-170*s,cy-40*s,cx-60*s,cy+150*s),90,270,fill=SH)
    if beard:
        # Bart: zottelig
        rnd=random.Random(3); pts=[]
        for k in range(29):
            a=math.radians(10+k*160/28); rr=(175+rnd.uniform(5,40))*s
            pts.append((cx+rr*math.cos(a),cy+20*s+rr*0.95*math.sin(a)))
        pts=[(cx-172*s,cy+10*s)]+pts[::-1]+[(cx+172*s,cy+10*s)]
        d.polygon([(cx+172*s,cy+10*s)]+[(cx+(175+rnd.uniform(5,40))*s*math.cos(math.radians(10+k*160/28)),cy+20*s+(175+rnd.uniform(5,40))*s*0.95*math.sin(math.radians(10+k*160/28))) for k in range(29)]+[(cx-172*s,cy+10*s)],fill=BE,outline=OUT,width=int(7*s))
        for k in range(40):
            x=cx+rnd.uniform(-150,150)*s; y=cy+rnd.uniform(60,190)*s
            d.line((x,y,x+rnd.uniform(-8,8)*s,y+rnd.uniform(10,22)*s),fill=BE2,width=int(4*s))
        for k in range(6):
            x=cx+rnd.uniform(-120,120)*s; y=cy+rnd.uniform(110,180)*s; d.polygon([(x,y),(x+10*s,y+4*s),(x+3*s,y+11*s)],fill=(245,200,70))  # Chipskrümel
        # Schnurrbart
        d.chord((cx-80*s,cy+40*s,cx+80*s,cy+110*s),180,360,fill=BE,outline=OUT,width=int(6*s))
    if stubble:
        sc=tuple(max(0,c-45) for c in SK)
        d.chord((cx-165*s,cy-10*s,cx+165*s,cy+172*s),10,170,fill=sc)
        O(d,(cx-38*s,cy+128*s,cx+38*s,cy+172*s),hairc,int(5*s),"r",int(14*s))
        d.chord((cx-70*s,cy+70*s,cx+70*s,cy+118*s),180,360,fill=hairc)
    # Nase (Knolle)
    O(d,(cx-34*s,cy-10*s,cx+34*s,cy+52*s),(235,160,130),int(6*s))
    if skin:
        rr=random.Random(7)
        for k in range(26 if skin=="red" else 9):
            x=cx+rr.choice((-1,1))*rr.uniform(60,160)*s; y=cy+rr.uniform(20,150)*s
            if skin=="red": d.ellipse((x-7*s,y-7*s,x+7*s,y+7*s),fill=(225,70,70))
            else: d.ellipse((x-13*s,y-13*s,x+13*s,y+13*s),fill=(220,90,80),outline=(170,50,50),width=int(3*s)); d.ellipse((x-4*s,y-6*s,x+3*s,y+1*s),fill=(255,240,200))
        if skin=="red":
            for ex in (-1,1): d.ellipse((cx+ex*110*s-55*s,cy+60*s,cx+ex*110*s+55*s,cy+140*s),fill=(240,140,130))
    # Cap verkehrt
    if cap:
        O(d,(cx-185*s,cy-245*s,cx+185*s,cy-70*s),capc or (40,100,220),int(9*s))
        d.rectangle((cx-190*s,cy-130*s,cx+190*s,cy-60*s),fill=SK); d.line((cx-176*s,cy-128*s,cx+176*s,cy-128*s),fill=OUT,width=int(9*s))
        O(d,(cx-80*s,cy-160*s,cx+80*s,cy-112*s),tuple(max(0,c-25) for c in (capc or (40,100,220))),int(7*s),"r",int(16*s))
        d.rectangle((cx-36*s,cy-152*s,cx+36*s,cy-126*s),fill=(220,230,255))
    elif hairstyle=="quiff":
        d.chord((cx-183*s,cy-193*s,cx+183*s,cy-25*s),196,344,fill=hairc,outline=OUT,width=int(9*s))
        O(d,(cx-150*s,cy-275*s,cx+120*s,cy-140*s),hairc,int(9*s))
        d.arc((cx-110*s,cy-255*s,cx+60*s,cy-170*s),200,320,fill=(110,110,130),width=int(9*s))
        for ex in (-1,1): d.rectangle((cx+ex*168*s-(16*s if ex>0 else 0),cy-130*s,cx+ex*168*s+(0 if ex>0 else 16*s),cy-20*s),fill=hairc)
    else:
        d.ellipse((cx-90*s,cy-170*s,cx-20*s,cy-130*s),fill=(255,235,215))
        for k,dx in enumerate((-30,0,28)):
            d.line((cx+dx*s,cy-188*s,cx+dx*s+8*s*math.sin(t*6+k),cy-250*s),fill=OUT,width=int(6*s))
    # Augen
    eyes(d,cx,cy-62*s,s,mood,blink,gap=70,R=34)
    if not blink: lids(d,cx,cy-62*s,s,mood,SK,gap=70,R=34)
    if specs:
        for ex in (-1,1): d.ellipse((cx+ex*70*s-52*s,cy-62*s-50*s,cx+ex*70*s+52*s,cy-62*s+50*s),outline=(30,30,40),width=int(10*s))
        d.line((cx-18*s,cy-66*s,cx+18*s,cy-66*s),fill=(30,30,40),width=int(9*s))
    if earring: d.ellipse((cx-175*s-12*s,cy+52*s,cx-175*s+12*s,cy+76*s),fill=(250,200,50),outline=OUT,width=int(4*s))
    # Augenbrauen buschig
    for ex in (-1,1):
        x=cx+ex*70*s; y=cy-118*s
        if mood=="annoyed" or mood=="sad": y2=y+(12 if ex>0 else -12)*s*(1 if mood=="sad" else -1)
        else: y2=y
        dy=-14*s if mood=="shock" else 0
        d.line((x-34*s,(y if ex<0 else y2)+dy,x+34*s,(y2 if ex<0 else y)+dy),fill=BE2,width=int(16*s))
    # Mund im Bart
    mouth(d,cx,cy+118*s,s,mood,talk,teeth_gap=True,w=42)
    # Zahnstocher
    if talk<0.05 and mood not in ("shock",): d.line((cx+30*s,cy+118*s,cx+95*s,cy+100*s),fill=(225,190,120),width=int(7*s))
    if mood=="shock":
        d.ellipse((cx+160*s,cy-150*s,cx+190*s,cy-100*s),fill=(120,200,255),outline=OUT,width=int(4*s))  # Schweißtropfen
    if gesture=='tear': d.ellipse((cx-90*s,cy-30*s,cx-60*s,cy+20*s),fill=(120,200,255),outline=OUT,width=int(4*s))
    head=im.rotate(tilt,center=(cx,cy+150*s),resample=Image.BICUBIC)
    if buff:
        hs=0.74; hw,hh=int(head.width*hs),int(head.height*hs); head=head.resize((hw,hh),Image.LANCZOS)
        im=body; im.alpha_composite(head,(int(cx-cx*hs+hx*s),int(cy+175*s-(cy+175*s)*hs+hy*s)))
    else:
        im=body; im.alpha_composite(head,(int(hx*s),int(hy*s)))
    d=ImageDraw.Draw(im)
    gestures(im,d,gesture,cx+hx*s,cy+hy*s,s,SK)
    if hold is not None:
        hw=int(250*s); hh=int(hold.height*hw/hold.width); h2=hold.resize((hw,hh),Image.LANCZOS)
        im.alpha_composite(h2,(int(cx+10*s),int(cy+230*s)))
        for ex in (40,240): O(d,(cx+ex*s-32*s,cy+330*s,cx+ex*s+32*s,cy+392*s),SK,int(7*s))
    return im
def sarah(W=520,mood="smug",talk=0.0,blink=False,t=0.0,hold=None,hx=0,hy=0,tilt=0,gesture=None,hair=None,pulli=None,glasses=True,oma=False,face=None,neck=None,curls=False):
    s=W/520; H=int(W*1.6); im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    cx=W/2; cy=390*s+5*s*math.sin(t*3+1)
    SK=neck or (252,212,182); FACE=face or SK; HA=hair or (95,50,30); RED=(220,40,60); PU=pulli or (110,205,185); PU2=tuple(max(0,c-20) for c in PU)
    # Pulli
    O(d,(cx-190*s,cy+220*s,cx+190*s,H+80),PU,int(9*s),"r",int(110*s))
    for k in range(5): d.line((cx-150*s+k*70*s,cy+300*s,cx-150*s+k*70*s,H),fill=PU2,width=int(10*s))
    d.chord((cx-80*s,cy+190*s,cx+80*s,cy+290*s),0,180,fill=SK,outline=OUT,width=int(7*s))
    O(d,(cx-45*s,cy+120*s,cx+45*s,cy+230*s),SK,int(8*s),"r",int(22*s))
    if oma:
        for k in range(9):
            a=math.radians(20+k*140/8); px=cx+110*s*math.cos(a); py=cy+235*s+50*s*math.sin(a); d.ellipse((px-13*s,py-13*s,px+13*s,py+13*s),fill=(250,248,240),outline=OUT,width=int(3*s))
    body=im; im=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    # Haare hinten
    if curls:
        HD=tuple(max(0,c-35) for c in HA); HL=tuple(min(255,c+40) for c in HA)
        pts=[]
        for k in range(15):
            a=math.radians(200+k*10); pts.append((cx+215*s*math.cos(a),cy-20*s+215*s*math.sin(a)))
        for side in (-1,1):
            for k in range(6): pts.append((cx+side*(205+8*math.sin(k*1.7))*s,cy+(20+k*58)*s))
            for k in range(3): pts.append((cx+side*(150-k*10)*s,cy+(250+k*45)*s))
        for (px,py) in pts: d.ellipse((px-62*s,py-62*s,px+62*s,py+62*s),fill=HA,outline=OUT,width=int(7*s))
        for (px,py) in pts:
            d.ellipse((px-56*s,py-56*s,px+56*s,py+56*s),fill=HA)
        for i,(px,py) in enumerate(pts):
            d.arc((px-34*s,py-34*s,px+34*s,py+34*s),200+i*23,470+i*23,fill=HD,width=int(7*s))
            d.arc((px-40*s,py-44*s,px+10*s,py),200,290,fill=HL,width=int(6*s))
    O(d,(cx-185*s,cy-170*s,cx+185*s,cy+200*s),HA,int(9*s),"r",int(160*s))
    # Kopf
    O(d,(cx-165*s,cy-175*s,cx+165*s,cy+165*s),FACE,int(9*s))
    # Creolen
    for ex in (-1,1): d.ellipse((cx+ex*165*s-26*s,cy+30*s,cx+ex*165*s+26*s,cy+92*s),outline=(240,185,40),width=int(9*s))
    # Pony + Dutt + Bleistift
    d.chord((cx-175*s,cy-200*s,cx+175*s,cy-10*s),180,360,fill=HA,outline=OUT,width=int(9*s))
    d.pieslice((cx-90*s,cy-190*s,cx+200*s,cy+40*s),200,290,fill=HA)
    if curls:
        HD=tuple(max(0,c-35) for c in HA)
        for k in range(6):
            px=cx+(-140+k*56)*s; py=cy-(150+18*math.sin(k*1.3))*s
            d.ellipse((px-46*s,py-46*s,px+46*s,py+46*s),fill=HA,outline=OUT,width=int(6*s)); d.ellipse((px-40*s,py-40*s,px+40*s,py+40*s),fill=HA)
            d.arc((px-24*s,py-24*s,px+24*s,py+24*s),190+k*40,460+k*40,fill=HD,width=int(6*s))
    else:
        d.line((cx-150*s,cy-330*s,cx+20*s,cy-210*s),fill=(250,200,40),width=int(18*s)); d.polygon([(cx-150*s,cy-330*s),(cx-170*s,cy-345*s),(cx-140*s,cy-345*s)],fill=(240,200,160))
        O(d,(cx-95*s,cy-345*s,cx+95*s,cy-170*s),HA,int(9*s))
        d.arc((cx-60*s,cy-320*s,cx+60*s,cy-200*s),200,330,fill=(130,75,45),width=int(8*s))
    # Sommersprossen + Rouge
    rnd=random.Random(5)
    for ex in (-1,1):
        d.ellipse((cx+ex*100*s-34*s,cy+35*s,cx+ex*100*s+34*s,cy+68*s),fill=(250,165,165))
        for k in range(6): x=cx+ex*(70+rnd.uniform(0,60))*s; y=cy+rnd.uniform(0,40)*s; d.ellipse((x-4*s,y-4*s,x+4*s,y+4*s),fill=(200,120,80))
    # Augen (groß, Wimpern)
    eyes(d,cx,cy-35*s,s,mood,blink,gap=66,R=33)
    if not blink:
        lids(d,cx,cy-35*s,s,mood,FACE,gap=66,R=33)
        for ex in (-1,1):
            x=cx+ex*66*s; y=cy-35*s-37*s
            for k in (-1,0,1): d.line((x+k*14*s,y+4*s,x+k*20*s+ex*8*s,y-14*s),fill=OUT,width=int(6*s))
    # Katzenaugen-Brille rot
    for ex in ((-1,1) if glasses else ()):
        x=cx+ex*66*s; y=cy-35*s
        d.polygon([(x-58*s,y-40*s),(x+58*s,y-48*s) if ex>0 else (x+50*s,y-40*s),(x+62*s,y+30*s) if ex>0 else (x+50*s,y+34*s),(x-50*s,y+34*s) if ex>0 else (x-62*s,y+30*s),(x-58*s,y-48*s) if ex<0 else (x-50*s,y-40*s)],outline=RED,width=int(11*s))
    if glasses: d.line((cx-14*s,cy-45*s,cx+14*s,cy-45*s),fill=RED,width=int(9*s))
    # Augenbrauen: rechte immer hochgezogen (Markenzeichen)
    for ex in (-1,1):
        x=cx+ex*66*s; y=cy-112*s
        up=(-26*s if ex>0 else 0)
        if mood=="annoyed": up=(-30*s if ex>0 else 8*s)
        if mood=="shock": up=-30*s
        if mood=="flirty": up=(-34*s if ex>0 else -6*s)
        d.arc((x-36*s,y-18*s+up,x+36*s,y+18*s+up),200,340,fill=HA,width=int(12*s))
    # Nase
    d.arc((cx-16*s,cy+5*s,cx+16*s,cy+35*s),300,90,fill=OUT,width=int(6*s))
    if oma:
        for k in range(3): d.arc((cx-70*s,cy-150*s+k*16*s,cx+70*s,cy-100*s+k*16*s),200,340,fill=(200,150,120),width=int(5*s))
        for ex in (-1,1): d.arc((cx+ex*95*s-30*s,cy+40*s,cx+ex*95*s+30*s,cy+110*s),(90 if ex<0 else 270)-60,(90 if ex<0 else 270)+60,fill=(200,150,120),width=int(5*s))
    mouth(d,cx,cy+85*s,s,mood,talk,lip=RED,w=44)
    if talk<0.05 and mood in ("smug","flirty","happy"): d.arc((cx-50*s,cy+55*s,cx+34*s,cy+103*s),20,150,fill=RED,width=int(12*s))
    head=im.rotate(tilt,center=(cx,cy+150*s),resample=Image.BICUBIC); im=body; im.alpha_composite(head,(int(hx*s),int(hy*s))); d=ImageDraw.Draw(im)
    gestures(im,d,gesture,cx+hx*s,cy+hy*s,s,SK,sarah=True)
    if hold is not None:
        hw=int(240*s); hh=int(hold.height*hw/hold.width); h2=hold.resize((hw,hh),Image.LANCZOS)
        im.alpha_composite(h2,(int(cx-hw-10*s),int(cy+210*s)))
        for ex in (-230,-40): O(d,(cx+ex*s-32*s,cy+330*s,cx+ex*s+32*s,cy+392*s),SK,int(7*s))
    return im
if __name__=="__main__":
    ims=[kevin(mood=m,talk=tk) for m,tk in (("happy",0),("smug",0),("shock",0),("sad",0),("happy",0.8))]+[sarah(mood=m,talk=tk) for m,tk in (("smug",0),("flirty",0),("annoyed",0),("happy",0),("smug",0.7))]
    W=sum(i.width for i in ims); o=Image.new("RGBA",(W,ims[0].height),(200,220,240,255)); x=0
    for i in ims: o.alpha_composite(i,(x,0)); x+=i.width
    o.resize((W//3,o.height//3)).save("figs_chk.png")
