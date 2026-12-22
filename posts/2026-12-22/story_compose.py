import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw
W,H=1080,1920
NV=(14,30,72); CR=(246,239,224); GOLD=(206,166,74); SOFTC=(196,200,214)
img=Image.new("RGB",(W,H),NV)
d=ImageDraw.Draw(img)
M=95; y=190
d.text((M,y),"QUIZ · ANTES DAS FESTAS",font=sans(32,True),fill=GOLD); y+=90
f=serif(84,600)
for ln in wrap(d,"Qual é o som mais doce para qualquer pessoa?",f,W-2*M):
    d.text((M,y),ln,font=f,fill=CR); y+=98
y+=25
f2=serif(50,450,it=True)
for ln in wrap(d,"Dale Carnegie respondeu em 1936. Esta semana vai cumprimentar muita gente.",f2,W-2*M):
    d.text((M,y),ln,font=f2,fill=SOFTC); y+=62
y+=70
fo=sans(54,True); fl=sans(54)
for k,t in [("A","Um elogio"),("B","O próprio nome"),("C","Um «obrigado»")]:
    d.rounded_rectangle([M,y,W-M,y+120],radius=22,outline=CR,width=4)
    d.text((M+40,y+28),k,font=fo,fill=GOLD)
    d.text((M+120,y+28),t,font=fl,fill=CR); y+=150
y+=50
f3=serif(60,600); s="Responda com a letra."
tw=d.textlength(s,font=f3); x=(W-tw)/2
d.text((x,y),s,font=f3,fill=CR); y+=80
x0=x+d.textlength("Responda com a ",font=f3)
d.line([(x0,y-8),(x+tw-10,y-8)],fill=GOLD,width=6)
y+=50
ans=Image.new("RGBA",(W-2*M,150),(0,0,0,0)); da=ImageDraw.Draw(ans); fa=sans(30)
for i,ln in enumerate(["Resposta: B. Dale Carnegie, Como Fazer Amigos","e Influenciar Pessoas (1936)."]):
    da.text(((ans.width-da.textlength(ln,font=fa))/2,20+i*44),ln,font=fa,fill=SOFTC)
ans=ans.rotate(180)
img.paste(ans,(M,y),ans); y+=190
s="Leia. Regresse a si."; f4=serif(46,400,it=True)
d.text(((W-d.textlength(s,font=f4))/2,y),s,font=f4,fill=CR)
s=NAME+" · "+WA; f5=sans(26)
d.text(((W-d.textlength(s,font=f5))/2,H-100),s,font=f5,fill=SOFTC)
img.save('posts/2026-12-22/story_1.jpg',quality=92)
print(y)
