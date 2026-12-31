/*CAM{"pos":[0,3.6,15.5],"at":[0,3.3,0],"fov":34,"aspect":2.2222,"nav":[-13,-5,13,5],"near":3,"far":200,"ymin":-0.6,"sat":1.32}*/
#define MOON vec3(-.45,.62,-.38)
const float TMAX=170.,MSH=40.,NAVY=2.2; const int NL=6;
const vec3 MOONC=vec3(.55,.75,2.3)*1.25,RIM=vec3(.10,.09,.5);
vec3 AMB(vec3 n){return mix(vec3(.008,.006,.02),vec3(.045,.045,.23),n.y*.5+.5);}
vec4 LP(int i){return i==0?vec4(6.4,2.2,-6.4,10.):i==1?vec4(-9.7,2.6,-2.6,9.):i==2?vec4(-3.4,1.1,-7.6,8.):i==3?vec4(1.8,.7,4.9,5.):i==4?vec4(12.5,3.,-15.,18.):vec4(-12.,3.5,-20.,20.);}
vec3 LC(int i){return i<2?vec3(4.6,1.55,.28)*2.6:i==2?vec3(.5,.7,4.)*2.4:i==3?vec3(.5,.6,4.)*1.4:vec3(1.2,.8,4.4)*4.;}
float gnd(vec2 q){float pa=smoothstep(2.7,4.2,abs(q.y+.35*sin(q.x*.4)));return pa*(.28*n3(vec3(q*.6,3.))+.10)+.06*n3(vec3(q*.9,1.))+1.7*smoothstep(-7.,-24.,q.y)*n3(vec3(q*.14,7.))+.5*smoothstep(4.5,8.,q.y);}
// seta: c base, R sombrero, H alto, k inclinación
void shroom(inout vec2 a,vec3 p,vec3 c,float R,float H,float k,float id){vec3 q=p-c;if(length(q-vec3(0,H*.6,0))>H+R)return;q.x-=k*q.y*q.y/H;float r=length(q.xz),y=q.y;float an=atan(q.x,q.z);float st=(r-(R*.17+R*.13*exp(-y/H*5.)+R*.08*smoothstep(.6*H,H,y)+DET*.012*R*sin(an*22.+3.*n3(q*3.))));st=max(st,abs(y-H*.5)-H*.55);U(a,st*.7,6.2);
 vec3 s=q-vec3(0,H,0);float cp=sEll(s,vec3(R,R*.62,R));float sg=6.;float un=s.y+.10*R-.16*R*smoothstep(.6*R,R,r);cp=smax(cp,-(un),.10*R);if(cp<.3*R){vec3 u=normalize(s*vec3(1,1.4,1));vec3 g=u*4.4+id*5.;vec3 i=floor(g);float sp=9.;for(int z=0;z<=1;z++)for(int y2=0;y2<=1;y2++)for(int x=0;x<=1;x++){vec3 o=i+vec3(x,y2,z);vec2 h=h22(o.xy+o.z*13.7);sp=min(sp,length(g-o-vec3(h,h.x*.5+.2)*.4)-.18-.26*h.y);}cp-=.045*R*smoothstep(.12,-.08,sp);if(sp<.0&&un>.02*R)sg=6.8;cp+=DET*(.02*R*(fb(q*5./R)-.5)+.006*R*sin(an*60.)*step(un,.05*R));}U(a,cp*.7,sg);}
void tree(inout vec2 a,vec3 p,vec3 c,float s,float id){vec3 q=(p-c)/s;if(length(q.xz)>6.)return;float y=q.y;q.xz+=.5*vec2(sin(y*.55+id),cos(y*.45+id*2.))*smoothstep(0.,5.,y);float an=atan(q.x,q.z);float d=length(q.xz)-(.62+.9*exp(-y*1.4)*(1.+.45*sin(an*5.+id))+.10*sin(an*3.+y));
 for(int i=0;i<5;i++){float f=float(i);float g=f*2.4+id;vec3 b=vec3(cos(g),0,sin(g)*.6);vec3 o=vec3(0,3.6+f*.95,0);d=smin(d,sCap(q,o,o+b*1.7+vec3(0,.9,0),.30-.03*f,.17),.5);d=smin(d,sCap(q,o+b*1.7+vec3(0,.9,0),o+b*3.3+vec3(.3*sin(g*3.),.7+.9*sin(g*5.),0),.17,.05),.18);d=smin(d,sCap(q,o+b*3.3+vec3(.3*sin(g*3.),.7+.9*sin(g*5.),0),o+b*4.1+vec3(.6*sin(g*3.),-.3,0),.05,.012),.06);}
 if(d<.5)d+=DET*(.20*(.45-ridge(q*vec3(1.6,.35,1.6)))+.07*(.45-ridge(q*vec3(5.,1.2,5.))));U(a,d*s*.55,5);}
