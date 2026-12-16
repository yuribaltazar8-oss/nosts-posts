import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw, ImageFilter
import numpy as np
W,H=1080,1920
NV=(10,24,58); CR=(246,239,224); GOLD=(205,166,80); SOFT=(178,186,206)
# fundo azul Nostos escuro com vinheta suave
yy,xx=np.mgrid[0:H,0:W]; r=np.sqrt(((xx-W/2)/W)**2+((yy-H*0.42)/H)**2)
k=np.clip(1-r*0.55,0.6,1)[...,None]
base=np.array([16,36,86])[None,None,:]*k
img=Image.fromarray(base.astype(np.uint8)).convert("RGB")
d=ImageDraw.Draw(img)
def C(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
y=190
C("CURIOSIDADE  ·  O NATAL DOS LEITORES",sans(30,True),y,GOLD); y+=120
f=serif(94,600)
for ln in ["Há um país onde","a noite de 24","é dos livros."]:
    C(ln,f,y,CR); y+=108
y+=40
fs=serif(48,400,it=True)
for ln in ["Na Islândia, oferecem-se livros","na véspera de Natal. E muita gente","passa o resto da noite a ler o que recebeu."]:
    C(ln,fs,y,SOFT); y+=62
y+=50
C("Chamam-lhe Jólabókaflóð:",sans(40),y,CR); y+=64
fm=serif(60,600,it=True)
t="«a inundação de livros de Natal»"
C(t,fm,y,CR); tw=d.textlength(t,font=fm); y+=92
d.line([((W-tw)/2+10,y),((W+tw)/2-10,y)],fill=GOLD,width=6); y+=120
fq=serif(76,600)
C("Fazia isto em sua casa?",fq,y,CR); y+=130
fo=sans(56,True); bw=330; gap=60; x0=(W-2*bw-gap)/2
for i,(lab) in enumerate(["SIM","NÃO"]):
    x=x0+i*(bw+gap)
    d.rounded_rectangle([x,y,x+bw,y+130],radius=28,outline=GOLD,width=5)
    d.text((x+(bw-d.textlength(lab,font=fo))/2,y+30),lab,font=fo,fill=CR)
y+=190
C("Responda a este story",sans(34),y,SOFT); y+=110
C("Leia. Regresse a si.",serif(50,400,it=True),y,GOLD)
s=NAME+"  ·  #regresseasi"; C(s,sans(28),H-130,SOFT)
img.save('posts/2026-12-16/story_1.jpg',quality=92)
print(y)
