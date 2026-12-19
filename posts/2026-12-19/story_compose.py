import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw
W,H=1080,1920
NV=(14,30,72); INKB=(22,28,44); GOLD=(196,156,64); SOFT=(96,100,112)
img=paper(W,H,1912,base=(246,239,224),through=0.018).convert("RGB").resize((W,H))
d=ImageDraw.Draw(img)
def C(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
y=170
C("COMPLETE A FRASE  ·  FALTAM 12 DIAS",sans(30,True),y,GOLD); y+=110
f=serif(90,600)
for ln in ["Há palavras que se","adiam o ano inteiro."]:
    C(ln,f,y,INKB); y+=104
y+=40
fi=serif(54,500,it=True)
for ln in ["Ficam no rascunho, à espera","de um momento que não chega."]:
    C(ln,fi,y,SOFT); y+=70
y+=80
fq=serif(66,600)
for ln in ["Antes de o ano acabar,","quero dizer a alguém:"]:
    C(ln,fq,y,NV); y+=84
y+=40
d.line([(200,y+40),(W-200,y+40)],fill=GOLD,width=7); y+=130
opts=["Obrigado.","Desculpa.","Tenho saudades.","Tenho orgulho em si."]
fo=sans(40,True)
bx=[(110,540-15),(540+15,W-110)]
for row in range(2):
    for col in range(2):
        t=opts[row*2+col]; x0,x1=bx[col]
        d.rounded_rectangle([x0,y,x1,y+110],radius=26,outline=NV,width=4,fill=(250,245,234))
        tw=d.textlength(t,font=fo)
        if tw>x1-x0-40: fo2=sans(34,True); tw=d.textlength(t,font=fo2)
        else: fo2=fo
        d.text((x0+(x1-x0-tw)/2,y+(110-fo2.size)/2-4),t,font=fo2,fill=NV)
    y+=132
y+=40
C("Responda a este story com a sua.",sans(36),y,SOFT); y+=80
C("Depois, envie-a à pessoa certa.",sans(36,True),y,INKB); y+=58
C("Ainda vai a tempo.",sans(36,True),y,INKB); y+=120
C("Leia. Regresse a si.",serif(54,400,it=True),y,NV)
C(NAME+"  ·  #regresseasi",sans(28),H-120,SOFT)
img.save('posts/2026-12-19/story_1.jpg',quality=92)
print(y)
