import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw
W,H=1080,1920
img=paper(W,H,53,base=BEIGE,through=0.0,vignette=0.10).convert("RGB")
d=ImageDraw.Draw(img)
GOLD=(196,154,58)
def c(s,f,y,fill):
    d.text(((W-d.textlength(s,font=f))/2,y),s,font=f,fill=fill)
c("CONTAGEM PARA O NATAL",sans(30,True),120,NAVY)
d.rectangle([W/2-60,170,W/2+60,176],fill=GOLD)
c("15",serif(330,600),180,NAVY)
c("dias",serif(70,500,it=True),550,INK)
f=serif(74,600); y=680
for ln in ["Um presente que não","acaba no dia 25."]:
    c(ln,f,y,INK); y+=90
f2=serif(54,400,it=True); y+=20
for ln in ["Acompanha quem o recebe","todas as manhãs do ano."]:
    c(ln,f2,y,GREY); y+=66
# cartão tipográfico (sem capa – livro sem foto no repo)
cx0,cy0,cx1,cy1=150,y+50,W-150,y+50+450
d.rounded_rectangle([cx0,cy0,cx1,cy1],radius=26,fill=NAVY)
d.rounded_rectangle([cx0+22,cy0+22,cx1-22,cy1-22],radius=16,outline=GOLD,width=3)
yy=cy0+64
c("O LIVRO PARA DAR",sans(26,True),yy,GOLD); yy+=70
c("Café com",serif(84,600),yy,LOGO_CREME); yy+=92
c("Deus Pai",serif(84,600),yy,LOGO_CREME); yy+=120
c("uma leitura para cada dia",serif(42,400,it=True),yy,LOGO_CREME)
y=cy1+60
f3=serif(60,600)
for ln in ["A quem daria este livro?"]:
    c(ln,f3,y,NAVY); y+=76
s="Responda com o nome"; f6=sans(40,True)
tw=d.textlength(s,font=f6); d.text(((W-tw)/2,y+10),s,font=f6,fill=INK)
d.rectangle([(W-tw)/2,y+62,(W+tw)/2,y+70],fill=GOLD); y+=110
c("Leia. Regresse a si.",serif(40,400,it=True),y,INK)
c(NAME+" · "+WA,sans(26),H-70,GREY)
img.save('posts/2026-12-10/story_1.jpg',quality=92)
print(cy1,y)
