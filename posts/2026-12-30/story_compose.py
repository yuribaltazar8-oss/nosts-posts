import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920
NV=(14,30,72); INKB=(22,28,44); GOLD=(196,156,64); SOFT=(96,100,112); MARK=(240,206,110)
img=paper(W,H,3012,base=(246,239,224),through=0.018).convert("RGB").resize((W,H))
d=ImageDraw.Draw(img)
L=96
y=120
d.text((L,y),"AMANHÃ, 31 DE DEZEMBRO",font=sans(32,True),fill=GOLD); y+=46
d.text((L,y),"O ÚLTIMO DIA DE 2026",font=sans(32,True),fill=SOFT); y+=110
ft=serif(84,600)
for ln in ["Este ano houve dias","que deixaram marca."]:
    d.text((L,y),ln,font=ft,fill=NV); y+=98
y+=34
# frase com marcador dourado em "ficou"
fs=serif(84,600,it=True)
t1="E houve alguém que "; t2="ficou."
x=L; w1=d.textlength(t1,font=fs); w2=d.textlength(t2,font=fs)
d.rectangle([x+w1-6,y+58,x+w1+w2+8,y+92],fill=MARK)
d.text((x,y),t1,font=fs,fill=NV); d.text((x+w1,y),t2,font=fs,fill=NV); y+=140
fb=sans(46)
for ln in ["Antes da meia-noite de amanhã,","diga-lhe obrigado."]:
    d.text((L,y),ln,font=fb,fill=INKB); y+=62
y+=60
# capa à direita, texto à esquerda
cv=Image.open('fotos/livros/capas/somente-quem-carrega-cicatrizes.png').convert("RGB")
ch=500; cw=int(cv.width*ch/cv.height); cv=cv.resize((cw,ch),Image.LANCZOS)
cx=W-L-cw
sh=Image.new("L",(W,H),0); ImageDraw.Draw(sh).rectangle([cx+14,y+22,cx+cw+14,y+ch+22],fill=110)
sh=sh.filter(ImageFilter.GaussianBlur(22))
img.paste(Image.new("RGB",(W,H),(60,50,40)),(0,0),sh)
img.paste(cv,(cx,y)); d=ImageDraw.Draw(img)
ty=y+60; fl=serif(44,500,it=True)
for ln in ["Para quem chega","ao fim do ano","com marcas","e continua de pé."]:
    d.text((L,ty),ln,font=fl,fill=INKB); ty+=58
ty+=20
for ln in ["Somente Quem","Carrega Cicatrizes"]:
    d.text((L,ty),ln,font=sans(30,True),fill=SOFT); ty+=40
y+=ch+80
# CTA
bw=W-2*L
d.rounded_rectangle([L,y,L+bw,y+110],radius=55,fill=NV)
t="Envie este story a essa pessoa."; f=sans(44,True)
d.text(((W-d.textlength(t,font=f))/2,y+28),t,font=f,fill=(251,248,240)); y+=140
t="Ou responda aqui: quem foi? Só a inicial."; f=sans(38)
d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=INKB); y+=90
t="Leia. Regresse a si."; f=serif(60,400,it=True)
d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=GOLD); y+=70
t=NAME+"  ·  #regresseasi"; f=sans(28)
d.text(((W-d.textlength(t,font=f))/2,H-95),t,font=f,fill=SOFT)
img.save('posts/2026-12-30/story_1.jpg',quality=92)
print("y final",y)
