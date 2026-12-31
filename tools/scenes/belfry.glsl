/*CAM{"pos":[0,4.0,16.5],"at":[0,4.35,0],"fov":38,"aspect":2.2222,"nav":[-13,-5,13,5],"near":3,"far":420,"ymin":-0.3}*/
#define MOON mix(vec3(-.52,.60,-.30),vec3(.10,.17,-.95),DAWN)
#define MOONC mix(vec3(.75,.6,2.5)*1.5,vec3(5.2,2.5,.85)*1.3,DAWN)
#define RIM mix(vec3(.14,.08,.55),vec3(.5,.22,.10),DAWN)
const float TMAX=420.,MSH=50.,NAVY=2.6; const int NL=4;
vec3 AMB(vec3 n){return mix(mix(vec3(.012,.006,.03),vec3(.06,.045,.26),n.y*.5+.5),mix(vec3(.05,.03,.05),vec3(.20,.20,.34),n.y*.5+.5),DAWN);}
vec4 LP(int i){return i==0?vec4(-8.6,2.9,-2.6,11.):i==1?vec4(8.6,2.9,-2.6,11.):i==2?vec4(-4.6,2.7,-6.6,9.):vec4(4.6,2.7,-6.6,9.);}
vec3 LC(int i){return vec3(4.7,1.5,.3)*2.4*(1.-.7*DAWN);}
float bprof(float y){return 1.72+1.35*exp(-(y+2.9)*1.25)+.10*exp(-pow((y+2.6)*6.,2.))-.32*smoothstep(1.2,3.,y);}
vec2 map(vec3 p){vec2 a=vec2(1e3,0);
 // plataforma circular
 {float r=length((p.xz-vec2(0,-1.5))*vec2(.62,1.));float d=max(r-8.4,p.y);d=max(d,-p.y-30.);if(d<.5){vec2 q=p.xz-vec2(0,-1.);float R=length(q),an=atan(q.x,q.y);float k=0.;if(R<4.6){k=min(abs(R-4.4),abs(R-3.4));k=min(k,abs(fract(an*2.546+.5*0.)-.5)*R*.39+step(R,3.4)*9.+step(4.4,R)*9.);k=min(k,abs(R-1.3));d+=.05*smoothstep(.07,.02,k);}else d+=.05-.055*brick(vec2(an*7.,R),vec2(1.4,1.15));if(p.y<-.2)d+=DET*(.12-.12*brick(vec2(an*8.,p.y),vec2(1.2,.55)));d+=DET*(.05*(fb(p*3.)-.4)+.03*(ridge(p*vec3(.7,.7,.7))-.35));}U(a,d*.75,2);}
 // baranda rota
 {float an=atan(p.x*.62,p.z+1.5);vec2 q=vec2(length(vec2(p.x*.62,p.z+1.5))-8.0,p.y);float br=smoothstep(.42,.6,n3(vec3(an*3.,1.,4.)));if(p.z<2.){float d=max(abs(q.x)-.22,abs(q.y-.95)-.12);float x=mod(an*9.,1.)-.5;d=min(d,max(length(vec2(x*.9,q.x))-.13-.05*sin(q.y*9.),abs(q.y-.45)-.5));d=min(d,max(abs(q.x)-.28,abs(q.y-.05)-.14));d+=.9*br*0.+max(0.,(q.y-1.05*(1.-br)))*.0;d=max(d,q.y-mix(1.1,.22,br));U(a,(d+DET*.04*(fb(p*5.)-.4))*.7,3);}}
 // los dos cuernos
 {vec3 q=p;float s=p.x>0.?1.:-1.;q.x=abs(p.x);float y=p.y;float bx=9.8-4.2*smoothstep(3.,17.,y)+.35*sin(y*.7);vec3 h=vec3(q.x-bx,0,p.z+6.2);float an=atan(h.x,h.z);float br=mix(1.75,.9,smoothstep(-1.,16.,y));float d=length(h.xz)-br-.13*cos(an*8.);d=max(d,abs(y-9.)-10.5);for(int i=0;i<3;i++){float Y=.5+float(i)*3.6;d=smin(d,max(length(h.xz)-br-.38,abs(y-Y)-.26),.15);}if(d<.6)d+=DET*(.10-.10*brick(vec2(an*br*1.2,y),vec2(1.,.55))+.12*(fb(p*2.)-.4)+.10*(ridge(p*.9)-.4));U(a,d*.65,3);}
 // viga y campana dormida
 {vec3 q=p-vec3(0,11.6,-6.2);float d=sBox(q,vec3(7.,.55,.62),.08)+DET*.08*(fb(p*vec3(1.,6.,6.))-.4);U(a,d*.75,13);for(int k=0;k<4;k++){float X=-2.1+float(k)*1.4;U(a,sBox(q-vec3(X,-.05,0),vec3(.13,.68,.75),.04),9);}
  q=p-vec3(0,7.3,-6.2);float r=length(q.xz),y=q.y,an=atan(q.x,q.z);float pr=bprof(y);float b=max(r-pr,-y-2.9);b=smax(b,y-3.05+.12*r*r*.6,.4);b=max(b,-max(r-pr+.22,y-2.3));if(b<.5){for(int k=0;k<4;k++){float yy=k==0?-2.3:k==1?-1.9:k==2?1.35:1.6;b=min(b,length(vec2(r-bprof(yy)-.01,y-yy))-.07);}float c=abs(fract(an*1.5915)-.5);b-=.045*smoothstep(.16,.10,abs(length(vec2(c*1.35,(y+.2)*.8))-.42))*smoothstep(1.2,1.,abs(y+.2));b-=.05*smoothstep(.2,.12,length(vec2(c*1.35,(y+.2)*.8)));b+=DET*(.035*(fb(q*3.)-.4)+.012*(ridge(q*7.)-.4));}U(a,b*.6,8);
  U(a,sTor((q-vec3(0,3.5,0)).xzy,.62,.2)*.8,9);}
 // braseros
 for(int i=0;i<4;i++){vec3 c=i==0?vec3(-8.6,0,-3.):i==1?vec3(8.6,0,-3.):i==2?vec3(-4.6,0,-7.1):vec3(4.6,0,-7.1);vec3 q=p-c;if(length(q.xz)>1.6||q.y>4.5)continue;float an=atan(q.x,q.z);float d=max(length(q.xz)-.16-.30*exp(-q.y*4.)-.16*smoothstep(1.4,1.9,q.y),abs(q.y-1.)-1.05);d=min(d,max(abs(length((q-vec3(0,2.35,0))*vec3(1,1.35,1))-.52)-.06,q.y-2.4));d-=DET*.02*cos(an*6.);U(a,d*.75,9);U(a,sEll(q-vec3(.07*sin(q.y*6.+c.x),2.65,.05*cos(q.y*8.)),vec3(.30,.60,.28)*(.75+.5*n3(q*4.+c)))*.5,7);}
 // montañas bajo las nubes
 if(p.z<-30.||abs(p.x)>30.){float d=(p.y+48.-92.*ridge(vec3(p.xz*.0085,2.))*smoothstep(20.,150.,length(p.xz)))*.4+DET*2.*(ridge(p*.07)-.4);U(a,d,1);}
 return a;}
