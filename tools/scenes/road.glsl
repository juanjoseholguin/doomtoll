/*CAM{"pos":[0,3.7,15.5],"at":[0,3.35,0],"fov":34,"aspect":2.2222,"nav":[-13,-4.5,13,4.5],"near":3,"far":420,"ymin":-0.6}*/
#define MOON vec3(-.35,.62,-.42)
const float TMAX=420.,MSH=60.,NAVY=2.6; const int NL=6;
const vec3 MOONC=vec3(.62,.95,2.3)*1.25,RIM=vec3(.05,.11,.42);
vec3 AMB(vec3 n){return mix(vec3(.006,.008,.03),vec3(.03,.06,.24),n.y*.5+.5);}
vec4 LP(int i){return i==0?vec4(-8.1,3.05,-2.75,11.):i==1?vec4(7.4,3.05,-2.75,11.):i==2?vec4(29.,9.,-46.,26.):i==3?vec4(17.,14.,-96.,40.):i==4?vec4(-7.,15.,-222.,60.):vec4(8.,19.,-216.,60.);}
vec3 LC(int i){return i<2?vec3(4.6,1.7,.35)*2.3:i<4?vec3(4.6,1.6,.3)*6.:vec3(4.,1.2,.25)*30.;}
const vec3 CA=vec3(2.,17.,-232.);
float rx(float z){return 23.*smoothstep(2.,-40.,z)-22.*smoothstep(-45.,-200.,z)+7.*sin((z+10.)*.045)*smoothstep(-20.,-70.,z);}
float ry(float z){return 17.*smoothstep(-4.,-215.,z);}
float gorge(vec3 p){float w=ridge(vec3(p.x*.013,p.y*.004,p.z*.013)+3.);float v=abs(p.x-10.+18.*sin(p.z*.017));float h=-26.+smoothstep(26.,120.,v)*78.*(.35+w)+smoothstep(-120.,-330.,p.z)*30.*w;h=mix(h,-34.,smoothstep(-4.,30.,p.z));
 vec2 c=p.xz-CA.xz;float k=length(c*vec2(1.,.8));float cr=CA.y+1.-pow(max(k-24.,0.),1.08)*(.75+.5*ridge(vec3(p.xz*.03,1.)));h=max(h,mix(cr,-60.,step(70.,k)));
 h+=(ridge(p*vec3(.06,.025,.06))-.4)*9.*smoothstep(0.,30.,v+20.)+DET*(ridge(p*vec3(.33,.12,.33))-.4)*1.7;return h;}
