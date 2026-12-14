import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw
W,H=1080,1920
NV=(12,28,66); CR=(246,239,224); GOLD=(214,176,92); SOFT=(186,192,210)
img=paper(W,H,1412,base=NV,through=0.0,vignette=0.22).convert("RGB")
d=ImageDraw.Draw(img)
M=95
def C(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
y=170
C("FALTAM 17 DIAS PARA ACABAR 2026",sans(32,True),y,GOLD); y+=120
f=serif(104,600)
C("Não temos",f,y,CR); y+=118
C("pouco tempo.",f,y,CR); y+=150
fi=serif(116,600,it=True)
C("Perdemos muito.",fi,y,GOLD); y+=140
tw=d.textlength("Perdemos muito.",font=fi)
d.line([((W-tw)/2+20,y),((W+tw)/2-20,y)],fill=GOLD,width=5); y+=50
fs=serif(42,400,it=True)
C("Séneca, há quase 2 000 anos,",fs,y,SOFT); y+=54
C("em «Sobre a Brevidade da Vida»",fs,y,SOFT); y+=80
bk=book_mockup(Image.open('fotos/livros/capas/sobre-a-brevidade-da-vida.png'),440)
img.paste(bk,(int((W-bk.width)/2),int(y)),bk); y+=bk.height+20
fq=serif(64,600)
for ln in ["Para onde foi o seu","tempo este ano?"]:
    C(ln,fq,y,CR); y+=76
y+=20
C("Responda por mensagem ↓",sans(34),y,SOFT); y+=90
C("Leia. Regresse a si.",serif(46,400,it=True),y,GOLD)
s=NAME+" · "+WA; C(s,sans(26),H-150,SOFT)
img.save('posts/2026-12-14/story_1.jpg',quality=92)
print(y)
