# Tráiler: pinturas con cámara, rótulos de metal y partida real. python tools/trailer.py
import cv2,numpy as np,glob,subprocess,sys,imageio_ffmpeg as ff
W,H=1280,720;B=72;C='avances/caso2/';rng=np.random.default_rng(2)
K={k:cv2.imread(C+f'key{k}.jpg') for k in(1,2,3)};N={i:cv2.imread(C+f'n/{i}.png',-1) for i in range(8)};N['t']=cv2.imread(C+'title.png',-1)
F={k:sorted(glob.glob(f'avances/film2/{k}/*.jpg')) for k in range(1,7)};G=[cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype('f4'),(0,0),.8)*5 for _ in range(4)]
yy,xx=np.mgrid[:H,:W].astype('f4');VG=1-.55*np.clip((((xx-W/2)/(W*.62))**2+((yy-H/2)/(H*.66))**2)-.35,0,1)[...,None]
ez=lambda u:u*u*(3-2*u)
def cam(k,a,b,u):
  # a,b = (centro x, centro y, ancho) en fracción de la pintura
  im=K[k];h,w=im.shape[:2];q=ez(np.clip(u,0,1));cx,cy,cw=[a[i]+(b[i]-a[i])*q for i in range(3)];cw*=w;ch=cw*H/W;x=np.clip(cx*w,cw/2,w-cw/2);y=np.clip(cy*h,ch/2,h-ch/2);M=np.array([[W/cw,0,W/2-x*W/cw],[0,W/cw,H/2-y*W/cw]],'f4');return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_AREA if cw>W else cv2.INTER_CUBIC).astype('f4')
def film(k,i):return cv2.imread(F[k][min(max(i,0),len(F[k])-1)]).astype('f4')
def put(f,im,cx,cy,w,a=1,sw=None,zoom=1):
  w=int(w*zoom);h=int(w*im.shape[0]/im.shape[1]);t=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA).astype('f4');x0=int(cx-w/2);y0=int(cy-h/2);X0,Y0=max(x0,0),max(y0,0);X1,Y1=min(x0+w,W),min(y0+h,H)
  if X1<=X0 or Y1<=Y0:return
  t=t[Y0-y0:Y1-y0,X0-x0:X1-x0];al=t[...,3:]/255*a;c=t[...,:3]
  if sw is not None:
    g=np.arange(t.shape[1])[None]+np.arange(t.shape[0])[:,None]*.6;s=np.exp(-((g-sw*(w+400)+100)/46)**2)[...,None];c=c+s*np.array([150,220,255])
  sh=cv2.GaussianBlur(al,(0,0),14);R=f[Y0:Y1,X0:X1];R*=1-(sh[...,None]*.75);R[:]=R*(1-al)+c*al
def rays(p):
  a=np.arctan2(yy-H*.46,xx-W/2);r=np.hypot(xx-W/2,yy-H*.46)/700;v=(np.sin(a*22+p*.5)+np.sin(a*13-p*.7)*.7+np.sin(a*37+p)*.4).clip(0,2);return (v*np.exp(-r*2.2))[...,None]*np.array([20,86,170])