vec2 map(vec3 p){vec2 a=vec2(1e3,0);float h=gnd(p.xz);float pa=smoothstep(3.1,2.5,abs(p.z+.35*sin(p.x*.4)));float d=p.y-h;if(d<.5){if(pa>.01){vec2 c=cob(p.xz*vec2(1.75,2.2)+2.);d+=pa*(.10-.12*c.x*(.6+.5*c.y))-.02;}d-=DET*.05*(fb(p*4.)-.4);}U(a,d*.75,pa>.5?2.:1.);
 if(DET>0.&&p.z>-22.&&d<1.2){float g=smoothstep(2.6,3.4,abs(p.z+.35*sin(p.x*.4)));if(g>.02)U(a,grass(p,h-.03,.10,(.22+.35*n3(vec3(p.xz*.6,2.)))*g),4);
  // flores que brillan
  if(g>.2){vec2 q=p.xz/.62;vec2 i=floor(q);vec2 r=h22(i+3.);float ok=step(.42,n3(vec3(i*.35,2.)))*step(.35,r.y);vec3 c=vec3((i.x+.25+.5*r.x)*.62,h+.24+.34*r.y,(i.y+.25+.5*r.y)*.62);if(ok>0.){vec3 u=p-c;float an=atan(u.x,u.z);float fl=sEll(u,vec3(.06+.03*cos(an*5.),.04,.06+.03*cos(an*5.)));U(a,fl*.6,11);U(a,sCap(p,c-vec3(0,.4+r.y*.3,0),c,.012,.01),4);}}}
 shroom(a,p,vec3(-9.8,.1,-5.6),2.9,4.7,.10,1.);shroom(a,p,vec3(-5.6,.1,-7.8),1.7,2.7,-.12,2.);shroom(a,p,vec3(6.6,.1,-8.4),3.3,3.5,.05,3.);shroom(a,p,vec3(11.2,.1,-6.),1.9,5.6,-.10,4.);shroom(a,p,vec3(1.2,.3,-14.),4.2,7.6,.08,5.);shroom(a,p,vec3(-13.,.3,-17.),4.4,8.4,.05,6.);shroom(a,p,vec3(15.,.3,-22.),5.4,10.,-.06,7.);
 shroom(a,p,vec3(-10.6,.1,5.4),.75,.95,.1,8.);shroom(a,p,vec3(-9.5,.1,5.9),.45,.55,-.1,9.);shroom(a,p,vec3(9.4,.1,5.6),.9,.8,.1,10.);shroom(a,p,vec3(3.6,.1,-4.3),.5,.62,.1,11.);shroom(a,p,vec3(-2.3,.1,-4.6),.65,.9,-.15,12.);shroom(a,p,vec3(-1.4,.1,-4.9),.35,.45,.1,13.);
 // casa dentro de la seta grande: ventanas y puerta
 {vec3 q=p-vec3(6.6,.1,-8.4);float b=length(q.xz)-(1.75-.10*q.y);b=max(b,abs(q.y-1.4)-1.7);if(b<.6)b+=DET*(.07-.08*brick(vec2(atan(q.x,q.z)*1.7,q.y),vec2(.62,.34)));U(a,b*.7,3);vec3 w=q;w.xz=rot(-.15)*w.xz;float dr=max(sBox(w-vec3(-.25,.85,1.5),vec3(.42,.95,.35),.05),0.);U(a,dr,13);for(int i=0;i<2;i++){vec3 o=w-(i==0?vec3(.85,1.75,1.28):vec3(-1.12,1.95,1.05));float wd=sCyl(o.xzy,.30,.22);U(a,wd,7);U(a,min(sTor(o.xzy-vec3(0,.2,0),.31,.06),min(sBox(o-vec3(0,0,.2),vec3(.025,.3,.04),.01),sBox(o-vec3(0,0,.2),vec3(.3,.025,.04),.01))),13);}}
 tree(a,p,vec3(-3.,0,-11.),1.25,1.);tree(a,p,vec3(11.2,.2,-13.),1.5,4.2);tree(a,p,vec3(-15.5,.2,-9.),1.5,2.4);tree(a,p,vec3(14.2,-.3,2.6),1.15,5.5);
 for(int i=0;i<6;i++){float f=float(i);tree(a,p,vec3(-26.+f*11.,.4,-32.-9.*h11(f)),2.2,f*1.7);}
 // farol colgado de rama
 {vec3 q=p-vec3(-9.7,2.6,-3.1);float r=max(length(q.xz)-.17,abs(q.y)-.24);U(a,sEll(q,vec3(.11,.2,.11))*.8,7);U(a,min(sTor(q-vec3(0,.27,0),.17,.035),sTor(q+vec3(0,.27,0),.17,.04)),9);U(a,sCone(q-vec3(0,.28,0),.24,.24),9);U(a,length(q.xz)-.012+step(q.y,.4)*9.+step(2.4,q.y)*9.,9);}
 return a;}
