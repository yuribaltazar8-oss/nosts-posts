import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920
img=paper(W,H,41,base=BEIGE,through=0.0,vignette=0.10).convert("RGB")
d=ImageDraw.Draw(img)
M=90
# hook
y=150
d.text((M,y),"BASTIDOR · A ÚNICA COISA",font=sans(30,True),fill=NAVY); y+=70
f=serif(78,600)
for ln in ["Mensagens, áudios,","e-mails. Tudo ao","mesmo tempo."]:
    d.text((M,y),ln,font=f,fill=INK); y+=92
f2=serif(54,400,it=True)
d.text((M,y+10),"E no fim do dia, nada avançou.",font=f2,fill=GREY)
# photo
src=Image.open('fotos/a-unica-coisa-cafe-multitarefas.jpg').convert('RGB')
crop=src.crop((0,470,1512,1700))
pw=W-2*60; ph=int(crop.height*pw/crop.width)
crop=crop.resize((pw,ph),Image.LANCZOS)
py=640
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rectangle([60+8,py+14,60+pw+8,py+ph+14],fill=110)
sh=sh.filter(ImageFilter.GaussianBlur(18))
img.paste((60,50,40),(0,0),sh.point(lambda v:int(v*0.5)))
img.paste(crop,(60,py))
y=py+ph+60
f3=serif(60,600)
for ln in ["Uma coisa de cada vez","ou tudo ao mesmo tempo?"]:
    tw=d.textlength(ln,font=f3); d.text(((W-tw)/2,y),ln,font=f3,fill=NAVY); y+=74
s="Leia. Regresse a si."; f4=serif(40,400,it=True)
d.text(((W-d.textlength(s,font=f4))/2,y+18),s,font=f4,fill=INK)
s=NAME+" · "+WA; f5=sans(26)
d.text(((W-d.textlength(s,font=f5))/2,H-90),s,font=f5,fill=GREY)
img.save('posts/2026-12-04/story_1.jpg',quality=92)
print(py+ph, y)
