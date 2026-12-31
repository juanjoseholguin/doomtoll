# Letras de hueso bajo la luna: quita el cromo dorado y deja solo el badajo encendido.
import cv2,numpy as np,glob,os,shutil
C='avances/caso2/'
def bone(p,o,clap=None):
  im=cv2.imread(p,-1).astype('f4');a=im[...,3:]/255;f=im[...,:3]/255;L=f.max(2);h,w=L.shape;R=np.random.default_rng(4)
  n=lambda s:(lambda q:(q-q.min())/(q.max()-q.min()))(cv2.GaussianBlur(R.normal(0,1,(h,w)).astype('f4'),(0,0),s))
  B=cv2.GaussianBlur(L,(0,0),h/150);x=np.clip(.60+.30*(B-.45)+.10*(L-B),0,1);ink=np.clip((.20-L)/.12,0,1)*np.clip((.34-B)/.12,0,1)
  yy=np.linspace(0,1,h)[:,None];x=x*(1.12-.38*yy)+.34*(n(h/60)-.5)+.10*(n(h/260)-.5);cr=np.clip(1-np.abs(n(h/22)-.5)/.010,0,1)*(n(h/9)>.56);x-=cr*.30
  P=[0,.2,.42,.66,.88,1.];c=np.stack([np.interp(x,P,q) for q in([.10,.30,.50,.68,.84,.94],[.03,.13,.37,.66,.90,.99],[.03,.13,.36,.68,.95,1.])],-1)
  c=c*(1-ink[...,None])+np.array([.085,.02,.018])*ink[...,None]
  if clap:
    X,Y=np.meshgrid(np.arange(w),np.arange(h));k=np.clip((clap[2]*w-np.hypot(X-clap[0]*w,Y-clap[1]*h))/8,0,1)[...,None];c=c*(1-k)+np.clip(f*1.15,0,1)*k
  cv2.imwrite(o,np.dstack([(c*255).clip(0,255),a[...,0]*255]).astype('u1'))
if __name__=='__main__':
  os.makedirs(C+'gold',exist_ok=True)
  for p in[C+'title.png']+glob.glob(C+'n/[0-9]*.png'):
    q=C+'gold/'+os.path.basename(p)
    if not os.path.exists(q):shutil.copy(p,q)
    bone(q,p,(.7135,.50,.030) if 'title' in p else None)
  t=cv2.imread(C+'title.png',-1);cv2.imwrite('public/title.webp',cv2.resize(t,(1400,round(1400*t.shape[0]/t.shape[1])),interpolation=cv2.INTER_AREA),[64,88])
