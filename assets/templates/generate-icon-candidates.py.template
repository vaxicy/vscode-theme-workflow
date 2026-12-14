# -*- coding: utf-8 -*-
"""Aquarelle Studio Theme - icon candidates. Code-drawn, transparent, flat."""
import io, math, os
from PIL import Image, ImageDraw, ImageFont

S=3; W=1024
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,"assets","logo-candidates")

ROSE=(252,217,225,255)
SAGE=(237,246,210,255)
SKY=(214,246,252,255)
OCHRE=(248,224,212,255)
LILAC=(241,225,253,255)
ROSE_D=(170,113,139,255)
SAGE_D=(109,143,112,255)
SKY_D=(101,171,200,255)
OCHRE_D=(165,148,69,255)
LILAC_D=(131,118,178,255)
INK=(62,58,82,255)
OUTLINE=None

LIGHT_BG=(214,212,220,255)
DARK_BG=(38,36,52,255)
LIGHT_INK=(62,58,82,255)
DARK_INK=(241,225,253,255)
FONT_DIR=r"C:\Windows\Fonts"
WASHES=[(ROSE,ROSE_D),(SAGE,SAGE_D),(SKY,SKY_D),(OCHRE,OCHRE_D),(LILAC,LILAC_D)]

def font(n,s):
    try: return ImageFont.truetype(os.path.join(FONT_DIR,n),s)
    except Exception: return ImageFont.load_default()
def scr(p): return (p[0]*S,p[1]*S)
def wd(v): return max(1,int(round(v*S)))
def canvas(): return Image.new("RGBA",(W*S,W*S),(0,0,0,0))
def finish(i): return i.resize((W,W),Image.LANCZOS)
def poly(d,pts,c): d.polygon([scr(p) for p in pts],fill=c)
def disc(d,ctr,r,c): d.ellipse([ctr[0]*S-r*S,ctr[1]*S-r*S,ctr[0]*S+r*S,ctr[1]*S+r*S],fill=c)
def rrect(d,b,r,c): d.rounded_rectangle([b[0]*S,b[1]*S,b[2]*S,b[3]*S],radius=r*S,fill=c)
def line(d,pts,c,w): d.line([scr(p) for p in pts],fill=c,width=wd(w),joint="curve")
def bez(p0,p1,p2,n=64):
    out=[]
    for i in range(n+1):
        t=i/n;u=1-t
        out.append((u*u*p0[0]+2*u*t*p1[0]+t*t*p2[0],u*u*p0[1]+2*u*t*p1[1]+t*t*p2[1]))
    return out

def cand_wash_stack():
    img=canvas();d=ImageDraw.Draw(img)
    rrect(d,(240,180,784,844),34,INK)
    for i,(c,dc) in enumerate(WASHES):
        y=230+i*118
        d.rounded_rectangle([280*S,y*S,744*S,(y+86)*S],radius=30*S,fill=c)
        disc(d,(694,y+43),20,dc)
    return finish(img)

def cand_brush():
    img=canvas();d=ImageDraw.Draw(img)
    cols=[ROSE,SAGE,SKY,OCHRE,LILAC]
    for i,c in enumerate(cols):
        y=250+i*112
        top=bez((180,y),(512,y-120+i*18),(844,y))
        line(d,top,c,78)
    return finish(img)

def cand_palette():
    img=canvas();d=ImageDraw.Draw(img)
    rrect(d,(190,200,834,830),46,LILAC)
    disc(d,(512,512),250,SAGE)
    disc(d,(690,370),72,(0,0,0,0))
    for i,(c,dc) in enumerate(WASHES):
        a=-math.pi/2+i*2*math.pi/5
        x=512+178*math.cos(a); y=512+178*math.sin(a)
        disc(d,(x,y),62,c)
        disc(d,(x-18,y-18),18,dc)
    return finish(img)

def cand_drop():
    img=canvas();d=ImageDraw.Draw(img)
    poly(d,[(512,160),(770,560),(512,860),(254,560)],ROSE)
    poly(d,[(512,160),(770,560),(512,600)],SAGE)
    poly(d,[(512,160),(512,600),(254,560)],SKY)
    poly(d,[(254,560),(512,600),(512,860)],OCHRE)
    poly(d,[(512,600),(770,560),(512,860)],LILAC)
    return finish(img)

