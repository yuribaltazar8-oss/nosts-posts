import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920
NV=(2,36,108); NV2=(10,50,132); CR=(251,248,240); GOLD=(214,174,78); SOFTC=(200,206,224)
img=Image.new("RGB",(W,H),NV)
d=ImageDraw.Draw(img)
def c(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
y=120
c("31 DE DEZEMBRO  ·  A ÚLTIMA PÁGINA DE 2026",sans(30,True),y,GOLD); y+=110
ft=serif(86,600)
for ln in ["Amanhã começa","um caderno novo.","365 páginas por escrever."]:
    if ln.startswith("365"): ft=serif(66,500,it=True)
    c(ln,ft,y,CR); y+=104
y+=40
# cartão "complete a frase"
M=110; h=380
d.rounded_rectangle([M,y,W-M,y+h],radius=36,fill=CR)
c("COMPLETE A FRASE",sans(30,True),y+45,NV)
c("Em 2027,",serif(78,600),y+105,NV)
c("quero ler",serif(78,600),y+190,NV)
# linha em branco dourada
d.line([M+150,y+h-45,W-M-150,y+h-45],fill=GOLD,width=6)
y+=h+40
fq=sans(42)
for ln in ["Um título, um autor ou um tema.","Responda aqui, numa linha."]:
    c(ln,fq,y,SOFTC); y+=58
y+=50
# capa + frase
cv=Image.open('fotos/livros/capas/o-lado-calmo-da-vida.png').convert("RGB")
ch=400; cw=int(cv.width*ch/cv.height); cv=cv.resize((cw,ch),Image.LANCZOS)
L=150; cx=L
sh=Image.new("L",(W,H),0); ImageDraw.Draw(sh).rectangle([cx+14,y+22,cx+cw+14,y+ch+22],fill=150)
sh=sh.filter(ImageFilter.GaussianBlur(22))
img.paste(Image.new("RGB",(W,H),(0,10,40)),(0,0),sh)
img.paste(cv,(cx,y)); d=ImageDraw.Draw(img)
tx=cx+cw+60; ty=y+70; fl=serif(46,500,it=True)
for ln in ["Para quem quer","entrar no ano novo","sem pressa."]:
    d.text((tx,ty),ln,font=fl,fill=CR); ty+=60
ty+=24
for ln in ["O Lado Calmo da Vida","Lucas Wilde"]:
    d.text((tx,ty),ln,font=sans(30,True),fill=SOFTC); ty+=42
y+=ch+70
c("Feliz Ano Novo, de casa para casa.",serif(46,450,it=True),y,SOFTC); y+=75
c("Leia. Regresse a si.",serif(62,400,it=True),y,GOLD)
c(NAME+"  ·  #regresseasi",sans(28),H-90,SOFTC)
img.save('posts/2026-12-31/story_1.jpg',quality=92)
print(y)
