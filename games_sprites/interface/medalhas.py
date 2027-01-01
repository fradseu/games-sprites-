"""Medalhões de latão com esmalte, para botões e menus."""
from .latao import *
from .latao import _OCULTOS as _o

globals().update(_o)


def novo():
    """Começa um medalhão vazio: moldura, cordão e cravos."""
    global h, face, I
    h=toro(436,54,52);h=np.maximum(h,toro(488,11,17)*(.72+.28*np.sin(A*60+(R-484)*.22)));h=np.maximum(h,toro(372,8,24))
    for i in range(12):
        a=i*math.pi/6;r=20;d=np.hypot(xx-C-math.cos(a)*436*U,yy-C-math.sin(a)*436*U)/U;h=h+np.where(d<r,np.sqrt(np.clip(1-(d/r)**2,0,1))*20,0)-np.where((d>=r)&(d<r+5),8,0)
    face=R<366;I=np.zeros((S,S),np.float32);h=np.where(face,4,h)


def add(f, w, al):
    """Soma um relevo: f desenha a forma, w é a largura da borda e al a altura."""
    global I
    I = np.maximum(I, relevo(masc(f), w, al))


def fecha(cor, tam):
    """Ilumina o relevo e devolve a imagem."""
    cr = I > .6
    hh = np.where(face, h + I, h)
    m = R < 499
    c = luz(hh, m, OURO, gf(np.where(face & ~cr, -.2, .03).astype(np.float32), 1.5))
    mk = (gf((face & ~cr).astype(np.float32), 2) * .8)[..., None]
    lum = c.mean(2, keepdims=True) / 60
    return salva(c * (1 - mk) + np.array(cor, np.float32) * lum * mk, m, tam)


ret=lambda a,b,c,e,r=0:(lambda d:d.rounded_rectangle([*P(a,b),*P(c,e)],radius=int(r*U),fill=255))
def corta_(fs):
    global I
    f=np.zeros((S,S),bool)
    for q in fs:f|=masc(q)
    I=np.where(gf(f.astype(np.float32),2)>.5,0,I)
V=(20,60,46);VI=(84,26,34)
def casco(x,y,k):
    add(lambda d:pol(d,[(x-200*k,y),(x-170*k,y+20*k),(x+150*k,y+20*k),(x+215*k,y-30*k),(x+160*k,y+95*k),(x-130*k,y+95*k)]),20*k+4,46)
    add(lambda d:lin(d,[(x-10*k,y+20*k),(x-10*k,y-285*k)],14*k),7,42)
    add(lambda d:pol(d,[(x-150*k,y-235*k),(x+120*k,y-235*k),(x+150*k,y-130*k),(x+128*k,y-40*k),(x-142*k,y-40*k),(x-112*k,y-130*k)]),34*k+4,54)
    add(lambda d:pol(d,[(x-6*k,y-330*k),(x+80*k,y-305*k),(x-6*k,y-280*k)]),6,40)
def onda(y,x0=-270,x1=270,g=13):
    n=60;add(lambda d:lin(d,[(x0+(x1-x0)*i/n,y+14*math.sin(i/n*math.pi*6)) for i in range(n+1)],g),7,30)

DESENHOS = {}


def _mercador():
    add(lambda d:pol(d,[(-70,-120),(70,-120),(150,-20),(196,90),(176,190),(100,236),(-100,236),(-176,190),(-196,90),(-150,-20)]),70,64)
    add(lambda d:pol(d,[(-70,-130),(-120,-226),(-60,-196),(-20,-246),(24,-198),(72,-242),(74,-190),(124,-214),(70,-130)]),22,50)
    add(ret(-88,-146,88,-108,18),18,70);add(lambda d:lin(d,[(80,-124),(140,-76),(128,-20)],14),7,56);add(lambda d:circ(d,126,-12,17),16,60)
    corta_([lambda d:(circ(d,0,86,78),circ(d,0,86,62,0) if False else None)]);add(lambda d:circ(d,0,86,66),20,62)
    for x,y in((-214,214),(214,214),(-262,186)):add(ret(x-62,y,x+62,y+30,13),12,44)
    for x,y in((-214,182),(214,182)):add(ret(x-58,y,x+58,y+28,13),12,44)


DESENHOS["mercador"] = (_mercador, V)


