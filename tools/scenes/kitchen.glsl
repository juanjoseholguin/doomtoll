/*CAM{"pos":[0,3.7,15.0],"at":[0,3.2,0],"fov":35,"aspect":2.2222,"nav":[-13,-5,13,5],"near":3,"far":60,"ymin":-0.4,"exp":1.15}*/
#define MOON vec3(-.10,.46,-.80)
const float TMAX=60.,MSH=26.,NAVY=2.0; const int NL=10;
const vec3 MOONC=vec3(.35,.7,3.2)*2.6,RIM=vec3(.03,.10,.16);
vec3 AMB(vec3 n){return mix(vec3(.008,.022,.012),vec3(.02,.035,.09),n.y*.5+.5);}
vec4 LP(int i){return i==0?vec4(0,3.1,-4.6,13.):i==1?vec4(-1.9,3.,-3.2,9.):i==2?vec4(0,.45,-2.6,6.):i==3?vec4(-8.7,4.75,-6.9,6.5):i==4?vec4(6.6,4.95,-6.9,6.5):i==5?vec4(10.4,2.5,-3.6,8.):i==6?vec4(-11.2,1.6,-3.4,7.):i==7?vec4(-5.2,3.05,-7.,5.):i==8?vec4(9.8,3.15,-7.,5.):vec4(1.9,3.,-3.2,9.);}
vec3 LC(int i){return i==0?vec3(.5,3.6,.18)*3.2:i==1||i==9?vec3(.45,3.2,.15)*1.6:i==2?vec3(5.,1.4,.2)*2.6:vec3(4.8,1.6,.3)*1.5;}
const vec3 CC=vec3(0,1.75,-4.7);
void candle(inout vec2 a,vec3 p,vec3 c,float H,float R){vec3 q=p-c;if(length(q-vec3(0,H*.5,0))>H+.8)return;float an=atan(q.x,q.z);float d=max(length(q.xz)-R-.35*R*exp(-q.y*9.)-.22*R*max(0.,sin(an*3.+c.x*5.))*smoothstep(.0,H,q.y),abs(q.y-H*.5)-H*.5)-.015;U(a,d*.7,11);U(a,(sEll(q-vec3(.02*sin(q.y*20.),H+R*1.2,0),vec3(R*.42,R*1.3,R*.42)))*.7,7);}
void jar(inout vec2 a,vec3 p,vec3 c,float id){vec3 q=p-c;float r=.13+.09*h11(id*3.),H=.16+.22*h11(id*7.);float d=sCyl(q-vec3(0,H,0),r,H)-.02;d=smin(d,sCyl(q-vec3(0,2.*H+.05,0),r*.55,.07),.06);U(a,d*.8,20.+floor(h11(id)*5.));U(a,sCyl(q-vec3(0,2.*H+.14,0),r*.5,.045),13);}
vec2 map(vec3 p){vec2 a=vec2(1e3,0);
 // piso de losas
 {float d=p.y;if(d<.3){vec2 u=p.xz;d+=.05-.055*brick(u,vec2(1.5,1.05))+DET*.05*(fb(p*3.)-.4);}U(a,d*.8,2);}
 // muro del fondo con nichos, ventana y arcos
 {float w=p.z+8.4;float bk=DET*(.10-.11*brick(p.xy,vec2(.95,.46)))+DET*.10*(fb(p*2.6)-.4);float win=max(abs(p.x)-1.05,max(length(vec2(p.x,max(p.y-5.5,0.)))-1.05,3.9-p.y));win=max(abs(p.x)-1.05,max(3.7-p.y,length(vec2((p.x),max(p.y-5.3,0.)))-1.05));float d=max(w+bk,-win);U(a,d*.7,3);
  if(abs(p.x)<1.3&&p.z<-7.9){float b=min(abs(p.x)-.05,min(abs(p.y-4.6)-.045,abs(p.y-5.5)-.045));U(a,max(b,abs(p.z+8.5)-.06),9);}
  for(int i=0;i<4;i++){float X=-12.6+float(i)*8.4+(i>1?.0:0.);vec3 q=p-vec3(X,0,-6.9);float c=sBox(q-vec3(0,2.6,0),vec3(.62,2.9,1.1),.08);c=min(c,sBox(q-vec3(0,5.4,0),vec3(.85,.25,1.35),.08));U(a,(c+bk*.6)*.7,3);}
  float ar=1e3;{float x=mod(p.x+12.6,8.4)-4.2;ar=max(max(abs(p.z+6.9)-1.,-(length(vec2(x,p.y-5.4))-3.65)),-(p.y-5.5));}U(a,(ar+bk*.5)*.7,3);
  float vt=8.9-p.y+.10*(p.z)*.0;U(a,(vt+DET*.2*(fb(p*1.5)-.4))*.8,3);U(a,(13.2-abs(p.x)+bk)*.7,3);U(a,max(abs(p.z+1.5)-.35,7.6-p.y)*.8,13);U(a,max(abs(p.x-4.)-.3,7.9-p.y)*.8,13);U(a,max(abs(p.x+4.)-.3,7.9-p.y)*.8,13);}
 // caldero
 {vec3 q=p-CC;if(length(q)<5.){float an=atan(q.x,q.z);vec3 s=q*vec3(1,1.18,1);float d=abs(length(s)-2.25)-.13;d=max(d,q.y-1.02);d=min(d,length(vec2(length(q.xz)-2.0,q.y-1.03))-.20);d-=DET*(.05*smoothstep(.12,.0,abs(fract(an*1.91)-.5)-.10)*smoothstep(.3,.1,abs(q.y-.4)));d+=DET*.05*(fb(q*2.6)-.4);for(int k=0;k<3;k++){float g=float(k)*2.094+.52;vec3 c=vec3(sin(g),0,cos(g));d=smin(d,sCap(q,c*1.35-vec3(0,1.1,0),c*1.9-vec3(0,1.95,0),.24,.13),.2);}for(int k=0;k<2;k++){vec3 o=q-vec3(k==0?-2.25:2.25,.35,.0);d=min(d,sTor(o.zxy,.42,.10));}
   // chorretes
   float dr=.55+.65*n3(vec3(an*3.2,1.,2.));float g=max(length(q.xz)-2.24-.05*n3(q*4.),max(q.y-1.16,(1.-q.y)-dr*smoothstep(.45,.75,n3(vec3(an*2.6,5.,0.)))*2.-.05));U(a,d*.7,9);U(a,max(g,-(length(q.xz)-1.95))*.55,12);
   float su=q.y-.86-.13*(fb(vec3(q.xz*1.3,1.))-.4)*2.-.10*smoothstep(.62,.8,n3(vec3(q.xz*2.4,6.)));U(a,max(max(su*.7,.5-q.y),length(q.xz)-2.),12);}
  vec3 f=p-vec3(0,.05,-4.7);if(length(f.xz)<2.4){for(int i=0;i<6;i++){float g=float(i)*1.05;vec3 c=vec3(sin(g),0,cos(g));U(a,(sCap(f,c*1.7+vec3(0,.12,0),c*.2+vec3(0,.38,0),.14,.11)+DET*.05*(fb(f*6.)-.4))*.8,13);}float fl=f.y-.75*n3(vec3(f.xz*2.3,1.))*smoothstep(1.7,.2,length(f.xz))-.0;U(a,max(fl,length(f.xz)-1.5)*.45,7);}}
 // estanterías con frascos
 for(int s=0;s<2;s++){float X=s==0?-9.:8.6;for(int j=0;j<3;j++){float Y=1.5+float(j)*1.32;vec3 q=p-vec3(X,Y,-7.6);if(abs(q.x)>3.6||abs(q.y-.5)>1.4)continue;U(a,(sBox(q,vec3(2.55,.07,.42),.02)+DET*.02*(fb(q*vec3(2.,9.,9.))-.4))*.8,13);float k=clamp(floor((q.x+2.4)/.52),0.,8.);float id=k+float(j)*11.+float(s)*41.;if(h11(id*1.7)>.13)jar(a,p,vec3(X-2.4+k*.52+.26,Y+.07,-7.55+.12*h11(id)),id);}}
 candle(a,p,vec3(-8.7,4.21,-7.2),.32,.10);candle(a,p,vec3(-8.35,4.21,-7.3),.2,.09);candle(a,p,vec3(6.6,4.21,-7.2),.42,.11);candle(a,p,vec3(-5.4,2.7,-7.6),.3,.1);
 U(a,sBox(p-vec3(-5.,2.6,-7.8),vec3(1.5,.1,.55),.03),3);candle(a,p,vec3(-4.5,2.7,-7.7),.18,.11);candle(a,p,vec3(9.8,2.89,-7.3),.0+.15,.09);
 // mesas laterales
 {vec3 q=p-vec3(10.6,0,-4.2);if(length(q)<5.){float d=sBox(q-vec3(0,1.6,0),vec3(1.7,.13,1.),.03);for(int k=0;k<4;k++)d=min(d,sBox(q-vec3(k<2?-1.4:1.4,.8,(k&1)==0?-.75:.75),vec3(.13,.8,.13),.03));U(a,(d+DET*.03*(fb(q*vec3(2,9,9))-.4))*.8,13);candle(a,p,vec3(10.4,1.72,-3.9),.55,.16);candle(a,p,vec3(10.9,1.72,-4.2),.3,.13);candle(a,p,vec3(11.5,1.72,-3.8),.42,.12);jar(a,p,vec3(9.5,1.72,-4.1),5.);jar(a,p,vec3(11.9,1.72,-4.4),61.);
  vec3 k=p-vec3(9.95,1.9,-3.6);float sk=sEll(k-vec3(0,.05,0),vec3(.2,.18,.22));sk=smin(sk,sBox(k-vec3(0,-.10,.1),vec3(.1,.08,.1),.03),.06);sk=max(sk,-(length(vec3(abs(k.x)-.08,k.y-.02,k.z-.2))-.062));U(a,sk*.8,14);}
  q=p-vec3(-11.2,0,-4.);if(length(q)<4.){float an=atan(q.x,q.z);float y=q.y-.75;float d=max(length(q.xz)-.72-.16*(1.-y*y*1.7),abs(y)-.75);d-=.03*step(abs(abs(y)-.42),.06);d+=DET*.03*smoothstep(.93,1.,cos(an*14.));U(a,d*.75,13);candle(a,p,vec3(-11.2,1.5,-3.8),.38,.15);candle(a,p,vec3(-10.85,1.5,-4.1),.2,.1);}}
 // ollas y cucharones colgados
 for(int i=0;i<9;i++){float f=float(i);float X=-9.5+f*2.35;float L=1.1+.9*h11(f*4.);vec3 q=p-vec3(X,7.7,-1.5);if(abs(q.x)>.9)continue;float d=length(q.xz)-.022;d=max(d,max(q.y,-q.y-L));vec3 o=q+vec3(0,L+.25,0);float k=h11(f*9.);if(k<.5){d=min(d,max(abs(length(o*vec3(1,1.3,1))-.36)-.03,o.y-.12));}else{o.y+=.3;d=min(d,sCap(o,vec3(0,.6,0),vec3(0,0,0),.03,.035));d=min(d,max(abs(length(o+vec3(0,.12,-.1))-.2)-.025,-o.z-.0+o.y));}U(a,d*.8,9);}
 // primer plano oscuro
 {vec3 q=p-vec3(-10.8,0,7.);float d=sCyl(q-vec3(0,.6,0),.8-.1*q.y,.7);U(a,(d+DET*.03*sin(atan(q.x,q.z)*22.))*.8,13);q=p-vec3(11.,-.2,6.9);U(a,(sEll(q,vec3(1.5,.95,.9))+DET*.12*(fb(q*3.)-.4))*.7,15);}
 return a;}
