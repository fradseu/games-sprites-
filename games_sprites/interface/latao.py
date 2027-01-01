"""Relevo de latão calculado de um mapa de altura: moldura, esmalte, relógio das estações."""
import numpy as np, math
from PIL import Image, ImageDraw
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf
S=1200;C=S/2;U=S/1000
yy,xx=np.mgrid[0:S,0:S].astype(np.float32);R=np.hypot(xx-C,yy-C)/U;A=np.arctan2(yy-C,xx-C)
rng=np.random.default_rng(4)
def masc(f):
    im=Image.new('L',(S,S),0);f(ImageDraw.Draw(im));return np.asarray(im)>127
G=[0,0,1]
P=lambda x,y:(C+(G[0]+(x-G[0])*G[2])*U,C+(G[1]+(y-G[1])*G[2])*U)
def relevo(m,w,h):  # almofadado: sobe da borda para dentro
    d=np.clip(edt(m)/(w*U),0,1);return h*np.sqrt(1-(1-d)**2)
def pol(d,pts,v=255):d.polygon([P(*p) for p in pts],fill=v)
def circ(d,x,y,r,v=255):d.ellipse([*P(x-r,y-r),*P(x+r,y+r)],fill=v)
def lin(d,pts,w,v=255):
    d.line([P(*p) for p in pts],fill=v,width=int(w*U),joint='curve')
    for p in(pts[0],pts[-1]):circ(d,p[0],p[1],w/2,v)
def toro(r,w,h):return h*np.sqrt(np.clip(1-((R-r)/w)**2,0,1))
def flor(d,x,y,s):
    for i in range(5):
        a=-math.pi/2+i*2*math.pi/5;pts=[]
        for k in range(41):
            t=k/40;l=s*(.2+.85*t);w=s*.44*math.sin(math.pi*min(1,t*1.0))**.7*(1 if t<.86 else 1-.35*(t-.86)/.14);pts.append((l,w))
        po=[(x+math.cos(a)*l-math.sin(a)*w,y+math.sin(a)*l+math.cos(a)*w)for l,w in pts]+[(x+math.cos(a)*l+math.sin(a)*w,y+math.sin(a)*l-math.cos(a)*w)for l,w in pts[::-1]];pol(d,po)
def folha(x,y,s,a):
    pts=[(-1.05,0),(-.75,.1),(-.62,.42),(-.4,.3),(-.22,.66),(.02,.42),(.2,.7),(.4,.38),(.6,.46),(.72,.2),(1.05,0)]
    q=[]
    for (a0,b0),(a1,b1) in zip(pts,pts[1:]):
        for k in range(10):t=k/10;t=t*t*(3-2*t);q.append((a0+(a1-a0)*k/10,b0+(b1-b0)*t))
    q=q+[(1.05,0)]+[(u,-v)for u,v in q[::-1]];c,n=math.cos(a),math.sin(a);T=lambda u,v:(x+(u*c-v*n)*s,y+(u*n+v*c)*s)
    return [T(*p)for p in q],T
