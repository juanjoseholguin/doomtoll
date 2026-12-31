import cv2,numpy as np
R=lambda i:cv2.imread(f'avances/v3/t{i}.png')
def join(a,b,off):
  h=b.shape[0]+off;o=np.zeros((h,a.shape[1],3),'u1');o[:a.shape[0]]=a;m=a.shape[0]-60;o[m:]=b[m-off:];return o
def off(a,b,g):
  p=a[-200:-100,100:700];r=cv2.matchTemplate(b[:, 100:700],p,cv2.TM_SQDIFF);y=cv2.minMaxLoc(r)[2][1];return a.shape[0]-200-y
def up(a,s,out):
  a=a[:, :-2];b=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4).astype('f4');b+=(b-cv2.GaussianBlur(b,(0,0),2.2))*.75;h,w=b.shape[:2];g=np.random.default_rng(1).normal(0,1,(h,w)).astype('f4');g=cv2.GaussianBlur(g,(0,0),.9)*9;b+=g[...,None];cv2.imwrite(out,np.clip(b,0,255).astype('u1'),[1,93]);print(out,b.shape)
a,b=R(1),R(2);o=off(a,b,39);print(o);up(join(a,b,o),2.4,'avances/caso2/key1.jpg')
a,b=R(3),R(4);o=off(a,b,423);print(o);up(join(a,b,o),2.4,'avances/caso2/key2.jpg');up(R(5),2.4,'avances/caso2/key3.jpg')