Mat mater(vec3 p,vec3 n,float m){Mat M;M.e=vec3(0);M.r=.5;M.s=.4;float f=fb(p*3.),w=fb(p*.6+4.);
 if(m==2.){float h=h21(floor(p.xz/vec2(1.5,1.05)));M.a=mix(vec3(.09,.11,.10),vec3(.18,.17,.16),h)*(.5+f);float pud=smoothstep(.52,.6,w);M.a*=mix(1.,.5,pud);M.s=.7+1.4*pud;M.r=mix(.4,.14,pud);}
 else if(m==3.){M.a=mix(vec3(.09,.11,.10),vec3(.19,.18,.16),h21(floor(p.xy/vec2(.95,.46))))*(.5+f);M.a=mix(M.a,vec3(.03,.11,.03),smoothstep(.5,.65,w)*.7);M.s=.6;M.r=.38;}
 else if(m==7.){M.a=vec3(0);M.e=vec3(4.5,1.4,.16)*(.4+1.2*f);}
 else if(m==9.){M.a=mix(vec3(.05,.05,.055),vec3(.13,.075,.04),smoothstep(.4,.6,w));M.s=1.6;M.r=.25;}
 else if(m==11.){M.a=vec3(.55,.45,.32);M.s=.5;M.r=.4;M.e=vec3(.5,.18,.03)*smoothstep(-.3,.6,f-.2);}
 else if(m==12.){float v=fb(p*vec3(1.6,1.,1.6)+2.*fb(p*1.1));float b=smoothstep(.40,.62,v);M.a=mix(vec3(.02,.12,.01),vec3(.3,.8,.05),b);M.e=mix(vec3(.02,.30,.01),vec3(.75,3.0,.10),b*b);M.s=3.;M.r=.12;}
 else if(m==13.){float g=fb(p*vec3(3.,14.,14.));M.a=mix(vec3(.05,.03,.02),vec3(.17,.09,.045),g);M.s=.45;M.r=.4;}
 else if(m==14.){M.a=vec3(.42,.37,.27)*(.5+f);M.s=.5;}
 else if(m==15.){M.a=vec3(.16,.11,.07)*(.5+f);M.s=.15;}
 else if(m>=20.){float k=m-20.;M.a=k<1.?vec3(.5,.07,.03):k<2.?vec3(.05,.16,.6):k<3.?vec3(.5,.36,.05):k<4.?vec3(.32,.05,.45):vec3(.06,.4,.12);M.a*=.35+.5*f;M.e=M.a*.12;M.s=3.;M.r=.12;}
 return M;}
float REFL(float m){return m==2.?.8:0.;}
float CLS(float m){return m==12.?4.:m==7.?3.:0.;}
vec3 sky(vec3 rd){vec2 u=rd.xy/max(abs(rd.z),.1);vec3 c=mix(vec3(.05,.12,1.5),vec3(.01,.02,.4),smoothstep(-.1,.5,rd.y));float cl=smoothstep(.45,.7,fb(vec3(u*9.,2.)));c=mix(c,vec3(.01,.02,.12),cl*.7);vec2 g=u*110.,i=floor(g),r=h22(i);return c+vec3(1.,1.2,2.)*smoothstep(.15,0.,length(fract(g)-.2-.6*r))*step(.85,h21(i));}
vec3 haze(vec3 c,vec3 ro,vec3 rd,float t){vec3 p=ro+rd*t;float v=exp(-pow(length((p.xy-vec2(0,4.6))*vec2(.26,.36)),2.));float f=smoothstep(14.,24.,t);c+=vec3(.03,.24,.015)*v*f*(.4+1.1*fb(vec3(p.xy*.8,3.)));return mix(c,vec3(.01,.045,.05),f*.22);}