def _dinastia():
      # dinastia: brasao com coroa
    add(lambda d:pol(d,[(-160,-110),(160,-110),(160,60),(120,160),(0,252),(-120,160),(-160,60)]),26,50)
    corta_([lambda d:pol(d,[(-126,-78),(126,-78),(126,54),(92,138),(0,210),(-92,138),(-126,54)])]);add(lambda d:pol(d,[(-118,-70),(-4,-70),(-4,50),(-118,50)]),12,44);add(lambda d:pol(d,[(4,58),(118,58),(86,132),(4,198)]),12,44)
    add(lambda d:pol(d,[(-130,-140),(-156,-256),(-74,-196),(0,-290),(74,-196),(156,-256),(130,-140)]),20,56)
    for x,y in((-156,-264),(0,-298),(156,-264)):add(lambda d:circ(d,x,y,19),18,56)


DESENHOS["dinastia"] = (_dinastia, V)


def _economia():
      # economia: pilhas de moedas
    for x,n in((-150,4),(0,8),(150,6)):
        for k in range(n):add(ret(x-68,180-k*50,x+68,222-k*50,18),17,48)


DESENHOS["economia"] = (_economia, V)


def _barcos():
    casco(0,90,1.05);onda(226)


DESENHOS["barcos"] = (_barcos, V)


def _rotas():
      # rotas: dois portos ligados por caminho pontilhado
    for x,y in((-168,40),(172,-70)):
        add(lambda d:pol(d,[(x-52,y+60),(x-46,y-70),(x-66,y-70),(x-66,y-128),(x-34,y-128),(x-34,y-104),(x-16,y-104),(x-16,y-128),(x+16,y-128),(x+16,y-104),(x+34,y-104),(x+34,y-128),(x+66,y-128),(x+66,y-70),(x+46,y-70),(x+52,y+60)]),18,54);corta_([lambda d:(d.rectangle([*P(x-15,y+10),*P(x+15,y+60)],fill=255),circ(d,x,y+10,15))])
        add(lambda d:lin(d,[(x,y-128),(x,y-206)],9),6,44);add(lambda d:pol(d,[(x+4,y-208),(x+66,y-186),(x+4,y-164)]),6,46)
    for i in range(11):
        t=i/10;x=-170+346*t;y=(1-t)**2*136+2*t*(1-t)*350+t*t*26
        add(lambda d:circ(d,x,y,17),16,46)


DESENHOS["rotas"] = (_rotas, V)


def _comboios():
    casco(0,-60,.62);casco(-150,120,.6);casco(160,120,.6);onda(214)


DESENHOS["comboios"] = (_comboios, V)


def _expedicao():
      # expedicao: bussola
    add(lambda d:circ(d,0,0,262),16,40);corta_([lambda d:circ(d,0,0,226)])
    for a in range(8):
        L_=(214,120)[a%2];t=a*math.pi/4;s_,c_=math.sin(t),math.cos(t);w=40 if a%2==0 else 26
        add(lambda d:pol(d,[(s_*L_,-c_*L_),(c_*w,s_*w),(-c_*w,-s_*w)]),24,54)
    corta_([lambda d:circ(d,0,0,26)]);add(lambda d:circ(d,0,0,20),16,56)


DESENHOS["expedicao"] = (_expedicao, V)


def _guilda():
    # coluna, base e travessao
    add(lambda d:(pol(d,[(-20,-200),(20,-200),(26,190),(-26,190)])),20,40);add(lambda d:d.rounded_rectangle([*P(-120,186),*P(120,232)],radius=int(18*U),fill=255),20,44);add(lambda d:d.rounded_rectangle([*P(-74,150),*P(74,192)],radius=int(16*U),fill=255),18,40)
    add(lambda d:pol(d,[(-262,-176),(-250,-206),(-90,-226),(0,-250),(90,-226),(250,-206),(262,-176),(90,-184),(0,-196),(-90,-184)]),18,44);add(lambda d:circ(d,0,-258,38),38,50);add(lambda d:circ(d,0,-216,30),30,56)
    for q in(-1,1):
        X=q*238
        for e in(-1,1):add(lambda d:lin(d,[(X,-184),(X+e*92,40)],10),5,18)
        add(lambda d:circ(d,X,-190,20),20,46)
        add(lambda d:d.pieslice([*P(X-112,-60),*P(X+112,136)],0,180,fill=255),44,42);add(lambda d:d.rounded_rectangle([*P(X-120,28),*P(X+120,52)],radius=int(11*U),fill=255),11,40)
        # pilhas de moedas
        for k in range(4 if q<0 else 2):add(lambda d:d.rounded_rectangle([*P(X-52,2-k*30),*P(X+52,30-k*30)],radius=int(12*U),fill=255),11,36)


DESENHOS["guilda"] = (_guilda, V)
