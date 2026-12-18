import sys; sys.path.insert(0,'engine')
from render import *
from chat import emoji
from PIL import Image, ImageDraw
import numpy as np
W,H=1080,1920
CR=(246,239,224); GOLD=(205,166,80); SOFT=(178,186,206)
yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/W)**2+((yy-H*0.40)/H)**2)
k=np.clip(1-r*0.55,0.6,1)[...,None]
img=Image.fromarray((np.array([16,36,86])[None,None,:]*k).astype(np.uint8)).convert("RGB")
d=ImageDraw.Draw(img)
def C(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
y=150
C("CONFISSÃO DE LEITOR",sans(30,True),y,GOLD); y+=115
f=serif(92,600)
for ln in ["Há um livro seu","em casa de","outra pessoa."]:
    C(ln,f,y,CR); y+=106
y+=40
fs=serif(48,400,it=True)
for ln in ["Emprestou com todo o carinho.","Já passou mais de um ano.","E ninguém volta a falar do assunto."]:
    C(ln,fs,y,SOFT); y+=62
y+=45
fq=serif(74,600)
t="Qual é o seu caso?"; C(t,fq,y,CR); tw=d.textlength(t,font=fq); y+=98
d.line([((W-tw)/2+10,y),((W+tw)/2-10,y)],fill=GOLD,width=6); y+=60
fl=sans(46,True); fo=sans(40)
opts=[("A","Sim, e ainda sei quem foi","👀"),("B","Sim, mas já perdoei","🙂"),("C","Fui eu que não devolvi","💀")]
bx0,bx1=120,W-120
for L,txt,e in opts:
    d.rounded_rectangle([bx0,y,bx1,y+118],radius=28,outline=GOLD,width=4)
    d.text((bx0+40,y+32),L,font=fl,fill=GOLD)
    d.text((bx0+110,y+36),txt,font=fo,fill=CR)
    em=emoji(e,64)
    if em: img.paste(em,(bx1-40-64,y+27),em)
    y+=136
y+=10
C("Responda com a letra.",sans(34),y,SOFT); y+=85
fb=serif(50,500,it=True)
for ln in ["Este Natal, ofereça um livro.","Assim o seu fica na estante."]:
    C(ln,fb,y,CR); y+=64
y+=40
C("Leia. Regresse a si.",serif(52,400,it=True),y,GOLD)
C(NAME+"  ·  #regresseasi",sans(28),H-105,SOFT)
img.save('posts/2026-12-18/story_1.jpg',quality=92)
print(y)
