import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw
W,H=1080,1920
NV=(14,30,72); INKB=(22,28,44); GOLD=(196,156,64); SOFT=(96,100,112)
img=paper(W,H,2112,base=(246,239,224),through=0.018).convert("RGB").resize((W,H))
d=ImageDraw.Draw(img)
def C(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
y=140
C("CONTAGEM  ·  25 DE DEZEMBRO",sans(30,True),y,GOLD); y+=70
big=serif(300,600)
C("4",big,y,NV); y+=320
C("dias",serif(64,500,it=True),y,SOFT); y+=120
d.line([(380,y),(W-380,y)],fill=GOLD,width=6); y+=80
f=serif(78,600)
for ln in ["Em Moçambique,","o dia 25 chama-se","Dia da Família."]:
    C(ln,f,y,INKB); y+=94
y+=50
fi=serif(52,500,it=True)
for ln in ["Daqui a dez anos, ninguém se","lembra do presente. Lembra-se","de quem estava à mesa."]:
    C(ln,fi,y,SOFT); y+=68
y+=60
fq=sans(52,True)
C("Este ano, quem não pode",fq,y,NV); y+=68
C("faltar à sua mesa?",fq,y,NV); y+=110
d.rounded_rectangle([170,y,W-170,y+110],radius=28,outline=NV,width=4,fill=(250,245,234))
t="Responda com um nome 💛"
fo=sans(40,True)
t2="Responda com um nome"
C(t2,fo,y+30,NV); y+=170
C("Leia. Regresse a si.",serif(54,400,it=True),y,NV)
C(NAME+"  ·  #regresseasi",sans(28),H-120,SOFT)
img.save('posts/2026-12-21/story_1.jpg',quality=92)
print(y)
