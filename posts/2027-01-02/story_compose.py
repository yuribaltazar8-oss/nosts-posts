import sys; sys.path.insert(0,'engine')
from render import *
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920
BG=(246,239,224); NV=(2,36,108); INKC=(34,29,24); GOLD=(201,158,58); GREY=(110,104,96); CR=(251,248,240)
img=Image.new("RGB",(W,H),BG)
d=ImageDraw.Draw(img)
def c(t,f,y,fill):
    d.text(((W-d.textlength(t,font=f))/2,y),t,font=f,fill=fill)
y=125
c("2 DE JANEIRO  ·  DIA 2 DE 365",sans(32,True),y,NV); y+=88
c("Dez metas para 2027.",serif(74,600),y,INKC); y+=92
c("Quantas ainda estão de pé?",serif(66,500,it=True),y,NV); y+=115
# foto real (bastidor), sem texto por cima
ph=Image.open('fotos/a-unica-coisa-cafe-multitarefas.jpg').convert('RGB')
ph=ph.crop((0,360,1512,1500))
pw=900; phh=int(ph.height*pw/ph.width)
ph=ph.resize((pw,phh),Image.LANCZOS)
x0=(W-pw)//2
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle([x0+10,y+22,x0+pw+10,y+phh+22],radius=30,fill=120)
sh=sh.filter(ImageFilter.GaussianBlur(24))
img.paste((60,50,40),(0,0),sh)
mask=Image.new('L',(pw,phh),0); ImageDraw.Draw(mask).rounded_rectangle([0,0,pw-1,phh-1],radius=30,fill=255)
img.paste(ph,(x0,y),mask)
d=ImageDraw.Draw(img)
y+=phh+26
c("A Única Coisa, aberto no capítulo 5.",sans(32),y,GREY); y+=70
c("O livro faz uma pergunta só:",serif(50,500,it=True),y,INKC); y+=85
M=100; h=250
d.rounded_rectangle([M,y,W-M,y+h],radius=36,fill=NV)
c("Qual é a única coisa",serif(64,600),y+42,CR)
c("que torna o resto mais fácil?",serif(58,500,it=True),y+125,GOLD)
y+=h+34
c("Responda aqui: qual é a sua?",sans(42,True),y,NV); y+=75
d.line([300,y,W-300,y],fill=GOLD,width=3); y+=38
c("Leia. Regresse a si.",serif(62,400,it=True),y,NV); y+=80
c(NAME+"  ·  #regresseasi",sans(28),H-100,GREY)
img.save('posts/2027-01-02/story_1.jpg',quality=92)
print(y, phh)
