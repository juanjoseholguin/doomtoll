import sys,cv2,numpy as np,os
D=os.environ.get('OUT','avances/caso2/c')+'/'
for n in sys.argv[1:]:
  a=cv2.imread(D+n+'_a.png').astype(np.float32);m=cv2.imread(D+n+'_m.png',0).astype(np.float32)/255;H,W=m.shape;yy,xx=np.mgrid[0:H,0:W];vg=1-(((xx+.5)/W-.5)**2+((yy+.5)/H-.5)**2)*.72;m/=vg;a/=vg[...,None];m/=np.percentile(m[m>.5],50)
  m=np.clip((m-.90)/.07,0,1);cs,_h=cv2.findContours((m>.5).astype(np.uint8),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);[cv2.drawContours(m,[q],-1,1.0,-1) for q,hh in zip(cs,_h[0] if _h is not None else []) if hh[3]>=0 and cv2.contourArea(q)<900];k=(m>.5).astype(np.uint8);c,l,s,_=cv2.connectedComponentsWithStats(k);
  m=cv2.GaussianBlur(cv2.erode(m,np.ones((3,3))),(0,0),.8);o=np.dstack([np.clip(a,0,255),m*255]).astype(np.uint8);ys,xs=np.where(m>.05)
  if len(xs)==0: print(n,'vacio',file=sys.stderr);continue
  o=o[max(0,ys.min()-6):ys.max()+6,max(0,xs.min()-6):xs.max()+6];cv2.imwrite(D+n+'.png',o)
  os.remove(D+n+'_a.png');os.remove(D+n+'_m.png')
f=[x for x in sorted(os.listdir(D)) if x.endswith('.png') and x[-6:-4] not in('_a','_m')];S=360;G=np.zeros((S*-(-len(f)//6),S*6,3),np.uint8);G[:]=(60,30,40)
for i,x in enumerate(f):
  q=cv2.imread(D+x,-1);k=(S-10)/max(q.shape[:2]);q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_AREA);h,w=q.shape[:2];y=i//6*S+(S-h)//2;z=i%6*S+(S-w)//2;al=q[...,3:]/255.;G[y:y+h,z:z+w]=q[...,:3]*al+G[y:y+h,z:z+w]*(1-al)
cv2.imwrite('avances/v2/cast.jpg',G)
