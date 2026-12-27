import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920
NV=(14,30,72); INKB=(22,28,44); GOLD=(196,156,64); SOFT=(96,100,112)
img=paper(W,H,2712,base=(246,239,224),through=0.018).convert("RGB").resize((W,H))
d=ImageDraw.Draw(img)
def C(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
y=120
C("UM CLÁSSICO PARA FECHAR O ANO",sans(30,True),y,GOLD); y+=90
ft=serif(88,600)
for ln in ["Leu-o em criança.","Em adulto, é outro livro."]:
    C(ln,ft,y,NV); y+=100
y+=40
cv=Image.open('fotos/livros/capas/o-pequeno-principe.png').convert("RGB")
ch=640; cw=int(cv.width*ch/cv.height); cv=cv.resize((cw,ch),Image.LANCZOS)
x=(W-cw)//2
sh=Image.new("L",(W,H),0); ImageDraw.Draw(sh).rectangle([x+14,y+22,x+cw+14,y+ch+22],fill=110)
sh=sh.filter(ImageFilter.GaussianBlur(22))
img.paste(Image.new("RGB",(W,H),(60,50,40)),(0,0),sh)
img.paste(cv,(x,y)); d=ImageDraw.Draw(img)
y+=ch+60
fq=serif(50,500,it=True)
for ln in ["«Todas as pessoas grandes foram","um dia crianças. Mas poucas","se lembram disso.»"]:
    C(ln,fq,y,INKB); y+=64
y+=8
C("Antoine de Saint-Exupéry, dedicatória de O Pequeno Príncipe (1943)",sans(26),y,SOFT); y+=80
C("Já o leu depois de adulto?",sans(50,True),y,NV); y+=90
bw=380; gap=40; bx=(W-2*bw-gap)//2
for i,t in enumerate(["SIM","AINDA NÃO"]):
    X=bx+i*(bw+gap)
    d.rounded_rectangle([X,y,X+bw,y+120],radius=30,outline=NV,width=4,fill=(250,245,234) if i else NV)
    f=sans(50,True); d.text((X+(bw-d.textlength(t,font=f))/2,y+32),t,font=f,fill=(250,245,234) if i==0 else NV)
y+=175
C("Leia. Regresse a si.",serif(58,400,it=True),y,GOLD)
C(NAME+"  ·  #regresseasi",sans(28),H-95,SOFT)
img.save('posts/2026-12-27/story_1.jpg',quality=92)
print(y)
