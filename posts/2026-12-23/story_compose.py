import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw
W,H=1080,1920
NV=(14,30,72); INKB=(22,28,44); GOLD=(196,156,64); SOFT=(96,100,112)
img=paper(W,H,2312,base=(246,239,224),through=0.018).convert("RGB").resize((W,H))
d=ImageDraw.Draw(img)
def C(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
def wrap(t,f,maxw):
    out=[];cur=""
    for w in t.split():
        s=(cur+" "+w).strip()
        if d.textlength(s,font=f)<=maxw: cur=s
        else: out.append(cur); cur=w
    out.append(cur); return out
y=150
C("AMANHÃ É VÉSPERA DE NATAL",sans(30,True),y,GOLD); y+=80
ft=serif(80,600)
for ln in ["Quantos destes já","lhe aconteceram","esta semana?"]:
    C(ln,ft,y,NV); y+=96
y+=30
d.line([(400,y),(W-400,y)],fill=GOLD,width=6); y+=70
items=["Respondeu a 30 «Feliz Natal» sem ler nenhum.",
       "Foi ao mercado «só buscar uma coisa». Voltou com seis.",
       "Já contou quantas pessoas vêm almoçar. Três vezes.",
       "Ainda não teve 10 minutos só para si.",
       "O livro que começou em Novembro continua na página 12."]
fi=sans(42,False); X=150; BX=110
for i,t in enumerate(items):
    lines=wrap(t,fi,W-X-110)
    d.rounded_rectangle([BX-14,y+4,BX+30,y+48],radius=8,outline=NV,width=4)
    for ln in lines:
        d.text((X+20,y),ln,font=fi,fill=INKB); y+=56
    y+=34
y+=20
fq=sans(52,True)
d.rounded_rectangle([190,y,W-190,y+116],radius=28,outline=NV,width=4,fill=(250,245,234))
C("Responda: de 0 a 5",fq,y+30,NV); y+=170
fs=serif(48,500,it=True)
for ln in ["Se marcou o 4, pare hoje dez minutos.","Um capítulo chega."]:
    C(ln,fs,y,SOFT); y+=64
y+=50
C("Leia. Regresse a si.",serif(58,400,it=True),y,NV); y+=80
C(NAME+"  ·  #regresseasi",sans(28),H-120,SOFT)
img.save('posts/2026-12-23/story_1.jpg',quality=92)
print(y)
