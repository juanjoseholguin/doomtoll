# Póster: pinta a mano (con números) las capas que salen del juego. python tools/poster.py
import cv2,numpy as np
D='avances/v3/po/';rd=lambda n:cv2.imread(D+n+'.jpg').astype('f4')/255;W,H=1600,2400;R=np.random.default_rng(7)
bg,al,mk,mh=[rd(n) for n in('bg','all','mk','mh')];Y,X=np.mgrid[:H,:W].astype('f4');u,v=X/W,Y/H
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));G=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s)
def noi(sx,sy,s=1):
  q=G(cv2.resize(R.normal(0,1,(max(2,int(H/sy)),max(2,int(W/sx)))).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC),1);return (q-q.mean())/(q.std()+1e-6)*s
fb=lambda s,o=5:sum(noi(s/2**i,s/2**i)*.5**i for i in range(o))
lum=lambda a:a@np.array([.15,.55,.30],'f4')
P=lambda x,k:np.stack([np.interp(x,[0,.15,.35,.6,.82,1],q) for q in k],-1).astype('f4')
COLD=([.025,.16,.42,.74,.93,1.],[.008,.035,.13,.44,.80,.97],[.008,.020,.045,.22,.64,.92])
K=ss(.70,.84,mk.min(2))*(1-ss(.700,.712,v));K=G(K,1);M=ss(.86,.97,mh.min(2));M=G(M,.8)
# cielo y luna
Lb=lum(bg);el=np.hypot((X-796)/622,(Y-880)/606);moon=ss(1.0,.99,el)*ss(.14,.22,Lb+.0*u);moon=np.maximum(moon,ss(1.,.99,el)*(np.abs(u-.5)<.12)*(v>.22)*(v<.62));moon=G(moon,1.2)
arch=ss(.13,.07,bg[...,0])*(1-moon)
sky=np.clip(.05+.30*ss(.75,.05,v)*0+.20*np.exp(-np.maximum(el-1,0)*3.2)+.05*fb(500),0,1);cl=fb(420,6)+.8*noi(900,120);sky+=.16*ss(.2,1.6,cl)*np.exp(-np.maximum(el-1,0)*2)
st=(R.random((H,W))>.9993)*R.random((H,W));sky+=(G(st,1.1)*9+G(st*(st>.8),4)*30)*(1-arch)
cr=fb(260,6);cr2=np.abs(fb(130,5));mare=ss(.1,1.5,fb(520,4));face=cv2.GaussianBlur(Lb,(0,0),2)
ml=.66-.24*mare+.045*cr-.10*np.exp(-cr2*9)-.42*ss(.55,1.02,el)**2;ln_=ss(.34,.12,lum(bg))*ss(1,.97,el);det=(G(Lb,5)-G(Lb,60))*1.1;ml=ml+np.clip(det,-.25,.2);ml-=ln_*.62
for cx,cy in((-.30,.02),(.30,.02)):ml-=.20*np.exp(-(((X-796)/622-cx)/.22)**2-(((Y-880)/606-cy)/.17)**2)
x=sky*(1-moon)+ml*moon;C=P(x,COLD);C=C*(1-moon[...,None]*.10)+np.array([.86,.93,1.])*moon[...,None]*.10*ml[...,None]
# arco, torres y piso
stone=np.clip(lum(bg)*.62,0,1);floor=ss(.725,.745,v);far=(1-moon)*(1-floor)*ss(.42,.52,v)
C=C*(1-arch[...,None])+P(np.clip(stone*1.35+.05,0,1),COLD)*arch[...,None]
f=np.clip(lum(al)*.62,0,1)*(.35+.9*np.exp(-((u-.5)/.30)**2));f*=.55+.75*ss(1.02,.74,v);C=C*(1-floor[...,None])+P(f,COLD)*floor[...,None]
C=C*(1-far[...,None]*.55)+P(.10+.10*fb(300)*.4,COLD)*far[...,None]*.55
bellm=(bg[...,2]>bg[...,0]*1.5)*(v<.14);bellm=G(bellm,1.5)[...,None];bl=lum(bg)[...,None]*(1.0-.35*ss(.0,1,fb(60)*.5+.5))[...,None];C=C*(1-bellm)+bl*np.array([.16,.50,1.0])*.95*bellm
# rey: sombra con filo de luna
kl=lum(al);fold=np.sin((u-.5)*(70/(0.6+v))+1.6*noi(300,900)+.6*fb(200));body=ss(.50,.58,v)
kx=np.clip(kl*.42-.015,0,1)+.035*fold*body*ss(.0,.1,K)+.012*fb(70);inn=G(K,16);edge=np.clip((1-inn)*2,0,1)*K;up=np.clip((G(np.roll(K,26,0),12)-G(np.roll(K,-26,0),12)),-1,1)
kx=kx*.95+edge*(.58-.16*body)*(.75+.35*noi(40,40)*.5);kc=P(np.clip(kx,0,1),COLD)
C=C*(1-K[...,None])+kc*K[...,None]
add=np.zeros((H,W,3),'f4');FIRE=np.array([.10,.42,1.]);HOT=np.array([.62,.92,1.])
def flame(x,y,s,a=1):
  global add,C
  yy=(Y-y)/s;xx=(X-x)/s;wd=.34*np.clip(1+yy*.42,0,1)*ss(.75,.1,yy)+1e-3;core=ss(1.1,.35,np.abs(xx+.12*np.sin(yy*2.2))/wd)*(yy<.75)*(yy>-2.4);r=np.hypot(xx,yy+.6)
  C=C*(1-core[...,None]*a.__float__()*.9) if a<1 else C
  add+=(core[...,None]*1.2*(HOT*.95+FIRE*.35)+np.exp(-r*1.1)[...,None]*FIRE*.30+np.exp(-r*.40)[...,None]*np.array([.0,.10,.40])*.12)*a
