import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw
W,H=1080,1920
NV=(2,36,108); CR=(251,248,240); GOLD=(214,174,78); SOFTC=(200,206,224)
img=Image.new("RGB",(W,H),NV)
d=ImageDraw.Draw(img)
def C(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
def wr(t,f,maxw):
    out=[];cur=""
    for w in t.split():
        s=(cur+" "+w).strip()
        if d.textlength(s,font=f)<=maxw: cur=s
        else: out.append(cur); cur=w
    out.append(cur); return out
# moldura fina dourada
d.rectangle([48,48,W-48,H-48],outline=GOLD,width=3)
y=200
C("24 DE DEZEMBRO",sans(30,True),y,GOLD); y+=52
C("AMANHÃ É NATAL",sans(30,True),y,GOLD); y+=110
ft=serif(88,600)
for ln in ["Se amanhã","encontrasse um só","livro debaixo","da árvore,","qual seria?"]:
    C(ln,ft,y,CR); y+=104
y+=40
d.line([(440,y),(W-440,y)],fill=GOLD,width=5); y+=70
fs=serif(50,450,it=True)
for ln in wr("Um que já leu e quer reler. Ou aquele que ainda não teve coragem de começar.",fs,W-260):
    C(ln,fs,y,SOFTC); y+=64
y+=80
# caixa de resposta
d.rounded_rectangle([140,y,W-140,y+150],radius=30,fill=CR)
C("Responda com o título",sans(52,True),y+46,NV); y+=230
C("Feliz Natal, de casa para casa.",serif(54,500,it=True),y,CR); y+=150
C("Leia. Regresse a si.",serif(60,400,it=True),y,GOLD)
C(NAME+"  ·  #regresseasi",sans(28),H-140,SOFTC)
img.save('posts/2026-12-24/story_1.jpg',quality=92)
print(y)
