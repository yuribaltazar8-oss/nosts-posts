import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw
W,H=1080,1920
NV=(14,30,72); INKB=(22,28,44); GOLD=(196,156,64); SOFT=(96,100,112)
img=paper(W,H,2512,base=(246,239,224),through=0.018).convert("RGB").resize((W,H))
d=ImageDraw.Draw(img)
def C(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
y=150
C("FELIZ NATAL  ·  25 DE DEZEMBRO",sans(30,True),y,GOLD); y+=110
ft=serif(92,600)
for ln in ["Hoje, as melhores","histórias estão","sentadas à sua mesa."]:
    C(ln,ft,y,NV); y+=104
y+=40
d.line([(440,y),(W-440,y)],fill=GOLD,width=6); y+=80
fb=sans(46,False)
for block in [["O avô que conta a mesma","história pela décima vez."],
              ["A tia que se lembra","do que os outros já esqueceram."],
              ["A criança que pede","«só mais uma»."]]:
    for ln in block:
        C(ln,fb,y,INKB); y+=60
    y+=28
y+=10
fs=serif(54,500,it=True)
for ln in ["Ouça-os com calma.","Os livros esperam por amanhã."]:
    C(ln,fs,y,SOFT); y+=70
y+=60
fq=sans(44,True)
d.rounded_rectangle([110,y,W-110,y+190],radius=30,outline=NV,width=4,fill=(250,245,234))
C("Quem é o melhor contador",fq,y+36,NV)
C("de histórias da sua família?",fq,y+100,NV); y+=230
C("Responda: avó, avô, tia, mãe…",sans(38,False),y,SOFT); y+=95
C("Leia. Regresse a si.",serif(62,400,it=True),y,NV); y+=80
C(NAME+"  ·  #regresseasi",sans(28),H-120,SOFT)
img.save('posts/2026-12-25/story_1.jpg',quality=92)
print(y)
