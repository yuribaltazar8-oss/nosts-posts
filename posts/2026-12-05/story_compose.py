import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920
CR=(246,239,224); GOLD=(201,162,74)
base=paper(W,H,55,base=(12,30,72),through=0.0,vignette=0.22).convert("RGB")
img=base; d=ImageDraw.Draw(img)
M=90; y=170
d.text((M,y),"HUMOR DE LEITOR",font=sans(30,True),fill=GOLD); y+=80
f=serif(86,600)
for ln in ["Hoje é sábado.","Toda a gente","vai sair."]:
    d.text((M,y),ln,font=f,fill=CR); y+=100
y+=30
f2=serif(64,450,it=True)
for ln in ["Eu vou ficar em casa","a discutir com Platão."]:
    d.text((M,y),ln,font=f2,fill=CR); y+=80
# sublinhado dourado em "Platão."
tw=d.textlength("a discutir com ",font=f2); pw_=d.textlength("Platão.",font=f2)
d.line([(M+tw,y-6),(M+tw+pw_,y-6)],fill=GOLD,width=6)
# livro 3D
pic=book_mockup(Image.open('fotos/livros/capas/a-republica.png'),600)
bx=(W-pic.width)//2; by=y+45
img.paste(pic,(bx,by),pic)
y=by+pic.height+40
f3=serif(62,600)
for ln in ["E você, hoje:","sair ou ficar a ler?"]:
    tw=d.textlength(ln,font=f3); d.text(((W-tw)/2,y),ln,font=f3,fill=CR); y+=76
s="Leia. Regresse a si."; f4=serif(42,400,it=True)
d.text(((W-d.textlength(s,font=f4))/2,y+24),s,font=f4,fill=GOLD)
s=NAME+" · "+WA; f5=sans(26)
d.text(((W-d.textlength(s,font=f5))/2,H-110),s,font=f5,fill=(190,184,170))
img.save('posts/2026-12-05/story_1.jpg',quality=92)
print(pic.size, by, y)
