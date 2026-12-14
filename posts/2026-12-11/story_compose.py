import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920
CR=(246,239,224); GOLD=(201,162,74)
img=paper(W,H,1211,base=(12,30,72),through=0.0,vignette=0.22).convert("RGB")
d=ImageDraw.Draw(img)
M=90; y=150
d.text((M,y),"HUMOR DE LEITOR",font=sans(30,True),fill=GOLD); y+=76
f=serif(80,600)
for ln in ["Emprestou um livro","a um amigo em 2024."]:
    d.text((M,y),ln,font=f,fill=CR); y+=94
y+=18
f2=serif(60,450,it=True)
for ln in ["O livro nunca voltou.","Ficou a cicatriz."]:
    d.text((M,y),ln,font=f2,fill=CR); y+=74
tw=d.textlength("Ficou a ",font=f2); pw_=d.textlength("cicatriz.",font=f2)
d.line([(M+tw,y-6),(M+tw+pw_,y-6)],fill=GOLD,width=6)
cov=Image.open('fotos/livros/capas/somente-quem-carrega-cicatrizes.png').convert('RGBA')
ph=820; pw=int(cov.width*ph/cov.height)
cov=cov.resize((pw,ph),Image.LANCZOS)
px=(W-pw)//2; py=y+60
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rectangle([px+14,py+22,px+pw+14,py+ph+22],fill=170)
sh=sh.filter(ImageFilter.GaussianBlur(24))
img.paste((0,0,0),(0,0),sh.point(lambda v:int(v*0.65)))
img.paste(cov,(px,py),cov)
y=py+ph+56
f3=serif(56,600)
ln="E você, ainda empresta livros?"
d.text(((W-d.textlength(ln,font=f3))/2,y),ln,font=f3,fill=CR); y+=78
ln="SIM  ou  NUNCA MAIS"; f6=sans(44,True)
d.text(((W-d.textlength(ln,font=f6))/2,y),ln,font=f6,fill=GOLD); y+=70
s="Leia. Regresse a si."; f4=serif(42,400,it=True)
d.text(((W-d.textlength(s,font=f4))/2,y+14),s,font=f4,fill=CR)
s=NAME+" · "+WA; f5=sans(26)
d.text(((W-d.textlength(s,font=f5))/2,H-100),s,font=f5,fill=(190,184,170))
img.save('posts/2026-12-11/story_1.jpg',quality=92)
print(pw,ph,py,y)