Mat mater(vec3 p,vec3 n,float m){Mat M;M.e=vec3(0);M.r=.5;M.s=.4;float f=fb(p*3.),w=fb(p*.6+4.);
 if(m==1.){M.a=mix(vec3(.08,.07,.11),vec3(.16,.14,.18),f);M.s=.4;}
 else if(m==2.){M.a=mix(vec3(.12,.11,.16),vec3(.22,.19,.23),w)*(.5+f);float pud=smoothstep(.54,.62,w);M.s=.8+1.6*pud;M.r=mix(.36,.13,pud);M.a*=1.-.5*pud;}
 else if(m==3.){M.a=mix(vec3(.10,.09,.14),vec3(.22,.19,.23),f);M.a=mix(M.a,vec3(.03,.10,.04),smoothstep(.52,.66,w)*.6);M.s=.7;M.r=.36;}
 else if(m==7.){M.a=vec3(0);M.e=vec3(4.5,1.45,.18)*(.4+1.2*f);}
 else if(m==8.){float v=smoothstep(.50,.66,fb(p*1.2+2.));M.a=mix(vec3(.38,.20,.06),vec3(.06,.20,.17),v*.7)*(.5+f);M.s=2.2*(1.-.6*v);M.r=.24+.3*v;}
 else if(m==9.){M.a=vec3(.11,.075,.045);M.s=1.4;M.r=.28;}
 else M.a=vec3(.10,.06,.045)*(.6+.8*f);
 return M;}
float REFL(float m){return m==2.?.9:0.;}
float CLS(float m){return m==7.?3.:0.;}
vec3 sky(vec3 rd){float e=rd.y;vec2 u=rd.xy/max(abs(rd.z),.12);vec3 q=vec3(u*vec2(2.6,4.2),3.);vec3 wq=q+1.8*vec3(fb(q*1.3),fb(q*1.1+4.),0.);float cl=fb(wq);
 vec3 c=mix(vec3(.16,.09,1.1),vec3(.02,.01,.20),smoothstep(-.05,.45,e));c=mix(c,vec3(.02,.01,.08),smoothstep(.42,.6,cl));c+=vec3(.42,.20,1.7)*pow(1.-abs(2.*fb(wq*1.2+3.)-1.),9.)*.75;
 // el remolino que se traga el sol
 vec2 k=u-vec2(0,.20);float r=length(k),an=atan(k.y,k.x);float sw=.5+.5*sin(an*3.+log(r+.02)*7.+3.*cl);c+=vec3(.30,.16,1.4)*sw*exp(-r*4.)*.8;
 if(DAWN>0.){vec3 d=mix(vec3(3.6,1.35,.25),vec3(.16,.30,.95),smoothstep(-.06,.42,e));d=mix(d,vec3(2.6,.7,.35),smoothstep(.44,.60,cl)*(1.-smoothstep(.1,.6,e))*.8);d=mix(d,vec3(.9,.5,.65),smoothstep(.48,.66,cl)*.55);float s=length(u-vec2(.09,.115));d+=vec3(9.,5.,1.8)*smoothstep(.062,.058,s)+vec3(3.2,1.3,.3)*exp(-s*5.);c=mix(c,d,DAWN);}
 return c;}
vec3 haze(vec3 c,vec3 ro,vec3 rd,float t){float y=ro.y+rd.y*t;float f=1.-exp(-max(t-24.,0.)*.006);float lo=(1.-exp(-max(t-26.,0.)*.02))*exp(-max(y+14.,0.)*.07);vec3 a=mix(vec3(.05,.035,.34),vec3(1.1,.45,.22),DAWN),b=mix(vec3(.15,.12,.95),vec3(2.2,1.0,.45),DAWN);c=mix(c,a,sat(f*.8));return mix(c,b*(.5+.9*fb(vec3(rd.xy*8.,t*.006))),sat(lo)*.85);}
