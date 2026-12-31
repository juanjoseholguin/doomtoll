# Tráiler vertical 1080x1920: python tools/vertical.py [v]
import cv2,numpy as np,glob,subprocess,sys,wave,imageio_ffmpeg as ff
W,H=1080,1920;B=72;C='avances/caso2/';rng=np.random.default_rng(2);BARS=19
E='avances/caso3/t/'
K={k:cv2.imread(E+f) for k,f in((1,'key1.jpg'),(2,'poster-art.jpg'),(3,'p_queen.jpg'),(5,'p_ladle.jpg'))};N={i:cv2.imread(E+f'n/{i}.png',-1) for i in range(8)};N['t']=cv2.imread(E+'title.png',-1);TT=cv2.imread(C+'n/url.png')
F={k:sorted(glob.glob(f'avances/filmv/{k}/*.jpg')) for k in range(1,7)};G=[cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype('f4'),(0,0),.9)*4 for _ in range(3)]
yy,xx=np.mgrid[:H,:W].astype('f4');VG=1-.5*np.clip((((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.62))**2)-.35,0,1)[...,None]
def cam(k,a,b,u):
  im=K[k];h,w=im.shape[:2];q=np.clip(u,0,1);q=q*q*(3-2*q);cx,cy,cw=[a[i]+(b[i]-a[i])*q for i in range(3)];cw=min(cw*w,h*W/H);ch=cw*H/W;x=np.clip(cx*w,cw/2,w-cw/2);y=np.clip(cy*h,ch/2,h-ch/2);return cv2.warpAffine(im,np.array([[W/cw,0,W/2-x*W/cw],[0,W/cw,H/2-y*W/cw]],'f4'),(W,H),flags=cv2.INTER_CUBIC).astype('f4')
film=lambda k,i:cv2.imread(F[k][min(max(int(i),0),len(F[k])-1)]).astype('f4')
def put(f,im,cy,w,a=1,sw=None,zoom=1):
  if a<=0:return
  w=int(w*zoom);h=int(w*im.shape[0]/im.shape[1]);t=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA).astype('f4');x0=(W-w)//2;y0=int(cy-h/2);X0=max(x0,0);X1=min(x0+w,W);t=t[:,X0-x0:X1-x0];al=t[...,3:]/255*a;c=t[...,:3]
  if sw is not None:g=np.arange(t.shape[1])[None]+np.arange(h)[:,None]*.6;c=c+np.exp(-((g-sw*(w+400)+100)/40)**2)[...,None]*np.array([110,150,180])
  R=f[y0:y0+h,X0:X1];sh=cv2.GaussianBlur(al,(0,0),14)[...,None];R*=1-sh*.75;R[:]=R*(1-al)+c*al