// torre con cornisa y capirote quebrado
float tower(vec3 p,float r,float h,float c){float d=sCyl(p-vec3(0,h*.5,0),r*(1.+.12*smoothstep(h*.4,0.,p.y)),h*.5);d=min(d,sCyl(p-vec3(0,h,0),r*1.25,r*.22));d=min(d,sCone(p-vec3(0,h+r*.2,0),r*1.18+r*.2*exp(-(p.y-h)/r*3.),c));return d;}
vec2 castle(vec3 p){vec2 a=vec2(1e3,0);if(length(p-vec3(0,18,0))>42.)return vec2(length(p-vec3(0,18,0))-38.,8);
 vec3 q=p;float sx=p.x>0.?1.:-1.;q.x=abs(p.x);
 // dos cuernos que se curvan hacia adentro y sostienen la campana
 float y=p.y;float bx=9.-3.4*smoothstep(12.,39.,y)*smoothstep(12.,39.,y)*1.6+1.2*sin(y*.12);float br=mix(3.8,1.05,smoothstep(0.,40.,y+(sx>0.?0.:4.)));vec3 h=vec3(q.x-bx,0,p.z);h.xz=abs(rot(.4)*h.xz);float horn=max(max(h.x,h.z)*.8+(h.x+h.z)*.2-br,abs(y-15.)-17.);U(a,horn*.8,8);
 for(int i=0;i<4;i++){float f=float(i);float yy=6.+f*7.;U(a,max(sBox(vec3(q.x-(9.-3.4*smoothstep(12.,39.,yy)*1.4*smoothstep(12.,39.,yy)+1.2*sin(yy*.12)),y-yy,p.z),vec3(mix(4.4,1.2,f/3.5)),.1),abs(y-yy)-.35),8);}
 U(a,sBox(p-vec3(0,25.2,0),vec3(7.2,.55,.9),.1),13);vec3 b=p-vec3(0,21.2,0);float prof=1.5+1.5*exp(-(b.y+3.)*1.1)+.2*sin(b.y*3.);float bell=max(length(b.xz)-prof*smoothstep(3.6,2.7,b.y),max(-b.y-2.7,b.y-3.4));U(a,bell*.6,9);
 // torres menores
 for(int i=0;i<9;i++){float f=float(i),r1=h11(f*3.1+1.),r2=h11(f*7.7+2.);float an=f/9.*6.283;vec3 o=vec3(cos(an)*(12.+5.*r1),-3.,sin(an)*(8.+3.*r2));U(a,tower(p-o,1.1+1.1*r2,7.+11.*r1,4.+5.*r2),8);}
 vec3 w=p;U(a,sBox(w-vec3(0,2.,0),vec3(13.,6.,7.),.2),8);U(a,sBox(vec3(p.x,p.y-8.,p.z)*vec3(1,1,1),vec3(6.6,5.,5.),.2),8);
 vec3 rf=p-vec3(0,13.,0);U(a,max(abs(rf.z)*.85+rf.y*.6-3.2,max(abs(rf.x)-6.8,-rf.y))*.8,10);
 float g=max(length(vec2(p.x,max(p.y-3.,0.)))-1.9,-(p.z-5.));if(a.x<.5)a.x=max(a.x,-g);return a;}
