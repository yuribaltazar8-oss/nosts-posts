import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920
NV=(2,36,108); CR=(251,248,240); GOLD=(214,174,78); SOFTC=(200,206,224); INKB=(22,28,44); SOFT=(96,100,112)
img=Image.new("RGB",(W,H),NV)
d=ImageDraw.Draw(img)
def C(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
y=120
C("FALTAM 3 DIAS  ·  UMA CARTA AO ANO NOVO",sans(30,True),y,GOLD); y+=80
# cartão de papel (a carta)
cx0,cx1=80,W-80; cy0=y; cy1=y+935
sh=Image.new("L",(W,H),0); ImageDraw.Draw(sh).rounded_rectangle([cx0+12,cy0+20,cx1+12,cy1+20],radius=18,fill=120)
sh=sh.filter(ImageFilter.GaussianBlur(20))
img.paste(Image.new("RGB",(W,H),(0,10,40)),(0,0),sh)
pp=paper(cx1-cx0,cy1-cy0,2812,base=(246,239,224),through=0.018).convert("RGB").resize((cx1-cx0,cy1-cy0))
m=Image.new("L",pp.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,pp.size[0]-1,pp.size[1]-1],radius=18,fill=255)
img.paste(pp,(cx0,cy0),m); d=ImageDraw.Draw(img)
L=cx0+70; ty=cy0+70
d.text((L,ty),"Querido 2027,",font=serif(84,600,it=True),fill=NV); ty+=135
fb=serif(54,450)
for ln in ["Este ano não lhe peço muito.","",
           "Peço coragem para dizer «não»","sem pedir desculpa.","",
           "Peço força para sair de onde","já não cabe.","",
           "E peço o mais difícil.","Deixar de viver pela metade."]:
    if ln: d.text((L,ty),ln,font=fb,fill=INKB)
    ty+=66 if ln else 30
ty+=30
d.text((L,ty),"Assinado: alguém que esperou",font=serif(46,450,it=True),fill=SOFT); ty+=58
d.text((L,ty),"o ano inteiro.",font=serif(46,450,it=True),fill=SOFT)
y=cy1+60
C("E a sua carta, o que pede?",sans(52,True),y,CR); y+=80
C("Responda com uma palavra.",sans(42),y,SOFTC); y+=85
# livro
cv=Image.open('fotos/livros/capas/a-vida-e-curta-demais.png').convert("RGB")
ch=300; cw=int(cv.width*ch/cv.height); cv=cv.resize((cw,ch),Image.LANCZOS)
bx=150
sh=Image.new("L",(W,H),0); ImageDraw.Draw(sh).rectangle([bx+10,y+16,bx+cw+10,y+ch+16],fill=140)
sh=sh.filter(ImageFilter.GaussianBlur(16))
img.paste(Image.new("RGB",(W,H),(0,10,40)),(0,0),sh)
img.paste(cv,(bx,y)); d=ImageDraw.Draw(img)
tx=bx+cw+50; tyy=y+25
for ln in ["Para quem não quer","entrar em 2027","a viver o mínimo."]:
    d.text((tx,tyy),ln,font=serif(46,500,it=True),fill=CR); tyy+=58
tyy+=20
for ln in ["A Vida É Curta Demais pra","Viver o Mínimo das Coisas","Iandê Albuquerque"]:
    d.text((tx,tyy),ln,font=sans(28,ln!="Iandê Albuquerque"),fill=SOFTC); tyy+=38
y+=ch+50
C("Leia. Regresse a si.",serif(60,400,it=True),y,GOLD)
C(NAME+"  ·  #regresseasi",sans(28),H-95,SOFTC)
img.save('posts/2026-12-28/story_1.jpg',quality=92)
print(y, tx+d.textlength("A Vida É Curta Demais pra",font=sans(28,True)))
