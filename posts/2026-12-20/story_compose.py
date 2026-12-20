import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw
W,H=1080,1920
NV=(14,30,72); CR=(246,239,224); GOLD=(206,166,74); SOFTC=(196,200,214)
img=Image.new("RGB",(W,H),NV)
g=np.linspace(0,1,H)[:,None]
arr=np.array(img).astype(float)
arr=arr*(1-0.35*g[...,None]*0)+0
img=Image.fromarray(np.clip(arr,0,255).astype(np.uint8))
d=ImageDraw.Draw(img)
def C(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
y=110
C("PERFIL DO LIVRO",sans(32,True),y,GOLD); y+=90
f=serif(86,600)
for ln in ["Já guardou um","segredo que não","era seu?"]:
    C(ln,f,y,CR); y+=98
y+=30
fi=serif(50,500,it=True)
for ln in ["Merit Voss guarda vários, numa","família que vive numa antiga igreja.","Até ao dia em que se cansa de calar."]:
    C(ln,fi,y,SOFTC); y+=62
y+=45
# cartão do livro (tipográfico)
bx0,bx1=250,W-250; by0=y; by1=y+340
d.rounded_rectangle([bx0+14,by0+16,bx1+14,by1+16],radius=10,fill=(8,18,46))
d.rounded_rectangle([bx0,by0,bx1,by1],radius=10,fill=CR)
d.rectangle([bx0,by0,bx0+26,by1],fill=(226,214,190))
ty=by0+55
ft=serif(58,700)
for ln in ["As Mil Partes","do Meu Coração"]:
    d.text((bx0+13+(bx1-bx0-d.textlength(ln,font=ft))/2,ty),ln,font=ft,fill=NV); ty+=70
d.line([(W/2-70,ty+30),(W/2+70,ty+30)],fill=GOLD,width=5)
fa=sans(34,True); a="COLLEEN HOOVER"
d.text((bx0+13+(bx1-bx0-d.textlength(a,font=fa))/2,ty+70),a,font=fa,fill=(60,64,80))
y=by1+70
C("Para quem já se calou",sans(40),y,CR); y+=54
C("para manter a paz em casa.",sans(40),y,CR); y+=90
C("E você: contava ou calava?",serif(60,600),y,GOLD); y+=100
opts=["CONTAVA","CALAVA"]; fo=sans(42,True)
bxs=[(150,525),(555,930)]
for t,(x0,x1) in zip(opts,bxs):
    d.rounded_rectangle([x0,y,x1,y+110],radius=55,outline=CR,width=4)
    d.text((x0+(x1-x0-d.textlength(t,font=fo))/2,y+30),t,font=fo,fill=CR)
y+=150
C("Responda a este story.",sans(36),y,SOFTC); y+=56
C("Peça o livro no WhatsApp 87\u00a0943\u00a01217",sans(36,True),y,CR); y+=90
C("Leia. Regresse a si.",serif(56,400,it=True),y,GOLD)
C(NAME+"  ·  #regresseasi",sans(28),H-90,SOFTC)
img.save('posts/2026-12-20/story_1.jpg',quality=92)
print(y)