vec2 map(vec3 p){vec2 a=vec2(1e3,0);
 float g=gorge(p);U(a,(p.y-g)*.42,1);U(a,p.y+24.+.0*n3(p),12);
 if(p.z<-120.)
 {vec2 c=castle((p-CA)/1.5);U(a,c.x*1.5,c.y);}
 // calzada principal
 {vec3 q=p;float top=0.;float bz=abs(p.z+.3)-3.1;
  float gap=max(.9-abs(p.x-2.2+.5*sin(p.z*1.7)+.7*(n3(vec3(p.z*2.,p.y*2.,1.))-.5))+1.6,-1e3); // tramo roto
  float body=max(max(bz,abs(p.y+3.)-3.),0.);float dk=max(bz,p.y);dk=max(dk,-p.y-16.);
  float ax=mod(p.x+4.,13.)-6.5;float arch=max(length(vec2(ax,min(p.y+6.,0.)*0.+max(p.y+7.5,0.)))-5.,-1e3);dk=max(dk,-arch);dk=max(dk,gap);
  if(dk<.6){vec3 n=abs(p.z+.3)>3.?vec3(0,0,1):vec3(0,1,0);if(p.y>-.25){vec2 cb=cob(p.xz*vec2(2.1,2.5));dk+=.11-.12*cb.x*(.75+.4*cb.y)*(.4+.6*DET)+.05*(n3(vec3(p.xz*.8,0.))-.5);}else dk+=DET*(.09-.09*brick(vec2(p.x+p.z,p.y),vec2(.95,.42)))+DET*.05*fb(p*4.);}
  U(a,dk*.8,p.y>-.3?2.:3.);
  // parapeto del fondo y del frente, a pedazos
  for(int s=0;s<2;s++){float z=s==0?-3.05:2.75;float hh=(s==0?.95:.42)-.7*smoothstep(.45,.75,n3(vec3(p.x*.45+float(s)*9.,0.,2.)));float w=max(sBox(p-vec3(p.x,hh*.5-.1,z),vec3(1.,hh*.5+.12,.24),.05),gap);if(w<.4)w+=DET*(.07-.075*brick(vec2(p.x+float(s)*.4,p.y+.02),vec2(.85,.36))+.05*fb(p*5.));U(a,w*.8,3);}
 }
 // postes con farol
 for(int i=0;i<2;i++){float X=i==0?-8.1:7.4;vec3 q=p-vec3(X,0,-3.1);if(length(q.xz)<3.){float d=sBox(q-vec3(0,.7,0),vec3(.42,.85,.42),.05);d=min(d,sBox(q-vec3(0,1.6,0),vec3(.52,.09,.52),.04));d+=DET*(.05*fb(q*6.)-.02);U(a,d*.8,3);
  d=sCap(q,vec3(0,1.6,0),vec3(0,2.55,0),.07,.05);d=min(d,sTor((q-vec3(0,2.6,.0)),.2,.035));d=min(d,sTor(q-vec3(0,3.35,0),.14,.03));for(int k=0;k<4;k++){float an=float(k)*1.571+.78;vec3 c=vec3(cos(an),0,sin(an));d=min(d,sCap(q,vec3(0,2.6,0)+c*.2,vec3(0,3.35,0)+c*.14,.022,.022));}d=min(d,max(sCone(q-vec3(0,3.35,0),.26,.4),-1e3));U(a,d*.8,9);
  vec3 f=q-vec3(0,2.95,0);U(a,(sEll(f-vec3(.02*sin(f.y*9.),.02,0),vec3(.085,.22,.085)))*.7,7);}}
 // viaducto que sube al castillo
 if(p.z<-5.){float z=p.z,x=p.x-rx(z),y=ry(z);float dk=max(abs(x)-2.6,abs(p.y-y+30.)-30.);float az=mod(z+3.,15.)-7.5;float arch=length(vec2(az,max(p.y-y+8.5,0.)))-5.4;dk=max(dk,-arch);dk=min(dk,max(abs(abs(x)-2.5)-.22,abs(p.y-y-.3)-.7));if(dk<1.)dk+=DET*(.12-.12*brick(vec2(z,p.y),vec2(1.5,.7)));U(a,dk*.6,3);
  float pz=mod(z,17.)-8.5;vec3 q=vec3(abs(x)-2.5,p.y-y-1.,pz);U(a,(length(q-vec3(0,1.,0))-.24)*.6,7);U(a,sBox(q,vec3(.1,.8,.1),.02)*.6,3);}
 // primer plano: raíces y roca oscura que enmarcan
 {vec3 q=p-vec3(-11.8,-1.2,6.6);float r=sEll(q,vec3(3.2,2.3,2.))+DET*1.1*(ridge(p*.55)-.35)+.16*DET*(ridge(p*2.4)-.4);U(a,r*.5,1);
  q=p-vec3(12.2,-1.6,6.4);r=sEll(q,vec3(3.4,2.2,2.2))+DET*1.1*(ridge(p*.5+4.)-.35)+.16*DET*(ridge(p*2.2)-.4);U(a,r*.5,1);}
 // hierba en el borde
 if(DET>0.&&p.y<1.2&&p.y>-.4&&abs(p.z)<4.){float m=smoothstep(.5,.72,n3(vec3(p.xz*.7,8.)))*smoothstep(1.9,2.6,abs(p.z+.2));if(m>.02&&abs(p.x-2.2)>2.6)U(a,grass(p,-.06,.085,.42*m),4);}
 return a;}
