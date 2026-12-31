# Pasa las escenas y rótulos del tráiler a grabado en color. python tools/woodcut.py
import sys;sys.path.insert(0,'tools')
from engrave import *;from multiprocessing import Pool
C='avances/caso2/';O='avances/caso3/t/';K=np.array((46,5,8.));M=np.array((255,222,224.));V=np.array((255,130,150.));Y=np.array((70,170,255.))
def vivid(c,low=.66,sat=1.3,moon=.14):
  c=G(c,3);v=c.max(2,keepdims=True)+1e-3;h=c/v;m=h.mean(2,keepdims=True);h=np.clip(m+(h-m)*sat,0,1);q=np.clip(v/255/.75,0,1);return np.clip(h*(1-moon)+M/255*moon,0,1)*(low+(1-low)*q)*255
def job(n):
  cv2.setNumThreads(2)
  if n.endswith('.jpg'):
    m=cv2.imread(C+n);h,w=m.shape[:2];s=1900/max(h,w);a=cv2.resize(m,None,fx=s,fy=s,interpolation=3);i,_=engrave(a,1.,lo=.09,hi=.80,gam=1.);i=i[...,None];o=K*i+vivid(a.astype('f4'))*(1-i);cv2.imwrite(O+n,cv2.resize(o.astype('u1'),(w,h),interpolation=cv2.INTER_CUBIC),[1,95])
  else:
    m=cv2.imread(C+n,-1);h,w=m.shape[:2];s=min(1,1800/w);a=cv2.resize(m,None,fx=s,fy=s,interpolation=3);i,k=engrave(a[...,:3],1.,lo=.05,hi=.62,gam=.8,alpha=a[...,3],grain=1.3);i=i[...,None];y=np.linspace(0,1,i.shape[0])[:,None,None];c=M*(1-y)+V*y
    if 'title' in n:f=G(a[...,:3],3);q=np.clip((f[...,2:]-f[...,:1]-40)/40,0,1);c=c*(1-q)+Y*q
    cv2.imwrite(O+n,cv2.resize(np.dstack([K*i+c*(1-i),k*255]).astype('u1'),(w,h),interpolation=cv2.INTER_CUBIC))
def labels():
  # rótulos en gótica sólida, con borde de tinta
  import base64,subprocess,os
  T=('A king stole','every bell','He missed one','Mother Gutter','Sir Dirge','Grandmother Ladle','King Hush','Wake them up');b=base64.b64encode(open('node_modules/@fontsource/unifrakturcook/files/unifrakturcook-latin-700-normal.woff2','rb').read()).decode();h=os.path.abspath(O+'lab');open(h+'.html','w').write(f'<style>@font-face{{font-family:U;src:url(data:font/woff2;base64,{b})}}body{{margin:0;background:#000;color:#fff;font:300px/440px U}}div{{height:440px;padding-left:60px;white-space:nowrap}}</style>'+''.join(f'<div>{t}</div>' for t in T))
  subprocess.run(['C:/Program Files/Google/Chrome/Application/chrome.exe','--headless=new','--hide-scrollbars','--window-size=2700,3520','--virtual-time-budget=2000','--user-data-dir='+os.environ['TEMP']+'/labc','--screenshot='+h+'.png','file:///'+h.replace(chr(92),'/')+'.html'],timeout=40,stderr=subprocess.DEVNULL);S=cv2.imread(h+'.png',0)
  for i in range(8):
    q=S[i*440:i*440+440];x=np.where(q.max(0)>40)[0];y=np.where(q.max(1)>40)[0];q=cv2.copyMakeBorder(q[y[0]:y[-1]+1,x[0]:x[-1]+1],40,40,40,40,cv2.BORDER_CONSTANT);out=cv2.GaussianBlur(cv2.dilate(q,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(33,33))),(0,0),1);a=q.astype('f4')[...,None]/255;y=np.linspace(0,1,len(q))[:,None,None];c=np.array((120,205,255.))*(1-y)+np.array((40,130,255.))*y if i in(2,6,7) else M*(1-y)+np.array((255,190,200.))*y;cv2.imwrite(O+f'n/{i}.png',np.dstack([K*(1-a)+c*a,out]).astype('u1'))
if __name__=='__main__' and sys.argv[1:]==['labels']:labels()
elif __name__=='__main__':
  with Pool(4) as p:p.map(job,['key1.jpg','poster-art.jpg','v_queen.jpg','v_dirge.jpg','v_ladle.jpg','p_queen.jpg','p_ladle.jpg','title.png'],1)
  labels()