def frame(n):
  o=n/B;b=o+1 if o<7 else o+3;m=int(round((b-int(b))*B));u=lambda s,d:(b-s)/d;fl=sh=0;TY=1290
  if b<2:f=cam(1,(.51,.36,.26),(.51,.36,.42),u(1,1));put(f,N[0],1130,880,np.clip(o*9,0,1),u(1,1));put(f,N[1],1270,700,np.clip((o-.35)*6,0,1),u(1.35,.8))
  elif b<4:f=cam(1,(.43,.60,.24),(.46,.52,.42),u(2,2));fl=1-(b-2)*9;put(f,N[2],TY,860,np.clip((b-2.7)*5,0,1),u(2.7,1))
  elif b<5:f=film(1,150+(b-4)*B)
  elif b<5.5:f=film(1,222+(b-5)*B)
  elif b<6:f=film(2,95+(b-5.5)*B)
  elif b<7:f=cam(3,(.5,.44,1),(.5,.40,.72),u(6,1));put(f,N[3],TY,900,1,u(6.1,.8),1+.2*max(0,1-(b-6)*9))
  elif b<8:f=film(2,225+(b-7)*B)
  elif b<11:f=cam(5,(.5,.55,1),(.5,.46,.74),u(10,1));put(f,N[5],TY+60,980,1,u(10.1,.8),1+.08*max(0,1-(b-10)*9))
  elif b<12:f=film(4,97+(b-11)*B)
  elif b<13:j=int(round((b-12)*B));q=min(j//9,7);k,i=((1,190),(3,112),(2,250),(4,143),(3,220),(1,240),(2,290),(5,150))[q];f=film(k,i+j%9);fl=.3-(j%9)*.13
  elif b<15:f=cam(2,(.5,.36,.98),(.5,.42,.66),u(13,2))*.95*min(1,(b-13)*2.5);put(f,N[6],TY,700,np.clip((b-13.9)*1.6,0,1)*.95)
  elif b<16:f=film(5,97+(b-15)*B)
  elif b<16.5:f=cam(2,(.49,.64,.70),(.485,.65,.34),u(16,.5));sh=8*u(16,.5)
  elif b<18.2:f=film(6,20+(b-16.5)*B);fl=1.1-(b-16.5)*8;sh=max(0,22*(1-(b-16.5)*2))
  elif b<19:f=film(6,150+(b-18.2)*B);put(f,N[7],TY,860,np.clip((b-18.25)*5,0,1),u(18.3,.7))
  else:
    v=b-19;f=cam(1,(.47,.5,.42),(.49,.46,.38),v/3)*.55;fl=.8-v*2.4;put(f,N['t'],760,1000,1,((v-.35)/1.1)%1.6,1+.06*max(0,1-v*6)**2);k=min(1,max(0,(v-.6)*3))
    if k>0:s=900/TT.shape[1];t=cv2.resize(TT,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC);f[1010:1010+t.shape[0],90:90+t.shape[1]]+=t.astype('f4')*k
    if v>2.6:f*=max(0,1-(v-2.6)/.4)
  if sh>.5:f=cv2.warpAffine(f.astype('f4'),np.array([[1.04,0,-W*.02+rng.normal(0,sh)],[0,1.04,-H*.02+rng.normal(0,sh)]],'f4'),(W,H))
  if fl>0:f=f+np.array([215,120,105])*fl*.55
  lo=cv2.resize(np.clip(f-150,0,255).astype('f4'),(90,160),interpolation=cv2.INTER_AREA);f=f+cv2.resize(cv2.GaussianBlur(lo,(0,0),5),(W,H))*np.array([.46,.32,.42]);return np.clip(f*VG+G[n%3][...,None]*.4,0,255).astype('u1')
if __name__=='__main__':
  a=sys.argv[1:]
  if a[:1]==['v']:
    P=[cv2.resize(frame(int(t*B)),(180,320)) for t in(.12,.8,1.1,2.8,3.4,4.7,5.4,6.6,7.5,8.7,9.3,9.8,11.2,11.8,12.6,13.4,13.7,15.6,16.3,17.6)];cv2.imwrite('avances/v2/pl.jpg',np.vstack([np.hstack(P[:10]),np.hstack(P[10:])]));sys.exit()
  if a[:1]==['p']:
    s,e=int(a[1]),int(a[2]);w=ff.write_frames(f'avances/v3/ve{s}.mp4',(W,H),fps=30,quality=None,output_params=['-crf','13','-preset','ultrafast'],pix_fmt_in='bgr24',macro_block_size=8);w.send(None)
    for n in range(s,e):w.send(frame(n).tobytes())
    w.close();sys.exit()
  w=wave.open(C+'trailer.wav');sr,ch=w.getframerate(),w.getnchannels();A=np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,ch).astype('f4');q=lambda b:int(b*B/30*sr);x=int(.02*sr);r=np.linspace(0,1,x)[:,None];L=A[q(1):q(8)+x].copy();R=A[q(10):q(22)].copy();L[-x:]=L[-x:]*(1-r)+R[:x]*r;A=np.concatenate([L,R[x:]]);e=int(.25*sr);A[:x]*=r;A[-e:]*=np.linspace(1,0,e)[:,None];o=wave.open('avances/v3/v.wav','wb');o.setnchannels(ch);o.setsampwidth(2);o.setframerate(sr);o.writeframes(A.astype('<i2').tobytes());o.close()
  Z=BARS*B;cut=[Z*i//3 for i in range(4)];ps=[subprocess.Popen([sys.executable,__file__,'p',str(cut[i]),str(cut[i+1])]) for i in range(3)];[p.wait() for p in ps];open('avances/v3/lv.txt','w').write(''.join(f"file 've{c}.mp4'\n" for c in cut[:3]))
  subprocess.run([ff.get_ffmpeg_exe(),'-y','-loglevel','error','-f','concat','-i','avances/v3/lv.txt','-i','avances/v3/v.wav','-c:v','libx264','-b:v','4600k','-maxrate','9000k','-bufsize','12000k','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',C+'doomtoll-vertical.mp4'])