def mostrador(frio):
    h=np.zeros((S,S),np.float32);bril=np.zeros((S,S),np.float32)
    # moldura: toro largo, cordao torcido e filete
    h=np.maximum(h,toro(436,48,46));cord=toro(484,13,17)*(.72+.28*np.sin(A*60+(R-484)*.22));h=np.maximum(h,cord)
    h=np.maximum(h,toro(384,8,24))
    # cravos na moldura
    for i in range(12):
        a=i*math.pi/6;r=19 if i%3==0 else 9;d=np.hypot(xx-C-math.cos(a)*436*U,yy-C-math.sin(a)*436*U)/U;h=h+np.where(d<r,np.sqrt(np.clip(1-(d/r)**2,0,1))*(20 if i%3==0 else 11),0)-np.where((d>=r)&(d<r+4),7,0)
    face=R<376
    # raiado gravado (guilloche) no fundo
    g=.42*np.sin(R*.30+1.6*np.sin(A*24))*np.clip((R-90)/60,0,1);h=np.where(face,6+g,h)
    # divisas em cruz e cubo
    cz=(np.minimum(abs(xx-C),abs(yy-C))/U<7)&(R<378);h=np.maximum(h,relevo(cz,7,15)*(R<378))
    I=np.zeros((S,S),np.float32);k=196
    # primavera
    G[:]=[k*.86,-k*.9,1.2]
    m=masc(lambda d:flor(d,k*.86,-k*.9,96));I=np.maximum(I,relevo(m,30,34));I-=np.where(np.hypot(xx-C-k*.86*U,yy-C+k*.9*U)/U<41,16,0);m=masc(lambda d:circ(d,k*.86,-k*.9,25));I=np.maximum(I,relevo(m,25,40))
    for i in range(5):
        a=-math.pi/2+i*2*math.pi/5;m=masc(lambda d:lin(d,[(k*.86+math.cos(a)*38,-k*.9+math.sin(a)*38),(k*.86+math.cos(a)*78,-k*.9+math.sin(a)*78)],5));I-=gf(m.astype(np.float32),1.5)*9
    # verao: sol de raios retos e ondulados
    X,Y=k*.88,k*.88;G[:]=[X,Y,1.16]
    def sol(d):
        for i in range(16):
            a=i*math.pi/8;l=118 if i%2==0 else 98;w=.15;b=62
            if i%2==0:pol(d,[(X+math.cos(a-w)*b,Y+math.sin(a-w)*b),(X+math.cos(a)*l,Y+math.sin(a)*l),(X+math.cos(a+w)*b,Y+math.sin(a+w)*b)])
            else:lin(d,[(X+math.cos(a+.09*math.sin(t*.9))*(62+t*4),Y+math.sin(a+.09*math.sin(t*.9))*(62+t*4))for t in range(9)],10)
    I=np.maximum(I,relevo(masc(sol),11,24));I=np.maximum(I,relevo(masc(lambda d:circ(d,X,Y,56)),40,40))
    for sx in(-1,1):I-=gf(masc(lambda d:d.arc([*P(X+sx*20-12,Y-20),*P(X+sx*20+12,Y+2)],195,345,fill=255,width=int(6*U))).astype(np.float32),1.6)*16
    I-=gf(masc(lambda d:d.arc([*P(X-26,Y-14),*P(X+26,Y+28)],25,155,fill=255,width=int(6*U))).astype(np.float32),1.6)*16;I-=gf(masc(lambda d:lin(d,[(X,Y-8),(X-5,Y+8),(X+3,Y+9)],4)).astype(np.float32),1.5)*12
    # outono: folha de carvalho com bolota
    G[:]=[-k*.88,k*.86,1.2]
    pts,T=folha(-k*.84,k*.82,108,-.85);m=masc(lambda d:(pol(d,pts),lin(d,[T(-1,0),T(-1.38,.1)],10)));I=np.maximum(I,relevo(m,30,32))
    v=masc(lambda d:[lin(d,[T(-1,0),T(.92,0)],6)]+[lin(d,[T(u,0),T(u+.24,s*.44)],4)for u in(-.62,-.24,.14,.46)for s in(-1,1)]);I-=gf(v.astype(np.float32),1.4)*13
    bx,by=T(-.42,.92);I=np.maximum(I,relevo(masc(lambda d:d.ellipse([*P(bx-20,by-14),*P(bx+20,by+36)],fill=255)),20,30));I=np.maximum(I,relevo(masc(lambda d:d.pieslice([*P(bx-26,by-28),*P(bx+26,by+20)],180,360,fill=255)),14,38))
    X,Y=-k*.88,-k*.88;G[:]=[X,Y-(0 if frio else 22),1.16 if frio else 1.14]
    if frio:
        def neve(d):
            for i in range(6):
                a=i*math.pi/3+math.pi/6;e=lambda r,b=0:(X+math.cos(a)*r-math.sin(a)*b,Y+math.sin(a)*r+math.cos(a)*b);lin(d,[(X,Y),e(108)],12)
                for r,l in((46,26),(74,30)):
                    for s in(-1,1):lin(d,[e(r),e(r+l*.8,s*l)],9)
        I=np.maximum(I,relevo(masc(neve),7,26));I=np.maximum(I,relevo(masc(lambda d:circ(d,X,Y,18)),14,32))
    else:
        def nuv(d):
            for a,b,r in((-52,-16,38),(-8,-42,50),(46,-20,42),(80,0,26),(-80,2,24)):circ(d,X+a,Y+b,r)
            d.rounded_rectangle([*P(X-98,Y-16),*P(X+100,Y+24)],radius=int(20*U),fill=255)
        I=np.maximum(I,relevo(masc(nuv),34,34))
        for i,(a,b)in enumerate(((-66,52),(-24,66),(18,52),(60,66),(-45,100),(-2,112),(40,100))):
            m=masc(lambda d:(circ(d,X+a,Y+b+7,10),pol(d,[(X+a-9,Y+b+3),(X+a+4,Y+b-22),(X+a+10,Y+b+5)])));I=np.maximum(I,relevo(m,9,22))
    G[:]=[0,0,1];ic=I>.6;h=np.where(face,h+np.maximum(I,-8)*(1),h)
    # escala gravada na beira
    for i in range(48):
        a=i*math.pi/24;L=26 if i%4==0 else 13;m=masc(lambda d:lin(d,[(math.cos(a)*368,math.sin(a)*368),(math.cos(a)*(368-L),math.sin(a)*(368-L))],5 if i%4==0 else 3));h-=gf(m.astype(np.float32),1)*7
    return h,ic,R<497