def frame(n):
  b=n/B;u=lambda s,d:(b-s)/d;fl=0;sh=0
  if b<2:f=cam(1,(.56,.18,.20),(.57,.25,.62),u(0,2))*min(1,b*1.6);[put(f,N[0],640,500,760,np.clip((b-.7)*4,0,1),u(.7,1)),put(f,N[1],640,610,600,np.clip((b-1.0)*4,0,1),u(1,1))] if b>.7 else 0
  elif b<4:f=cam(1,(.30,.30,.42),(.42,.62,.62),u(2,2));fl=1-(b-2)*7;put(f,N[2],880,600,680,np.clip((b-2.8)*5,0,1),u(2.8,1)) if b>2.8 else 0
  elif b<5:f=film(1,150+n-4*B)
  elif b<5.5:f=film(1,222+n-5*B)
  elif b<6:f=film(2,95+n-int(5.5*B))
  elif b<7:f=cam(3,(.80,.42,.62),(.76,.42,.44),u(6,1));put(f,N[3],640,600,820,1,u(6.1,.8),1+.25*max(0,1-(b-6)*9))
  elif b<8:f=film(2,225+n-7*B)
  elif b<9:f=cam(3,(.20,.42,.62),(.25,.36,.42),u(8,1));put(f,N[4],640,600,640,1,u(8.1,.8),1+.25*max(0,1-(b-8)*9))
  elif b<10:f=film(3,185+n-9*B)
  elif b<11:f=cam(3,(.50,.60,.62),(.50,.48,.40),u(10,1));put(f,N[5],640,610,960,1,u(10.1,.8),1+.25*max(0,1-(b-10)*9))
  elif b<12:f=film(4,97+n-11*B)
  elif b<13:q=(n-12*B)//9;k,i=((1,190),(3,112),(2,250),(4,143),(3,220),(1,240),(2,290),(5,150))[q];f=film(k,i+(n-12*B)%9);fl=.35-((n-12*B)%9)*.15
  elif b<15:
    v=u(13,2);f=cam(2,(.5,.26,.95),(.5,.275,.44),v);g=f.mean(2,keepdims=True);f=(f*.35+g*.65)*np.array([1.05,.98,.92])*.72*min(1,(b-13)*2.5)*(.94+.06*np.sin(n*.9)*np.sin(n*.37))
    if b>13.9:put(f,N[6],640,600,620,np.clip((b-13.9)*1.6,0,1)*.92)
  elif b<16:f=film(5,97+n-15*B)
  elif b<16.5:f=cam(2,(.5,.72,.80),(.5,.66,.34),u(16,.5));sh=8*u(16,.5)
  elif b<18.2:f=film(6,20+n-int(16.5*B));fl=1.2-(b-16.5)*3;sh=max(0,26*(1-(b-16.5)*2))
  elif b<19:f=film(6,150+int((n-18.2*B)*1));put(f,N[7],640,560,760,np.clip((b-18.25)*5,0,1),u(18.3,.7))
  else:
    v=b-19;f=cam(1,(.55,.22,.8),(.55,.22,.62),v/3)*.13+rays(v*2);fl=.9-v*2.4;put(f,N['t'],640,330,1130,1,((v-.35)/1.1)%1.6,1+.5*max(0,1-v*6)**2);k=min(1,max(0,(v-.8)*3))
    if k>0:f[int(TX[1]):int(TX[1])+TT.shape[0],TX[0]:TX[0]+TT.shape[1]]+=TT.astype('f4')*k
    if v>2.2:f*=max(0,1-(v-2.2)/.8)
  if sh>.5:f=cv2.warpAffine(f.astype('f4'),np.array([[1.04,0,-W*.02+rng.normal(0,sh)],[0,1.04,-H*.02+rng.normal(0,sh)]],'f4'),(W,H))
  if fl>0:f=f+np.array([110,205,255])*fl
  lo=cv2.resize(np.clip(f-150,0,255).astype('f4'),(160,90),interpolation=cv2.INTER_AREA);lo=cv2.resize(cv2.GaussianBlur(lo,(0,0),5),(W,H));f=f+lo*np.array([.30,.42,.62]) # halo cálido de película
  f[...,2]=np.roll(f[...,2],1,1);f[...,0]=np.roll(f[...,0],-1,1);f=f*VG+G[n%4][...,None]*.55;return np.clip(f,0,255).astype('u1')
TT=cv2.imread(C+'n/url.png');TX=((W-TT.shape[1])//2,560)
if __name__=='__main__':
  if sys.argv[1:]==['v']:
    P=[cv2.resize(frame(int(n)),(384,216)) for n in np.array([.9,1.6,2.02,3.4,4.5,5.7,6.5,7.6,8.5,9.6,10.5,11.7,13.8,14.7,15.6,16.4,16.6,18.6,19.3,20.6])*B];cv2.imwrite('avances/v2/pl.jpg',np.vstack([np.hstack(P[i:i+5]) for i in range(0,20,5)]));sys.exit()
  if sys.argv[1:2]==['p']:
    a,b=int(sys.argv[2]),int(sys.argv[3]);w=ff.write_frames(f'avances/v3/tr{a}.mp4',(W,H),fps=30,quality=None,output_params=['-crf','12','-preset','veryfast'],pix_fmt_in='bgr24',macro_block_size=8);w.send(None)
    for n in range(a,b):w.send(frame(n).tobytes())
    w.close();sys.exit()
  Z=22*B;cut=[0,Z//3,2*Z//3,Z];ps=[subprocess.Popen([sys.executable,__file__,'p',str(cut[i]),str(cut[i+1])]) for i in range(3)];[p.wait() for p in ps]
  open('avances/v3/l.txt','w').write(''.join(f"file 'tr{c}.mp4'\n" for c in cut[:3]));subprocess.run([ff.get_ffmpeg_exe(),'-y','-loglevel','error','-f','concat','-i','avances/v3/l.txt','-i',C+'trailer.wav','-c:v','libx264','-b:v','1330k','-maxrate','4000k','-bufsize','8000k','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',C+'doomtoll-trailer.mp4'])
