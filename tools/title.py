# Letras de metal al aerógrafo: contorno de la fuente -> bisel por distancia -> cielo reflejado, grietas, remaches y costuras.
import sys,io,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
rng=np.random.default_rng(4)
def noise(h,w,s):n=cv2.resize(rng.random((int(h/s)+3,int(w/s)+3)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC);return n
def metal(mask,depth=46,bev=30):
  h,w=mask.shape;m=(mask>.5).astype('u1');d=cv2.distanceTransform(m,cv2.DIST_L2,5);k=np.clip(d/bev,0,1);H=np.sqrt(1-(1-k)**2)*bev
  H=cv2.GaussianBlur(H,(0,0),1.6);gx=cv2.Sobel(H,cv2.CV_32F,1,0,ksize=5)/128;gy=cv2.Sobel(H,cv2.CV_32F,0,1,ksize=5)/128
  gx+=(noise(h,w,30)-.5)*.045;gy+=(noise(h,w,30)-.5)*.045;n=np.dstack([-gx*1.35,-gy*1.35,np.ones_like(gx)]);n/=np.linalg.norm(n,axis=2,keepdims=True)
  yy=np.linspace(0,1,h)[:,None]*np.ones((1,w));flat=np.clip((d-bev*.8)/6,0,1)
  # reflejo: cielo hueso/azufre arriba, horizonte negro, suelo naranja/sangre
  t=np.clip(.5-n[...,1]*.62+(yy-.5)*.62*flat+(noise(h,w,90)-.5)*.05+np.sin(np.linspace(0,w/170,w))[None]*.018,0,1)
  X=[0,.16,.34,.47,.505,.53,.62,.78,.92,1];C=np.array([[60,18,8],[255,246,206],[250,206,92],[214,128,24],[20,6,4],[58,8,6],[150,26,10],[238,96,16],[255,212,110],[255,250,225]],'f4')
  c=np.dstack([np.interp(t,X,C[:,i]) for i in range(3)])
  s=np.clip(n@np.array([-.45,-.62,.64]),0,1)**26;c+=s[...,None]*np.array([255,240,200])*.95;c*=(.80+.36*noise(h,w,9)*.6+.2*noise(h,w,2.2))[...,None]
  cr=np.abs(noise(h,w,46)+.5*noise(h,w,17)-.75);cr=np.clip(1-cr/.012,0,1)*(noise(h,w,120)>.55);c=c*(1-.8*cr[...,None])
  ed=np.clip(1-d/3.2,0,1)[...,None];c=c*(1-ed)+np.array([255,238,190])*ed*.9+c*ed*.1
  # canto extruido
  a=np.zeros((h+depth*2,w+depth*2,4),'f4');P=np.pad(m,depth).astype('f4');ex=np.zeros(P.shape,'f4');sh=np.zeros(P.shape,'f4')
  for i in range(depth,0,-1):
    q=nd.shift(P,(i,0),order=0);ex=np.maximum(ex,q);sh=np.where(q>0,1-i/depth,sh)
  gx2=cv2.Sobel(cv2.GaussianBlur(P,(0,0),5),cv2.CV_32F,1,0,ksize=5);col=np.dstack([40+sh*120,6+sh*26,4+sh*8])*(1+np.clip(-gx2,-.6,1.2))[...,None]
  out=cv2.dilate(np.maximum(ex,P),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19)));gold=cv2.dilate(out,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
  a[...,:3]=np.array([196,112,30]);a[...,3]=cv2.GaussianBlur(gold,(0,0),1)*255
  def over(c2,al):a[...,:3]=a[...,:3]*(1-al[...,None])+c2*al[...,None]
  over(np.array([10,3,3],'f4'),cv2.GaussianBlur(out,(0,0),1));over(col,cv2.GaussianBlur(ex,(0,0),.8));fc=np.zeros(P.shape+(3,),'f4');fc[depth:-depth,depth:-depth]=c;over(fc,cv2.GaussianBlur(P,(0,0),.8));return np.clip(a,0,255).astype('u1')
import json
def text(n):return Image.open(n+'.png').convert('L'),json.load(open(n+'.json'))
def eye(d,cx,cy,r):
  # luna cosida dentro de la O
  d.ellipse([cx-r,cy-r,cx+r,cy+r],255)
if __name__=='__main__':
  im,pos=text('avances/v3/doom');d=ImageDraw.Draw(im);A=np.array(im);eyes=[]
  lab=lambda bb:(int((bb[0]+bb[2])/2),int((bb[1]+bb[3])/2),bb[2]-bb[0],bb[3]-bb[1])
  # astas que crecen: D y L finales bajan en punta, la T sube
  y0=int(min(p[1] for p in pos));y1=int(max(p[3] for p in pos))+1;H,W=A.shape;pad=230;B=Image.new('L',(W+2*pad,y1-y0+2*pad));B.paste(im.crop((0,y0,W,y1)),(pad,pad));d=ImageDraw.Draw(B)
  P=[(p[0]+pad,p[1]-y0+pad,p[2]+pad,p[3]-y0+pad) for p in pos];top=pad;bot=pad+y1-y0
  def horn(x,y,dx,dy,w):
    q=[];N=26
    for i in range(N+1):
      u=i/N;px=x+dx*u**1.7;py=y+dy*u;q.append((px,py,w*(1-u)**.9))
    d.polygon([(a-c,b2) for a,b2,c in q]+[(a+c,b2) for a,b2,c in q[::-1]],255)
  horn(P[0][0]+62,bot-60,-150,210,40);horn(P[0][0]+62,top+70,-140,-190,34);horn(P[7][2]-70,bot-50,170,215,40);horn((P[4][0]+P[4][2])//2,top+60,20,-230,34);horn((P[3][0]+P[3][2])//2,bot-120,0,250,34);horn(P[7][0]+70,top+80,130,-200,32);horn((P[4][0]+P[4][2])//2,bot-90,-16,270,34)
  for k in(1,2,5):
    x=(P[k][0]+P[k][2])/2;y=(P[k][1]+P[k][3])/2;w=(P[k][2]-P[k][0])*.27;h2=(P[k][3]-P[k][1])*.32;d.ellipse([x-w-92,y-h2-88,x+w+92,y+h2+88],255);d.ellipse([x-w,y-h2,x+w,y+h2],0)
  M=np.array(B).astype('f4')/255;O=metal(M);D=46
  img=Image.fromarray(O);dr=ImageDraw.Draw(img)
  # ojos cosidos en las dos primeras O, badajo en la tercera
  m=(M>.5);lbl,n=nd.label(~m)
  for k in(1,2,5):
    x,y=int((P[k][0]+P[k][2])/2),int((P[k][1]+P[k][3])/2);r=[]
    for dy in range(-160,161,20):
      for dx in range(-90,91,15):
        l=lbl[y+dy,x+dx]
        if l and l!=lbl[0,0]:r.append(int(l))
    l=max(set(r),key=lambda q:(lbl==q).sum());hole=(lbl==l);ys,xs=np.where(hole);cx,cy=xs.mean()+D,ys.mean()+D;hw,hh=(xs.max()-xs.min())/2,(ys.max()-ys.min())/2
    hv=np.zeros((O.shape[0],O.shape[1]),'u1');hv[D:-D,D:-D]=hole*255;dist=cv2.distanceTransform(hv,2,5);q=np.clip(dist/max(dist.max(),1),0,1)
    a=np.array(img).astype('f4')
    if k<5:
      yy,xx=np.mgrid[:a.shape[0],:a.shape[1]];lit=np.clip(.35+.75*np.sqrt(q)-(yy-cy)/hh*.30-(xx-cx)/hw*.18,0,1.25)*(.8+.4*noise(*hv.shape,14)*.8);c=np.dstack([236*lit,214*lit,158*lit]);al=(hv/255.)[...,None];a[...,:3]=a[...,:3]*(1-al)+c*al;a[...,3]=np.maximum(a[...,3],hv);img=Image.fromarray(np.clip(a,0,255).astype('u1'));dr=ImageDraw.Draw(img)
      pts=[(cx+u*hw*.94,cy+hh*.10+hh*.16*(1-u*u)) for u in np.linspace(-1,1,30)];dr.line(pts,(14,4,4,255),13,joint='curve')
      for u in np.linspace(-.78,.78,5):
        px=cx+u*hw;py=cy+hh*.10+hh*.16*(1-u*u);t=u*10;dr.line([(px-t*.6-3,py-30),(px+t+4,py+32)],(14,4,4,255),9)
      for u,L in((-.35,.62),(.3,.8)):
        px=cx+u*hw;dr.line([(px,cy+hh*.2),(px+4,cy+hh*L)],(14,4,4,235),8)
    else:
      dr.line([(cx,cy-hh),(cx,cy+hh*.25)],(150,60,14,255),20);dr.line([(cx-4,cy-hh),(cx-4,cy+hh*.25)],(255,214,120,255),6)
      R=hw*.62
      for i in range(40):
        t=i/39;rr=R*(1-t);o=t*R*.34;dr.ellipse([cx-rr-o,cy+hh*.42-rr-o,cx+rr-o,cy+hh*.42+rr-o],tuple(int(v) for v in(np.array([60,10,6])*(1-t)**1.2+np.array([255,226,140])*t**1.5+np.array([190,70,14])*4*t*(1-t)*.6).clip(0,255))+(255,))
  print([((lbl==0).sum(),n)]);img=img.crop(img.getbbox());img.save('avances/caso2/title.png');print(img.size)
  img.resize((1400,round(1400*img.height/img.width)),3).save('public/title.webp',quality=88)
  bg=Image.new('RGB',(1300,round(1100*img.height/img.width)+80),(24,8,6));t=img.resize((1100,round(1100*img.height/img.width)),3);bg.paste(t,(100,40),t);bg.save('avances/v3/title.jpg')
