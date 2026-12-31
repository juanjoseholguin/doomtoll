# Grabado: convierte una imagen del juego en tinta de un solo color, con tramas que siguen la forma.
import cv2,numpy as np
G=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s)
def lic(th,n=16,seed=3,grain=1.5):
  H,W=th.shape;R=np.random.default_rng(seed);nz=G(R.normal(0,1,(H,W)),grain);Y,X=np.mgrid[:H,:W].astype('f4');S=nz.copy();dx0,dy0=np.cos(th).astype('f4'),np.sin(th).astype('f4')
  for sg in(1,-1):
    x,y=X.copy(),Y.copy();dx,dy=dx0*sg,dy0*sg
    for i in range(n):
      x+=dx*1.5;y+=dy*1.5;a=cv2.remap(dx0,x,y,1,borderMode=2);b=cv2.remap(dy0,x,y,1,borderMode=2);s=np.where(a*dx+b*dy<0,-1,1);dx,dy=a*s,b*s;S+=cv2.remap(nz,x,y,1,borderMode=2)
  # a rango 0..1 uniforme
  m,sd=cv2.blur(S,(65,65)),None;S=S-m;sd=np.sqrt(cv2.blur(S*S,(65,65)));z=S/(sd+1e-6);return 1/(1+np.exp(-1.7*z))
def field(L,s=9,bend=0.):
  g=G(L,3);gx,gy=cv2.Sobel(g,5,1,0),cv2.Sobel(g,5,0,1);a,b,c=G(gx*gx,s),G(gy*gy,s),G(gx*gy,s);return .5*np.arctan2(2*c,a-b)+np.pi/2+bend
def engrave(im,scale=2.,lo=.16,hi=.80,gam=1.,alpha=None,line=1.,cross=.32,grain=1.5,clip=2.6):
  """devuelve (tinta 0..1, mascara). tinta=1 es negro"""
  im=im.astype('f4')/255 if im.max()>1.5 else im;h,w=im.shape[:2];W,H=int(w*scale),int(h*scale);im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1);m=None if alpha is None else cv2.resize(alpha.astype('f4')/255,(W,H),interpolation=cv2.INTER_CUBIC).clip(0,1)
  L=im.max(2)*.45+im.mean(2)*.55;u=(L*255).clip(0,255).astype('u1');L=cv2.createCLAHE(clip,(6,6)).apply(u).astype('f4')/255
  if m is not None:L=L*m
  T=np.clip((G(L,1.6)-lo)/(hi-lo),0,1)**gam;th=field(L);a=lic(th,seed=3,grain=grain);b=lic(th+np.pi/3,seed=8,grain=grain)
  ink=np.maximum(a>T*1.04,(b>T/cross)&(T<cross)).astype('f4');ink[T<.05]=1;ink[T>.96]=0
  e=G(L,1.3)-G(L,3.4);ink=np.maximum(ink,(e<-.028/line)&(T<.93))
  if m is not None:
    k=(m>.5).astype('u1');rim=k-cv2.erode(k,np.ones((3,3),'u1'),iterations=2);ink=np.maximum(ink,rim)*k
  ink=np.clip((G(ink,.75)-.36)/.28,0,1);return ink,(m if m is None else np.clip((G((m>.5),.8)-.35)/.3,0,1))
def rgba(ink,mask,dark=(12,12,14),light=None):
  # tinta negra; con light, el papel del interior queda pintado
  h,w=ink.shape;o=np.zeros((h,w,4),'f4');k=ink[...,None]
  if light is None:o[...,:3]=dark;o[...,3]=ink*255
  else:o[...,:3]=np.array(dark)*k+np.array(light)*(1-k);o[...,3]=(mask if mask is not None else 1)*255
  return o.clip(0,255).astype('u1')
def gnarl(im,mask,s=1.,k=.55,seed=5):
  # piel reseca: surcos largos y grietas que siguen el volumen
  h,w=im.shape[:2];R=np.random.default_rng(seed);L=im.astype('f4').max(2)/255;th=field(L,14);a=lic(th,22,seed,2.6*s);b=lic(th+.9,10,seed+1,1.3*s);r=1-np.abs(2*a-1);q=np.clip((r-.72)/.28,0,1);d=1-k*np.clip(.75*(1-a)*1.1+.45*(b<.3),0,1);n=G(R.normal(0,1,(max(2,int(h/(46*s))),max(2,int(w/(46*s))))),.6);n=cv2.resize(n/(n.std()+1e-6),(w,h),interpolation=2);d*=np.clip(.92+.2*n,.45,1.2);return np.clip(im.astype('f4')*d[...,None]*(1+.25*q[...,None]),0,255)
def figure(path,H=2200,lo=.10,hi=1.02,gam=1.25,k=.6,scale=1,top=.35):
  m=cv2.imread(path,-1);s=H/max(m.shape[:2]);m=cv2.resize(m,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);a=m[...,3];im=gnarl(m[...,:3],a,s=H/1500*scale,k=k);y=np.linspace(0,1,m.shape[0])[:,None,None];im=im*(1.08-top*y)
  # borde en sombra para que el volumen gire
  dt=cv2.distanceTransform((a>127).astype('u1'),cv2.DIST_L2,5);im*=np.clip(0.7+dt/(H*.012)*.3,.7,1)[...,None];return engrave(im,1.,lo=lo,hi=hi,gam=gam,alpha=a,cross=.42,grain=1.7)