for x,y,s in((828,556,34),(684,642,30),(968,664,30),(720,735,24),(772,742,22),(868,735,22),(918,722,24)):flame(x,y,s,.9)
# boca del vientre
def poly(pts,s=1.5):
  m=np.zeros((H,W),'f4');cv2.fillPoly(m,[np.array(pts,'i4')],1.,cv2.LINE_AA);return G(m,s)
cx,cy,hw=806,1545,262;T=np.linspace(-1,1,60);top=[(cx+t*hw,cy-118*(1-abs(t)**2.4)+18*np.sin(t*7)) for t in T];bot=[(cx+t*hw,cy+128*(1-abs(t)**2.2)+12*np.sin(t*9)) for t in T[::-1]]
maw=poly(top+bot,2);teeth=np.zeros((H,W),'f4')
TR=np.random.default_rng(21)
for i in range(13):
  t=-.88+i*.1467+TR.uniform(-.03,.03);w=TR.uniform(9,17);l=TR.uniform(44,120)*(1-abs(t)**3);yt=cy-118*(1-abs(t)**2.4)+18*np.sin(t*7);yb=cy+128*(1-abs(t)**2.2)+12*np.sin(t*9);x0=cx+t*hw;q=TR.uniform(-16,16);m=l*.55
  teeth=np.maximum(teeth,poly([(x0-w,yt-16),(x0+w,yt-16),(x0+w*.55+q*.3,yt+m),(x0+q,yt+l),(x0-w*.35+q*.3,yt+m)],1.4));x0+=TR.uniform(10,26);l*=TR.uniform(.5,.95);m=l*.55
  teeth=np.maximum(teeth,poly([(x0-w,yb+16),(x0+w,yb+16),(x0+w*.4,yb-m),(x0+q*.8,yb-l),(x0-w*.5,yb-m)],1.4))
