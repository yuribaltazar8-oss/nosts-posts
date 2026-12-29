import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W,H=1080,1920
NIGHT=(9,17,40); NV=(2,36,108); CR=(251,248,240); GOLD=(214,174,78); SOFTC=(190,198,220)
img=Image.new("RGB",(W,H),NIGHT)
# gradiente suave: mais claro em cima
top=Image.new("RGB",(W,H),(18,34,78)); m=Image.linear_gradient("L").resize((W,H)).point(lambda v:255-v)
img=Image.composite(top,img,m.point(lambda v:int(v*0.7)))
d=ImageDraw.Draw(img)
def C(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
y=105
C("MISTÉRIO PARA AS NOITES DE FÉRIAS",sans(30,True),y,GOLD); y+=95
L=100
d.text((L,y),"Imagine:",font=serif(80,600,it=True),fill=GOLD); y+=112
fb=serif(58,500)
for ln in ["Uma cabana junto ao lago.","",
           "Uma escritora que perdeu","as palavras.","",
           "E um detective que aparece","sempre na hora certa."]:
    if ln: d.text((L,y),ln,font=fb,fill=CR)
    y+=68 if ln else 24
y+=40
cv=Image.open('fotos/livros/capas/mulher-em-queda.png').convert("RGB")
ch=360; cw=int(cv.width*ch/cv.height); cv=cv.resize((cw,ch),Image.LANCZOS)
bx=(W-cw)//2
sh=Image.new("L",(W,H),0); ImageDraw.Draw(sh).rectangle([bx+12,y+18,bx+cw+12,y+ch+18],fill=170)
sh=sh.filter(ImageFilter.GaussianBlur(22))
img.paste(Image.new("RGB",(W,H),(0,4,16)),(0,0),sh)
img.paste(cv,(bx,y)); d=ImageDraw.Draw(img)
y+=ch+24
C("Mulher em Queda  ·  Colleen Hoover",sans(30,True),y,SOFTC); y+=70
C("Até onde lia esta noite?",sans(54,True),y,CR); y+=78
C("Responda com um emoji.",sans(40),y,SOFTC); y+=80
emo=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109)
def E(ch_):
    t=Image.new("RGBA",(140,140),(0,0,0,0)); ImageDraw.Draw(t).text((0,0),ch_,font=emo,embedded_color=True)
    return t.crop(t.getbbox()).resize((62,62),Image.LANCZOS)
opts=[("📖","Só mais um capítulo"),("🌙","Até às 3 da manhã"),("😳","Até ao fim, sem dormir")]
fo=sans(42,True)
for e,t in opts:
    bw=740; x0=(W-bw)//2
    d.rounded_rectangle([x0,y,x0+bw,y+96],radius=48,fill=(24,44,96),outline=GOLD,width=3)
    ei=E(e); img.paste(ei,(x0+40,y+17),ei); d=ImageDraw.Draw(img)
    d.text((x0+130,y+24),t,font=fo,fill=CR)
    y+=112
y+=10
C("Leia. Regresse a si.",serif(60,400,it=True),y,GOLD)
C(NAME+"  ·  #regresseasi",sans(28),H-95,SOFTC)
img.save('posts/2026-12-29/story_1.jpg',quality=92)
print("y final",y)