OURO=np.array([[22,10,3],[66,36,9],[134,86,22],[196,142,48],[238,196,98],[255,240,190]],np.float32)
FERRO=np.array([[8,8,12],[26,27,34],[52,55,66],[92,98,112],[160,168,182],[236,242,250]],np.float32)
def luz(h,alfa,pal,fundo=None,suj=1.):
    h=gf(h,1.3)*U;gy,gx=np.gradient(h);nz=1/np.sqrt(1+(gx*1.15)**2+(gy*1.15)**2);nx,ny=-gx*1.15*nz,-gy*1.15*nz
    dif=np.clip(nx*-.52+ny*-.62+nz*.58,0,1);env=.5+.5*np.sin(ny*-4.2+nx*-1.6+.35);esp=np.clip(nx*-.36+ny*-.43+nz*.83,0,1)**26
    ao=np.clip((gf(h,16*U)-h)/(22*U),0,1)*.55+np.clip((gf(h,5*U)-h)/(7*U),0,1)*.5
    ris=gf(rng.normal(0,1,(S,S)),(.6,7));ris/=ris.std();man=gf(rng.normal(0,1,(S,S)),34);man/=man.std()
    t=.10+.60*dif+.17*env+.34*esp-.52*ao*suj+.012*ris+.022*man
    if fundo is not None:t=t+fundo
    t=np.clip(t,0,1)*(len(pal)-1);i=np.clip(t.astype(int),0,len(pal)-2);f=(t-i)[...,None];c=pal[i]*(1-f)+pal[i+1]*f
    return c
def salva(c,m,n):
    a=np.clip(gf(m.astype(np.float32),.8)*255,0,255);return Image.fromarray(np.dstack([np.clip(c,0,255),a]).astype(np.uint8),'RGBA').resize((n,n),Image.LANCZOS)


def folha_relogio():
    """Três quadros de 264 px: mostrador quente, mostrador frio e ponteiro."""
    global P
    N=264;F=Image.new('RGBA',(N*3,N))
    for j,frio in enumerate((False,True)):
        h,ic,m=mostrador(frio);face=(R<376);fd=np.where(face&~ic&(np.minimum(abs(xx-C),abs(yy-C))/U>8),-.07,0.);fd=gf(fd.astype(np.float32),1.5)
        c=luz(h,m,OURO,fd)
        # esmalte bem escuro e discreto, um tom por estacao, so no fundo
        ton={(1,-1):(58,84,40),(1,1):(120,74,14),(-1,1):(104,42,18),(-1,-1):(34,62,88)};mk=gf((face&~ic).astype(np.float32),2)
        for(sx,sy),q in ton.items():
            w=(mk*((xx-C)*sx>0)*((yy-C)*sy>0)*.30)[...,None];lum=c.mean(2,keepdims=True)/92;c=c*(1-w)+np.array(q,np.float32)*lum*w
        F.paste(salva(c,m,N),(j*N,0))
    # ponteiro de ferro azulado com cubo de latao
    def pont(d):
        pol(d,[(0,-352),(17,-292),(7,-276),(7,-196),(-7,-196),(-7,-276),(-17,-292)])
        q=[(28*math.sin(t*math.pi/20)**1.2,-206+t*4.6)for t in range(21)];pol(d,q+[(-a,b)for a,b in q[::-1]]);pol(d,[(8,-118),(10,0),(-10,0),(-8,-118)]);pol(d,[(8,0),(7,120),(-7,120),(-8,0)])
        d.ellipse([*P(-24,106),*P(24,190)],fill=255);d.ellipse([*P(-16,96),*P(16,158)],fill=0);pol(d,[(8,60),(7,128),(-7,128),(-8,60)])
        q=[(12*math.sin(t*math.pi/16)**1.2,-184+t*3)for t in range(17)];pol(d,q+[(-a,b)for a,b in q[::-1]],0)
    P_=P;P=lambda x,y:P_(x*1.75,y);m=masc(pont);P=P_;m0=np.hypot(xx-C,yy-C)/U<44;h=relevo(m,13,20);c=luz(h,m,FERRO,np.float32(-.12),.6);hb=np.where(m0,38*np.sqrt(np.clip(1-(R/46)**2,0,1))+toro(37,7,14),0);hb-=np.where(R<13,12,0);cb=luz(hb,m0,OURO);w=gf(m0.astype(np.float32),1)[...,None];c=c*(1-w)+cb*w
    al=m|m0;im=salva(c,al,N);som=Image.fromarray(np.dstack([np.zeros((S,S,3)),np.clip(gf(np.roll(al,(14,9),(0,1)).astype(np.float32),7)*150,0,255)]).astype(np.uint8),'RGBA').resize((N,N),Image.LANCZOS)
    F.paste(Image.alpha_composite(som,im),(2*N,0))

    return F


_OCULTOS = {k: v for k, v in globals().items() if k.startswith("_") and not k.startswith("__")}