maw=maw*K;teeth*=maw;r=np.hypot((X-cx)/hw,(Y-cy)/150);glow=np.clip(1.22-r*1.12+.16*fb(150),0,1.2)
mc=np.stack([np.interp(glow,[0,.4,.8,1.2],q) for q in([.02,.05,.10,.45],[.0,.05,.32,.85],[.10,.62,1.,1.])],-1);mc=mc*(1-teeth[...,None])+(np.array([.045,.035,.075])+np.clip(G(teeth,7)*-1+1,0,1)[...,None]*np.array([.10,.30,.62])*np.clip(glow,0,1)[...,None])*teeth[...,None];C=C*(1-maw[...,None])+mc*maw[...,None]
add+=(np.exp(-np.maximum(r-.75,0)*2.6)*(1-maw)*.34)[...,None]*np.array([.05,.09,.75])
for ex in(766,872):add+=np.exp(-np.hypot(X-ex,Y-1040)/7)[...,None]*np.array([.35,.6,1.])*1.1+np.exp(-np.hypot(X-ex,Y-1040)/26)[...,None]*np.array([.02,.10,.55])*.5
# niebla
mist=(np.exp(-((v-.700)/.035)**2)*.62+np.exp(-((v-.61)/.07)**2)*.16)*np.clip(.65+.40*(noi(700,90)+.5*fb(260)),0,1.7);mist*=1-.75*np.exp(-((u-.503)/.13)**2)*(v<.70);C=C+mist[...,None]*np.array([.62,.20,.06])*(1-M[...,None])
C=C+add*(1-M[...,None]*.93)
# reflejo cálido en el piso
fl=floor*np.exp(-(((u-.49)/.20)**2+((v-.80)/.075)**2))*np.clip(lum(al)*2.2,0,1);C+=fl[...,None]*np.array([.06,.26,.85])*.55
# Dagra a contraluz con su vela
hl=lum(al);sd=np.clip(G(M,5)-G(np.roll(M,-7,1),5),0,1)*3;hr=np.clip((1-G(M,5))*1.5,0,1)*M;Hc=np.clip(hl*.16,0,1)[...,None]*np.array([.5,.5,.9])+(hr*(X<806))[...,None]*np.array([.12,.42,.95])*.95+(hr*(X>=806))[...,None]*np.array([.85,.40,.22])*.55
C=C*(1-M[...,None])+Hc*M[...,None];add[:]=0;flame(733,1478,20,1.25);wk=M*np.exp(-(np.hypot(X-733,Y-1520)/46)**2);C+=add+wk[...,None]*np.array([.30,.66,.95])
# pincelada: ruido estirado a lo largo de las formas
g=G(lum(np.clip(C,0,1)),3);gx,gy=cv2.Sobel(g,5,1,0),cv2.Sobel(g,5,0,1);jx,jy,jz=G(gx*gx,14),G(gy*gy,14),G(gx*gy,14);th=.5*np.arctan2(2*jz,jx-jy)+np.pi/2;dx,dy=np.cos(th),np.sin(th);nz=G(R.normal(0,1,(H,W)),1.3);S=np.zeros((H,W),'f4');CC=np.zeros_like(C);C=C.astype('f4')
for i in range(-7,8):mx,my=(X+dx*i*1.4).astype('f4'),(Y+dy*i*1.4).astype('f4');S+=cv2.remap(nz.astype('f4'),mx,my,1,borderMode=2);CC+=cv2.remap(C,mx,my,1,borderMode=2)*(1-abs(i)/8)
S/=S.std();CC/=8.;q=(M*.75)[...,None];C=CC*(1-q)*.62+C*(q+(1-q)*.38);C*=(1+(.085-.035*moon)*S)[...,None]
b=np.clip(C-.62,0,1);C+=G(b,22)*.30+G(b,70)*.20;C*=(1-.55*ss(.35,.95,np.hypot((u-.5)*1.15,(v-.52)*.95)))[...,None];C*=(1-.80*ss(.80,.93,v))[...,None];C+=np.array([.030,.010,.012])
C+=G(R.normal(0,1,(H,W)),.8)[...,None]*.030;C=np.clip(C,0,1);C=C*.55+(C*C*(3-2*C))*.45;cv2.imwrite('avances/caso2/poster-art.jpg',(C*255).astype('u1'),[1,95])
t=cv2.imread('avances/caso2/title.png',-1).astype('f4')/255;w=1330;t=cv2.resize(t,(w,round(w*t.shape[0]/t.shape[1])),interpolation=cv2.INTER_AREA);x0=(W-w)//2;y0=1985;q=C[y0:y0+t.shape[0],x0:x0+w];q[:]=q*(1-t[...,3:])+t[...,:3]*.90*t[...,3:]
cv2.imwrite('avances/caso2/poster.png',(C*255).astype('u1'));cv2.imwrite('avances/v2/pl.jpg',cv2.resize((C*255).astype('u1'),(800,1200),interpolation=cv2.INTER_AREA))
