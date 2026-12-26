import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw
W,H=1080,1920
NV=(2,36,108); NV2=(10,50,132); CR=(251,248,240); GOLD=(214,174,78); SOFTC=(200,206,224)
img=Image.new("RGB",(W,H),NV)
d=ImageDraw.Draw(img)
M=110
y=130
d.text((M,y),"26 DE DEZEMBRO  ·  A OU B?",font=sans(32,True),fill=GOLD); y+=100
ft=serif(90,600)
for ln in ["O Natal passou.","A semana que falta","é sua."]:
    d.text((M,y),ln,font=ft,fill=CR); y+=104
y+=30
fq=sans(46,False)
for ln in ["Como vai passar os dias","até ao Ano Novo?"]:
    d.text((M,y),ln,font=fq,fill=SOFTC); y+=62
y+=50
def option(letter,lines,y):
    h=50+len(lines)*60+30
    d.rounded_rectangle([M,y,W-M,y+h],radius=34,fill=NV2,outline=GOLD,width=3)
    d.text((M+50,y+h/2-70),letter,font=serif(130,600),fill=GOLD)
    ty=y+40
    for ln in lines:
        d.text((M+200,ty),ln,font=sans(46,True),fill=CR); ty+=60
    return y+h
y=option("A",["Sofá, sobras da ceia","e uma série que","nunca mais acaba."],y)+32
y=option("B",["Sofá, sobras da ceia","e um livro que não","o deixa dormir."],y)+50
d.rounded_rectangle([M+60,y,W-M-60,y+140],radius=30,fill=CR)
t="Responda: A ou B"; f=sans(54,True)
d.text(((W-d.textlength(t,font=f))/2,y+40),t,font=f,fill=NV); y+=175
fs=serif(48,450,it=True)
for ln in ["Se respondeu B, a pilha de livros","por ler já está a sorrir."]:
    d.text(((W-d.textlength(ln,font=fs))/2,y),ln,font=fs,fill=SOFTC); y+=62
y+=50
t="Leia. Regresse a si."; f=serif(60,400,it=True)
d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=GOLD)
t=NAME+"  ·  #regresseasi"; f=sans(28)
d.text(((W-d.textlength(t,font=f))/2,H-95),t,font=f,fill=SOFTC)
img.save('posts/2026-12-26/story_1.jpg',quality=92)
print(y)
