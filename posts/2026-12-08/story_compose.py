import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920
img=paper(W,H,47,base=BEIGE,through=0.0,vignette=0.10).convert("RGB")
d=ImageDraw.Draw(img)
GOLD=(196,154,58)
M=90
y=140
d.text((M,y),"ANTES DE FECHAR O ANO",font=sans(30,True),fill=NAVY); y+=72
f=serif(80,600)
for ln in ["Correu o ano inteiro","atrás de tudo."]:
    d.text((M,y),ln,font=f,fill=INK); y+=94
f2=serif(56,400,it=True)
d.text((M,y+8),"E a sua alma? Alguém",font=f2,fill=GREY); y+=70
d.text((M,y+8),"perguntou por ela?",font=f2,fill=GREY); y+=70
# foto real (sem preço nem WhatsApp do anúncio)
src=Image.open('fotos/livros/ganhe-o-mundo-sem-perder-a-alma_anuncio.jpg').convert('RGB')
crop=src.crop((290,215,972,1215))
ph=820; pw=int(crop.width*ph/crop.height)
crop=crop.resize((pw,ph),Image.LANCZOS)
px=(W-pw)//2; py=y+60
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rectangle([px+8,py+14,px+pw+8,py+ph+14],fill=110)
sh=sh.filter(ImageFilter.GaussianBlur(18))
img.paste((60,50,40),(0,0),sh.point(lambda v:int(v*0.5)))
img.paste(crop,(px,py))
y=py+ph+60
f3=serif(62,600)
ln="Este ano, ganhou mais do que perdeu?"
for ln in ["Este ano, ganhou mais","do que perdeu?"]:
    tw=d.textlength(ln,font=f3); d.text(((W-tw)/2,y),ln,font=f3,fill=NAVY); y+=76
f6=sans(40,True); s="SIM   ou   NÃO"
tw=d.textlength(s,font=f6); d.text(((W-tw)/2,y+14),s,font=f6,fill=INK)
d.rectangle([(W-tw)/2,y+66,(W+tw)/2,y+74],fill=GOLD); y+=100
s="Leia. Regresse a si."; f4=serif(40,400,it=True)
d.text(((W-d.textlength(s,font=f4))/2,y+10),s,font=f4,fill=INK)
s=NAME+" · "+WA; f5=sans(26)
d.text(((W-d.textlength(s,font=f5))/2,H-90),s,font=f5,fill=GREY)
img.save('posts/2026-12-08/story_1.jpg',quality=92)
print(py+ph, y)