Mat mater(vec3 p,vec3 n,float m){Mat M;M.e=vec3(0);M.r=.55;M.s=.35;float f=fb(p*3.),w=fb(p*.5+4.);
 if(m==1.){M.a=mix(vec3(.10,.10,.13),vec3(.17,.16,.18),f);float ms=smoothstep(.35,.8,n.y)*smoothstep(.35,.6,w+.12);M.a=mix(M.a,vec3(.045,.14,.035)*(.6+f),ms);M.s=.5*(1.-ms);M.r=.4;}
 else if(m==2.){vec2 c=cob(p.xz*vec2(2.1,2.5));M.a=mix(vec3(.13,.125,.15),vec3(.24,.21,.21),c.y)*(.35+.65*c.x)*(.6+.8*f);M.a=mix(M.a,vec3(.03,.10,.025),smoothstep(.6,.1,c.x)*smoothstep(.4,.6,w)*.8);M.s=1.1*c.x;M.r=.28+.3*c.y;}
 else if(m==3.){M.a=mix(vec3(.12,.12,.15),vec3(.25,.23,.23),h21(floor(vec2(p.x+p.z,p.y)*vec2(1.1,2.4))))*(.5+f);float ms=smoothstep(.45,.62,w)*smoothstep(-.2,.6,n.y+.4*f);M.a=mix(M.a,vec3(.04,.13,.03),ms);M.s=.55;M.r=.42;}
 else if(m==4.){float t=sat((p.y+.05)/.35);M.a=mix(vec3(.01,.035,.008),vec3(.07,.30,.05),t);M.s=.25;M.r=.6;}
 else if(m==7.){M.a=vec3(0);M.e=vec3(4.5,1.6,.2)*(.4+1.2*f);}
 else if(m==8.||m==10.){vec3 q=(p-CA)/1.5;M.a=vec3(.05,.055,.085)*(.6+f);M.s=.5;M.r=.4;if(m==10.)M.a*=.6;vec2 u=vec2(abs(n.x)>abs(n.z)?q.z:q.x,q.y);vec2 c=floor(u/vec2(1.1,1.9)),k=fract(u/vec2(1.1,1.9))-.5;float win=step(abs(k.x),.17)*step(abs(k.y),.24)*step(.80,h21(c+3.))*step(abs(n.y),.4)*step(q.y,30.);M.e=vec3(6.,1.9,.28)*win;}
 else if(m==9.){M.a=vec3(.16,.10,.05);M.s=1.2;M.r=.3;}
 else if(m==12.){M.a=vec3(.004,.01,.03);M.s=2.5;M.r=.1;}
 else M.a=vec3(.1,.07,.05);
 return M;}
float REFL(float m){return m==12.?1.6:0.;}
float CLS(float m){return m==12.?1.:m==7.?3.:0.;}
vec3 sky(vec3 rd){float e=rd.y;vec3 c=mix(vec3(.075,.13,.80),vec3(.008,.014,.17),smoothstep(-.02,.30,e));c+=vec3(.10,.10,.55)*exp(-max(e,0.)*16.);
 vec3 q=vec3(rd.xy/(.35+abs(rd.z))*vec2(4.,9.),1.);float cl=fb(q+1.6*vec3(fb(q*1.3),fb(q*1.1+4.),0.));cl=smoothstep(.47,.74,cl);float ed=smoothstep(.0,.5,cl)*(1.-smoothstep(.5,1.,cl));c=mix(c,vec3(.012,.018,.10),cl*.85);c+=vec3(.10,.18,.75)*ed*.9;
 vec2 g=rd.xy/abs(rd.z)*170.;vec2 i=floor(g);vec2 r=h22(i);float s=smoothstep(.13,.0,length(fract(g)-.2-.6*r))*step(.9,h21(i+7.));c+=vec3(.8,.9,1.6)*s*(1.-cl)*(.3+2.*r.x*r.x);
 // luna creciente entre los cuernos
 vec2 mp=(rd.xy/abs(rd.z)-vec2(.008,.196));float R=.078;float d=length(mp),d2=length(mp-vec2(-.030,.022));float mo=smoothstep(R,R-.0012,d)*smoothstep(R*.93-.001,R*.93+.002,d2);c+=vec3(2.2,2.7,3.6)*mo*(.7+.5*fb(vec3(mp*70.,2.)));c+=vec3(.10,.20,.9)*exp(-d*9.)*1.1;return c;}
vec3 haze(vec3 c,vec3 ro,vec3 rd,float t){float y=ro.y+rd.y*t;float f=1.-exp(-max(t-14.,0.)*.0032);float lo=exp(-max(y+16.,0.)*.09)*(1.-exp(-max(t-16.,0.)*.02));vec3 hc=mix(vec3(.022,.045,.28),vec3(.06,.13,.70),pow(max(dot(rd,normalize(vec3(.02,.06,-1.))),0.),24.));c=mix(c,hc,sat(f*.7));return mix(c,vec3(.05,.12,.62)*(.6+.8*fb(vec3(rd.xy*9.,t*.01))),sat(lo)*.75);}