Mat mater(vec3 p,vec3 n,float m){Mat M;M.e=vec3(0);M.r=.55;M.s=.35;float f=fb(p*3.),w=fb(p*.5+4.);
 if(m==1.){M.a=mix(vec3(.03,.05,.02),vec3(.07,.10,.035),f);M.s=.2;}
 else if(m==2.){vec2 c=cob(p.xz*vec2(1.75,2.2)+2.);M.a=mix(vec3(.12,.11,.16),vec3(.25,.20,.23),c.y)*(.3+.7*c.x)*(.6+.8*f);M.a=mix(M.a,vec3(.03,.11,.02),smoothstep(.55,.1,c.x)*.8);M.s=1.1*c.x;M.r=.3;}
 else if(m==3.){M.a=vec3(.20,.17,.19)*(.5+f);M.s=.5;M.r=.4;}
 else if(m==4.){float t=sat((p.y-gnd(p.xz))/.4);M.a=mix(vec3(.01,.03,.01),vec3(.05,.26,.06),t);M.s=.3;}
 else if(m==5.){M.a=mix(vec3(.05,.035,.04),vec3(.14,.09,.08),f);M.a=mix(M.a,vec3(.03,.12,.025),smoothstep(.0,.7,n.y+.5*w)*.6);M.s=.7;M.r=.35;}
 else if(m==6.){float sp=smoothstep(.0,.6,0.);M.a=vec3(.24,.035,.13)*(.6+.8*f);M.s=1.3;M.r=.22;if(n.y<-.1){M.a=vec3(.30,.22,.26);M.s=.3;}}
 else if(m>6.5&&m<7.){M.a=vec3(.62,.50,.50)*(.6+.7*f);M.s=1.1;M.r=.3;}
 else if(m>6.&&m<6.5){M.a=vec3(.28,.24,.25)*(.5+.9*f);M.s=.5;M.r=.4;}
 else if(m==7.){M.a=vec3(0);M.e=vec3(4.,1.45,.2)*(.5+f);}
 else if(m==9.){M.a=vec3(.12,.07,.03);M.s=1.2;M.r=.3;}
 else if(m==11.){float k=step(.5,h21(floor(p.xz/.62)));M.a=vec3(.1,.12,.5);M.e=mix(vec3(.05,.12,1.3),vec3(.42,.08,1.2),k)*(.3+1.4*f);}
 else M.a=vec3(.11,.06,.035)*(.6+.8*f);
 return M;}
float REFL(float m){return 0.;}
float CLS(float m){return m==7.?3.:0.;}
vec3 sky(vec3 rd){float e=rd.y;vec3 c=mix(vec3(.10,.10,.95),vec3(.02,.012,.22),smoothstep(-.02,.30,e));vec2 u=rd.xy/abs(rd.z);vec3 q=vec3(u*vec2(5.,6.),7.);float cl=smoothstep(.40,.66,fb(q+1.5*vec3(fb(q*1.2),fb(q+4.),0.)));c=mix(c,vec3(.02,.012,.10),cl*.8);vec2 g=u*150.,i=floor(g),r=h22(i);c+=vec3(.9,.8,1.6)*smoothstep(.14,.0,length(fract(g)-.2-.6*r))*step(.86,h21(i+7.))*(1.-cl);return c;}
vec3 haze(vec3 c,vec3 ro,vec3 rd,float t){float y=ro.y+rd.y*t;float f=1.-exp(-max(t-17.,0.)*.026);float lo=(1.-exp(-max(t-15.,0.)*.05))*exp(-max(y-.3,0.)*.32);c=mix(c,vec3(.055,.06,.55),sat(f*.8));return mix(c,vec3(.13,.16,1.1)*(.55+.9*fb(vec3(rd.xy*11.,t*.03))),lo*.6);}
