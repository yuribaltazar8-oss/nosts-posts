import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920
CR=(246,239,224); GOLD=(201,162,74)
img=paper(W,H,91,base=(12,30,72),through=0.0,vignette=0.22).convert("RGB")
d=ImageDraw.Draw(img)
M=90; y=150
d.text((M,y),"HISTÓRIAS QUE PRENDEM",font=sans(30,True),fill=GOLD); y+=76
f=serif(78,600)
for ln in ["Abriu o livro para","ler só um capítulo."]:
    d.text((M,y),ln,font=f,fill=CR); y+=92
y+=18
f2=serif(58,450,it=True)
for ln in ["Quando deu por si,","o galo já estava a cantar."]:
    d.text((M,y),ln,font=f2,fill=CR); y+=72
tw=d.textlength("o galo já estava a ",font=f2); pw_=d.textlength("cantar.",font=f2)
d.line([(M+tw,y-4),(M+tw+pw_,y-4)],fill=GOLD,width=6)
# frame real do vídeo do Yuri (lombadas Colleen Hoover, sem o livro esgotado)
src=Image.open(sys.argv[1]).convert('RGB')
crop=src.crop((CX0,CY0,CX1,CY1)) if False else src.crop(tuple(int(v) for v in sys.argv[2].split(',')))
ph=860; pw=int(crop.width*ph/crop.height)
crop=crop.resize((pw,ph),Image.LANCZOS)
px=(W-pw)//2; py=y+50
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle([px+10,py+16,px+pw+10,py+ph+16],18,fill=150)
sh=sh.filter(ImageFilter.GaussianBlur(20))
img.paste((0,0,0),(0,0),sh.point(lambda v:int(v*0.6)))
m=Image.new('L',(pw,ph),0); ImageDraw.Draw(m).rounded_rectangle([0,0,pw-1,ph-1],18,fill=255)
img.paste(crop,(px,py),m)
y=py+ph+50
f3=serif(56,600)
for ln in ["Complete a frase:","«O livro que me tirou o sono foi…»"]:
    ff=f3 if ln.startswith("Complete") else serif(50,450,it=True)
    tw=d.textlength(ln,font=ff); d.text(((W-tw)/2,y),ln,font=ff,fill=CR); y+=70
s="Leia. Regresse a si."; f4=serif(42,400,it=True)
d.text(((W-d.textlength(s,font=f4))/2,y+26),s,font=f4,fill=GOLD)
s=NAME+" · "+WA; f5=sans(26)
d.text(((W-d.textlength(s,font=f5))/2,H-100),s,font=f5,fill=(190,184,170))
img.save('posts/2026-12-09/story_1.jpg',quality=92)
print(pw,ph,py,y)
