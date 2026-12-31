# Pinta una toma del juego: noche azul, negros hondos y un solo fuego. python tools/paint.py entrada salida [brillo]
import cv2,numpy as np,sys,os
G=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
COLD=([.025,.16,.42,.74,.93,1.],[.008,.035,.13,.44,.80,.97],[.008,.020,.045,.22,.64,.92])
P=lambda x,k=COLD:np.stack([np.interp(x,[0,.15,.35,.6,.82,1],q) for q in k],-1).astype('f4')
def grade(C,gain=1.,keep=1.,gam=1.25,moon=None):
  b,g,r=C[...,0],C[...,1],C[...,2];L=np.clip((.20*b+.50*g+.30*r)*gain,0,1)**gam;warm=ss(.02,.24,np.minimum(r-b,r-.62*g)+.10*(r>.5)*(r>b))*ss(.16,.45,r)
  if moon:
    H,W=r.shape;Y,X=np.mgrid[:H,:W];d=np.hypot(X-moon[0]*W,Y-moon[1]*H)/(moon[2]*W);k=ss(1.02,.99,d)*(Y<moon[3]*H);warm=warm*(1-k);L=L*(1-k)+np.clip(L*1.13+.06*(r>g*1.3),0,1)*k
  green=ss(.08,.30,g-np.maximum(b,r))
  F=np.stack([r*.10,r*r*.42+g*.10,r*1.02],-1);E=np.stack([g*.16,g*.62,g*.26],-1);O=P(L);O=O*(1-green[...,None]*.7)+E*green[...,None]*.7;w=(warm*keep)[...,None];return O*(1-w)+F*w
def brush(C,n=7,step=1.4,k=.62,tex=.08,seed=7):
  H,W=C.shape[:2];R=np.random.default_rng(seed);Y,X=np.mgrid[:H,:W].astype('f4');g=G(np.clip(C,0,1)@np.array([.15,.55,.30],'f4'),3);gx,gy=cv2.Sobel(g,5,1,0),cv2.Sobel(g,5,0,1);jx,jy,jz=G(gx*gx,12),G(gy*gy,12),G(gx*gy,12);th=.5*np.arctan2(2*jz,jx-jy)+np.pi/2;dx,dy=np.cos(th),np.sin(th);nz=G(R.normal(0,1,(H,W)),1.3);S=np.zeros((H,W),'f4');A=np.zeros((H,W,3),'f4');C=C.astype('f4')
  for i in range(-n,n+1):mx,my=(X+dx*i*step).astype('f4'),(Y+dy*i*step).astype('f4');S+=cv2.remap(nz,mx,my,1,borderMode=2);A+=cv2.remap(C,mx,my,1,borderMode=2)*(1-abs(i)/(n+1))
  return (A/(n+1)*k+C*(1-k))*(1+tex*S/S.std())[...,None]
def finish(C,vig=.55):
  H,W=C.shape[:2];Y,X=np.mgrid[:H,:W].astype('f4');b=np.clip(C-.62,0,1);C=C+G(b,22)*.34+G(b,70)*.24;C=C*(1-vig*ss(.35,.95,np.hypot(X/W-.5,Y/H-.5)*1.3))[...,None]+np.array([.026,.009,.010]);C=C+G(np.random.default_rng(3).normal(0,1,(H,W)),.8)[...,None]*.026;C=np.clip(C,0,1);return C*.55+(C*C*(3-2*C))*.45
if __name__=='__main__':
  a=sys.argv
  if a[1]=='boss':
    # jefes sobre sus escenas ya pintadas
    D='avances/caso2/'
    def mk(bg,box,L,out,W=2400,H=1350,mist=1.):
      B=cv2.imread(D+bg).astype('f4')/255;h,w=B.shape[:2];x,y,bw=int(box[0]*w),int(box[1]*h),int(box[2]*w);B=B[y:y+bw*H//W,x:x+bw];B=G(cv2.resize(B,(W,H),interpolation=2),5)*.85;R=np.random.default_rng(5);Y,X=np.mgrid[:H,:W].astype('f4')
      for n,cx,by,hh in L:
        m=cv2.imread(D+'c2/'+n+'.png',-1).astype('f4')/255;k=hh/m.shape[0];m=cv2.resize(m,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC).clip(0,1);p=np.zeros((H,W,4),'f4');x0,y0=int(cx-m.shape[1]/2),int(by-m.shape[0]);a0,b0=max(x0,0),max(y0,0);a1,b1=min(x0+m.shape[1],W),min(y0+m.shape[0],H);p[b0:b1,a0:a1]=m[b0-y0:b1-y0,a0-x0:a1-x0];al=p[...,3:];sh=G(al[...,0],60)[...,None];B=B*(1-.55*sh);low=ss(by-hh*.55,by,Y)[...,None];c=p[...,:3]*.86*(1-.86*low);B=B*(1-al)+c*al
        f=G(cv2.resize(R.normal(0,1,(H//90,W//320)).astype('f4'),(W,H),interpolation=2),3);B+=(np.exp(-((Y-by)/(H*.075))**2)*np.clip(.55+f*.7,0,1.5)*.5*mist)[...,None]*np.array([.62,.20,.06])
      cv2.imwrite(D+out,(finish(B,.45)*255).astype('u1'),[1,93])
    mk('key3.jpg',(.18,0,.66),[('queen',1200,1010,900)],'v_queen.jpg');mk('key1.jpg',(.25,.0,.55),[('dirge',1200,1330,1240)],'v_dirge.jpg');mk('key3.jpg',(0,.18,.70),[('ladle',1220,1330,1200)],'v_ladle.jpg')
    mk('key3.jpg',(.30,0,.42),[('queen',675,1450,1000)],'p_queen.jpg',1350,2400);mk('key3.jpg',(.02,0,.42),[('ladle',700,1900,1450)],'p_ladle.jpg',1350,2400)
    mk('key3.jpg',(.02,0,.96),[('queen',1960,800,660),('dirge',765,1390,1130),('ladle',1370,1430,1080)],'v_all.jpg',2740,1542);sys.exit()
  if a[1]=='cast':
    os.makedirs('avances/caso2/c2',exist_ok=True)
    for f in os.listdir('avances/caso2/c'):
      m=cv2.imread('avances/caso2/c/'+f,-1);C=m[...,:3].astype('f4')/255;C=C*.42+grade(C,1.25,.85,1.05)*.58;C=brush(C,4,1.2,.5,.05);C=np.clip(C,0,1);C=C*.5+(C*C*(3-2*C))*.5;cv2.imwrite('avances/caso2/c2/'+f,np.dstack([(C*255).astype('u1'),m[...,3]]))
  else:
    C=cv2.imread(a[1]).astype('f4')/255;C=finish(brush(grade(C,float(a[3]) if len(a)>3 else 1,moon=[float(v) for v in a[4].split(',')] if len(a)>4 else None)));cv2.imwrite(a[2],(C*255).astype('u1'),[1,94])
