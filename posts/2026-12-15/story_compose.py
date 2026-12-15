import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw
W,H=1080,1920
NV=(12,28,66); CR=(246,239,224); GOLD=(190,148,62); SOFT=(92,100,124)
img=paper(W,H,1512,base=CR,through=0.0,vignette=0.10).convert("RGB")
d=ImageDraw.Draw(img)
def C(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
y=160
C("SOLIDÃO  ·  UMA IDEIA DE «IKIGAI»",sans(30,True),y,GOLD); y+=110
f=serif(92,600)
for ln in ["Há uma aldeia no Japão","onde a amizade","é um compromisso."]:
    C(ln,f,y,NV); y+=106
y+=30
fs=serif(46,400,it=True)
for ln in ["Em Ogimi, Okinawa, as pessoas juntam-se","em pequenos grupos que se encontram,","partilham e se amparam a vida inteira."]:
    C(ln,fs,y,SOFT); y+=58
y+=24
fm=serif(84,600,it=True)
C("Chamam-lhe moai.",fm,y,NV); tw=d.textlength("Chamam-lhe moai.",font=fm); y+=104
d.line([((W-tw)/2+10,y),((W+tw)/2-10,y)],fill=GOLD,width=6); y+=50
bk=book_mockup(Image.open('fotos/livros/capas/ikigai.png'),400)
img.paste(bk,(int((W-bk.width)/2),int(y)),bk); y+=bk.height+30
fq=serif(66,600)
C("Quem estaria no seu?",fq,y,NV); y+=96
C("Envie isto a uma dessas pessoas ↗",sans(36),y,SOFT); y+=86
C("Leia. Regresse a si.",serif(48,400,it=True),y,GOLD)
s=NAME+" · "+WA; C(s,sans(26),H-130,SOFT)
img.save('posts/2026-12-15/story_1.jpg',quality=92)
print(y)
