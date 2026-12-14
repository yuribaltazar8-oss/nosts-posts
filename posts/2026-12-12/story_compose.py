import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw
W,H=1080,1920
NV=(14,30,70); GOLD=(201,162,74); GR=(95,92,86)
img=paper(W,H,1212,base=(246,239,224),through=0.0,vignette=0.10).convert("RGB")
d=ImageDraw.Draw(img)
M=95; y=170
d.text((M,y),"QUIZ · MOÇAMBIQUE QUE LÊ",font=sans(32,True),fill=GOLD); y+=90
f=serif(86,600)
for ln in wrap(d,"Quem foi o primeiro escritor africano a vencer o Prémio Camões?",f,W-2*M):
    d.text((M,y),ln,font=f,fill=NV); y+=100
y+=20
f2=serif(54,450,it=True)
d.text((M,y),"O maior prémio da língua portuguesa.",font=f2,fill=GR); y+=130
fo=sans(54,True); fl=sans(54)
for k,t in [("A","Um angolano"),("B","Um moçambicano"),("C","Um cabo-verdiano")]:
    bx=[M,y,W-M,y+120]
    d.rounded_rectangle(bx,radius=22,outline=NV,width=4)
    d.text((M+40,y+28),k,font=fo,fill=GOLD)
    d.text((M+120,y+28),t,font=fl,fill=NV); y+=150
y+=50
f3=serif(60,600)
for ln in ["Responda com a letra."]:
    d.text(((W-d.textlength(ln,font=f3))/2,y),ln,font=f3,fill=NV); y+=80
tw=d.textlength("Responda com a letra.",font=f3); x0=(W-tw)/2+d.textlength("Responda com a ",font=f3)
d.line([(x0,y-8),((W+tw)/2-10,y-8)],fill=GOLD,width=6)
y+=40
# resposta de cabeça para baixo
ans=Image.new("RGBA",(W-2*M,150),(0,0,0,0)); da=ImageDraw.Draw(ans); fa=sans(30)
for i,ln in enumerate(["Resposta: B. José Craveirinha, poeta nascido em","Lourenço Marques (hoje Maputo), venceu em 1991."]):
    da.text(((ans.width-da.textlength(ln,font=fa))/2,20+i*44),ln,font=fa,fill=GR)
ans=ans.rotate(180)
img.paste(ans,(M,y),ans); y+=190
s="Leia. Regresse a si."; f4=serif(46,400,it=True)
d.text(((W-d.textlength(s,font=f4))/2,y),s,font=f4,fill=NV)
s=NAME+" · "+WA; f5=sans(26)
d.text(((W-d.textlength(s,font=f5))/2,H-100),s,font=f5,fill=GR)
img.save('posts/2026-12-12/story_1.jpg',quality=92)
print(y)
