import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw
W,H=1080,1920
NV=(14,30,72); INKB=(22,28,44); GOLD=(196,156,64); SOFT=(96,100,112)
img=paper(W,H,1712,base=(246,239,224),through=0.018) if 'base' in paper.__code__.co_varnames else Image.new("RGB",(W,H),(246,239,224))
img=img.convert("RGB").resize((W,H))
d=ImageDraw.Draw(img)
def C(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
y=170
C("PERGUNTA DO DIA  ·  DE 0 A 10",sans(30,True),y,GOLD); y+=110
f=serif(92,600)
for ln in ["Há frases que ouviu","em criança e ainda","decidem por si."]:
    C(ln,f,y,INKB); y+=106
y+=50
fi=serif(58,500,it=True)
for ln in ["«Não chores.»","«Não incomodes.»","«Tens de ser o melhor.»"]:
    C(ln,fi,y,NV); y+=78
y+=60
fq=serif(70,600)
C("Quanto ainda lhe pesam?",fq,y,INKB); tw=d.textlength("Quanto ainda lhe pesam?",font=fq); y+=96
d.line([((W-tw)/2,y),((W+tw)/2,y)],fill=GOLD,width=7); y+=70
# escala 0-10
n=11; bw=78; gap=10; x0=(W-(n*bw+(n-1)*gap))/2; fn=sans(38,True)
for i in range(n):
    x=x0+i*(bw+gap)
    d.rounded_rectangle([x,y,x+bw,y+96],radius=18,outline=NV,width=4,fill=(250,245,234))
    t=str(i); d.text((x+(bw-d.textlength(t,font=fn))/2,y+24),t,font=fn,fill=NV)
y+=150
C("Responda a este story com um número.",sans(36),y,SOFT); y+=110
fb=sans(38)
for ln in ["Stefanie Stahl chama-lhe a «criança-sombra».","Em «Acolhendo Sua Criança Interior»,","mostra como deixar de lhe obedecer."]:
    C(ln,fb,y,INKB); y+=56
y+=60
C("Leia. Regresse a si.",serif(54,400,it=True),y,NV)
C(NAME+"  ·  #regresseasi",sans(28),H-120,SOFT)
img.save('posts/2026-12-17/story_1.jpg',quality=92)
print(y)