def cand_paper():
    img=canvas();d=ImageDraw.Draw(img)
    rrect(d,(250,180,774,844),30,LILAC)
    for i,(c,dc) in enumerate(WASHES):
        y=250+i*116
        d.rounded_rectangle([290*S,y*S,734*S,(y+76)*S],radius=26*S,fill=c)
        line(d,[(320,y+38),(480,y+38)],dc,14)
    return finish(img)

def cand_easel():
    img=canvas();d=ImageDraw.Draw(img)
    line(d,[(512,560),(310,880)],INK,24)
    line(d,[(512,560),(714,880)],INK,24)
    line(d,[(380,770),(644,770)],INK,18)
    rrect(d,(300,220,724,620),24,LILAC)
    for i,(c,dc) in enumerate(WASHES):
        x=340+i*82
        disc(d,(x,420),46,c)
        disc(d,(x,520),30,dc)
    return finish(img)

CANDIDATES=[
 ("01","wash-stack",cand_wash_stack),("02","brush-strokes",cand_brush),
 ("03","palette",cand_palette),("04","colour-drop",cand_drop),
 ("05","paper-swatches",cand_paper),("06","easel",cand_easel),
]

def centered(d,ctr,text,f,col):
    b=d.textbbox((0,0),text,font=f)
    d.text((ctr[0]-(b[2]-b[0])/2-b[0],ctr[1]-(b[3]-b[1])/2-b[1]),text,font=f,fill=col)

def sheet(icons,bg,ink,path):
    cw,ch=420,540;m,g,h=40,26,118
    sw=m*2+cw*3+g*2;sh=m+h+ch*2+g+m
    im=Image.new("RGBA",(sw,sh),bg);d=ImageDraw.Draw(im)
    ft=font("segoeuib.ttf",40);fn=font("segoeuib.ttf",30)
    fna=font("segoeui.ttf",26);fs=font("segoeui.ttf",20)
    centered(d,(sw/2,m+34),"AQUARELLE STUDIO THEME",ft,ink)
    centered(d,(sw/2,m+82),"icon candidates",fs,ink)
    for i,(num,name,icon) in enumerate(icons):
        r,c=divmod(i,3);gx=m+c*(cw+g);gy=m+h+r*(ch+g)
        im.alpha_composite(icon.resize((260,260),Image.LANCZOS),(gx+(cw-260)//2,gy+30))
        centered(d,(gx+cw/2,gy+330),num,fn,ink)
        centered(d,(gx+cw/2,gy+372),name,fna,ink)
        centered(d,(gx+cw/2,gy+404),"1024 x 1024  PNG",fs,ink)
    save(im.convert("RGB"),path)

def strip(icons,path):
    sz,g,m=150,18,30
    sw=m*2+sz*len(icons)+g*(len(icons)-1);sh=m*2+sz+34
    im=Image.new("RGBA",(sw,sh),LIGHT_BG);d=ImageDraw.Draw(im)
    f=font("segoeuib.ttf",20)
    for i,(num,_n,icon) in enumerate(icons):
        x=m+i*(sz+g)
        im.alpha_composite(icon.resize((sz,sz),Image.LANCZOS),(x,m))
        centered(d,(x+sz/2,m+sz+16),num,f,LIGHT_INK)
    save(im.convert("RGB"),path)

def save(img,path):
    buf=io.BytesIO();img.save(buf,format="PNG")
    os.makedirs(os.path.dirname(path),exist_ok=True)
    with open(path,"wb") as fh: fh.write(buf.getvalue())

def main():
    os.makedirs(OUT,exist_ok=True)
    icons=[]
    for num,name,fn in CANDIDATES:
        icon=fn();box=icon.getbbox()
        if box is None: raise AssertionError(name+" empty")
        if box[0]<70 or box[1]<70 or box[2]>954 or box[3]>954:
            raise AssertionError(name+" out of safe area: "+str(box))
        save(icon,os.path.join(OUT,"%s-%s.png"%(num,name)))
        print("wrote",num,name,box)
        icons.append((num,name,icon))
    sheet(icons,LIGHT_BG,LIGHT_INK,os.path.join(OUT,"contact-light.png"))
    sheet(icons,DARK_BG,DARK_INK,os.path.join(OUT,"contact-dark.png"))
    strip(icons,os.path.join(OUT,"inline-strip.png"))
    print("wrote contact sheets")

if __name__=="__main__": main()
