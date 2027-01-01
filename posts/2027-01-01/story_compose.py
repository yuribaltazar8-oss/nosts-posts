import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw
W,H=1080,1920
BG=(246,239,224); NV=(2,36,108); INKC=(34,29,24); GOLD=(201,158,58); GREY=(110,104,96); CR=(251,248,240)
img=Image.new("RGB",(W,H),BG)
d=ImageDraw.Draw(img)
def c(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
y=185
c("1 DE JANEIRO  ·  DIA 1 DE 365",sans(32,True),y,NV); y+=95
for ln,f in [("Há quem comece o ano",serif(70,600)),("com dez metas.",serif(70,600)),
             ("E há quem escolha",serif(62,500,it=True)),("uma só palavra",serif(62,500,it=True)),
             ("para os 365 dias.",serif(62,500,it=True))]:
    c(ln,f,y,INKC if ln.startswith(('Há','com')) else NV); y+=84
y+=40
# quatro palavras em etiquetas
words=["Paz","Fé","Coragem","Calma"]
fw=serif(50,600); pad=34; gap=20; hh=90
tot=sum(d.textlength(w,font=fw)+2*pad for w in words)+gap*(len(words)-1)
x=(W-tot)/2
for i,w in enumerate(words):
    bw=d.textlength(w,font=fw)+2*pad
    d.rounded_rectangle([x,y,x+bw,y+hh],radius=45,fill=NV if i%2==0 else BG,outline=NV,width=4)
    d.text((x+pad,y+12),w,font=fw,fill=CR if i%2==0 else NV)
    x+=bw+gap
y+=hh+60
# cartão de resposta
M=110; h=290
d.rounded_rectangle([M,y,W-M,y+h],radius=36,fill=NV)
c("A SUA PALAVRA DE 2027",sans(32,True),y+50,GOLD)
c("Qual é?",serif(84,600),y+100,CR)
d.line([M+170,y+h-45,W-M-170,y+h-45],fill=GOLD,width=6)
y+=h+30
for ln in ["Responda aqui, numa palavra."]:
    c(ln,sans(42),y,GREY); y+=58
y+=40
# livro (cartão tipográfico – sem foto no repo)
d.line([260,y,W-260,y],fill=GOLD,width=3); y+=40
for ln in ["Para quem escolheu «fé»:","uma página por manhã, o ano inteiro."]:
    c(ln,serif(44,500,it=True),y,INKC); y+=58
y+=20
c("Café com Deus Pai",serif(60,600),y,NV); y+=78
c("Junior Rostirola",sans(30,True),y,GREY); y+=70
d.line([260,y,W-260,y],fill=GOLD,width=3); y+=45
c("Leia. Regresse a si.",serif(64,400,it=True),y,NV)
c(NAME+"  ·  #regresseasi",sans(28),H-105,GREY)
img.save('posts/2027-01-01/story_1.jpg',quality=92)
print(y)
