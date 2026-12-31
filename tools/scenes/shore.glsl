/*CAM{"pos":[0,3.5,15.5],"at":[0,3.35,0],"fov":34,"aspect":2.2222,"nav":[-13,-5,13,5],"near":3,"far":420,"ymin":-0.18}*/
#define MOON vec3(.30,.50,-.62)
const float TMAX=420.,MSH=60.,NAVY=2.4; const int NL=2;
const vec3 MOONC=vec3(.45,.95,2.5)*1.35,RIM=vec3(.03,.13,.5);
vec3 AMB(vec3 n){return mix(vec3(.004,.007,.02),vec3(.02,.06,.24),n.y*.5+.5);}
vec4 LP(int i){return i==0?vec4(-9.2,1.5,-1.9,9.):vec4(9.6,3.2,-4.6,8.);}
vec3 LC(int i){return i==0?vec3(4.6,1.6,.3)*2.2:vec3(.3,1.3,2.2)*.9;}
float sand(vec2 q){float h=.55*smoothstep(-3.6,3.,q.y)-.30-.6*smoothstep(-3.,-12.,q.y);h+=.22*(n3(vec3(q*.32,1.))-.5)+.10*(n3(vec3(q*1.1,5.))-.5);h+=.55*smoothstep(4.,9.,q.y)*n3(vec3(q*.5,2.));return h;}
float bellp(float y){return 1.55+.95*exp(-(y+2.)*1.6)+.30*exp(-pow((y+1.55)*5.,2.))*.4-.25*smoothstep(.5,2.2,y);}
vec2 map(vec3 p){vec2 a=vec2(1e3,0);
 // arena con ondas y huellas de marea
 float h=sand(p.xz);if(p.y-h<.6&&DET>0.){float w=fb2(vec3(p.xz*1.2,3.));h+=.022*sin(p.z*17.+w*9.+p.x*2.)*smoothstep(3.6,.0,abs(p.z))+.05*(fb(vec3(p.xz*5.,2.))-.5)+.018*n3(vec3(p.xz*38.,1.));}U(a,(p.y-h)*.7,1);
 float wv=.05*sin(p.z*.55+2.*n3(vec3(p.xz*.12,1.)))*smoothstep(-4.,-14.,p.z);float wy=-.26+wv+.05*(fb(vec3(p.x*.45,p.z*1.1,2.))-.5)*smoothstep(-2.5,-9.,p.z)+DET*.012*(fb(vec3(p.x*2.6,p.z*6.,4.))-.5);U(a,(p.y-wy)*.8,12);
 // acantilado izquierdo que enmarca
 {vec3 q=p-vec3(-17.,0,-7.);float r=max(length(q.xz*vec2(1.,.75))-(5.6-2.6*smoothstep(0.,15.,p.y)+2.2*smoothstep(8.,17.,p.y)),-30.);if(r<4.){r+=2.2*(.45-ridge(p*vec3(.16,.09,.16)))+DET*(.75*(.45-ridge(p*vec3(.62,.35,.62)))+.18*(.45-ridge(p*2.4)));}U(a,r*.5,2);}
 // agujas en el mar
 if(p.z<-40.){for(int i=0;i<11;i++){float f=float(i),r1=h11(f*2.3+4.),r2=h11(f*5.1+8.);vec3 q=p-vec3(24.+f*7.2-20.*r2,-3.,-120.-70.*r1);float H=(16.+40.*r2)*(1.-.35*abs(f-5.)/5.);float R=(6.5+5.*r1)*(1.-pow(sat(q.y/H),.62));float d=length(q.xz)-R;if(d<9.)d+=(.5-ridge(q*vec3(.17,.05,.17)))*5.+DET*(.5-ridge(q*vec3(.6,.2,.6)))*1.5;U(a,max(d,q.y-H)*.5,2);}
  {vec3 q=p-vec3(-62.,-4.,-210.);float d=(q.y-26.*exp(-dot(q.xz*vec2(1.,1.4),q.xz)*.0011)*(.5+ridge(vec3(q.xz*.03,1.))))*.5;U(a,d,2);}}
 // rocas mojadas
 for(int i=0;i<12;i++){float f=float(i);vec2 r=h22(vec2(f,3.7));vec3 c=vec3(-12.+f*2.25+r.x,-.15,(mod(f,3.)<1.?5.4:-4.4)-1.4*r.y);float s=.35+.75*r.y;vec3 q=p-c;if(length(q)<s*2.5){float d=sEll(q,vec3(s*1.3,s*.7,s))+DET*(.35*(.45-ridge(p*1.1))+.10*(.45-ridge(p*4.)))*min(s*1.5,1.);U(a,d*.6,2);}}
 // la campana ahogada
 {vec3 q=p-vec3(6.2,.55,-5.2);if(length(q)<6.){q.xy=rot(.52)*q.xy;q.yz=rot(-.35)*q.yz;float r=length(q.xz),y=q.y;float pr=bellp(y);float d=max(r-pr,abs(y-.1)-2.1);d=smin(d,length(vec3(q.x,(y-2.1)*1.4,q.z))-1.28,.35);d=max(d,-max(r-pr+.24,-y-3.+4.6*step(9.,y)-0.+y*0.-0.));
   d=max(d,-(length(vec3(q.x,(y+2.2)*.6,q.z))-1.9));for(int k=0;k<3;k++){float yy=k==0?-1.35:k==1?-.95:1.45;d=min(d,length(vec2(r-bellp(yy)-.02,y-yy))-.065);}
   float an=atan(q.x,q.z);d-=DET*(.035*smoothstep(.1,.0,abs(sin(an*6.))-.35)*smoothstep(.75,.55,abs(y-.25)));d+=DET*(.05*(fb(q*3.)-.4)+.02*(ridge(q*6.)-.4));
   d=min(d,sTor((q-vec3(0,3.35,0)).xzy,.42,.15));U(a,d*.6,9);}}
 // cadena enorme medio enterrada
 for(int i=0;i<9;i++){float f=float(i);vec3 q=p-vec3(4.4-f*1.04,.16+.10*sin(f*2.1),-3.7+.75*sin(f*.7));if(length(q)<1.2){q.xz=rot(.25*sin(f)+.2)*q.xz;if(mod(f,2.)<1.)q.yz=q.zy;q.x-=clamp(q.x,-.3,.3);float d=length(vec2(length(q.xy)-.32,q.z))-.115+DET*.03*(fb(p*7.)-.4);U(a,d*.8,9);}}
 // brasero de la orilla
 {vec3 q=p-vec3(-9.2,0,-2.3);if(length(q.xz)<2.){float d=1e3;for(int k=0;k<3;k++){float an=float(k)*2.094+.5;vec3 c=vec3(cos(an),0,sin(an));d=min(d,sCap(q,c*.5-vec3(0,.2,0),c*.24+vec3(0,1.1,0),.05,.045));}d=min(d,max(abs(length(q-vec3(0,1.45,0))-.45)-.05,q.y-1.4));U(a,d*.8,9);U(a,sEll(q-vec3(.05*sin(q.y*7.),1.62,.04*cos(q.y*9.)),vec3(.24,.46,.22)*(.8+.4*n3(q*5.)))*.5,7);}}
 // hierba marina
 if(DET>0.&&p.y<1.6&&p.z>3.6){U(a,grass(p,sand(p.xz)-.04,.12,.75*smoothstep(.45,.65,n3(vec3(p.xz*.5,4.)))+.001),4);}
 return a;}
Mat mater(vec3 p,vec3 n,float m){Mat M;M.e=vec3(0);M.r=.55;M.s=.35;float f=fb(p*3.),w=fb(p*.5+4.);
 if(m==1.){float wet=smoothstep(.12,-.2,p.y);M.a=mix(vec3(.27,.17,.115),vec3(.09,.065,.07),wet)*(.6+.7*f);M.s=.12+1.6*wet;M.r=mix(.7,.18,wet);}
 else if(m==2.){M.a=mix(vec3(.07,.06,.075),vec3(.15,.12,.12),f);M.a=mix(M.a,vec3(.03,.10,.04),smoothstep(.5,.9,n.y)*smoothstep(.4,.6,w)*.8);M.s=1.;M.r=.3;}
 else if(m==4.){M.a=mix(vec3(.01,.03,.012),vec3(.09,.22,.06),sat(p.y*1.1));M.s=.25;M.r=.6;}
 else if(m==7.){M.a=vec3(0);M.e=vec3(4.5,1.5,.18)*(.4+1.2*f);}
 else if(m==9.){float v=smoothstep(.42,.62,fb(p*1.7+2.));M.a=mix(vec3(.24,.13,.045),vec3(.05,.20,.16),v)*(.5+f);M.s=1.5*(1.-.7*v);M.r=.3+.3*v;}
 else if(m==12.){float fo=smoothstep(.10,.0,abs(p.z+3.9+1.3*(n3(vec3(p.x*.35,2.,0.))-.5)*2.+.3*sin(p.x*1.7)))+smoothstep(.62,.75,fb(vec3(p.x*.9,p.z*2.2,7.)))*smoothstep(-14.,-4.,p.z)*.35;M.a=mix(vec3(.004,.02,.06),vec3(.5,.7,.9),sat(fo));M.s=5.;M.r=.12;}
 return M;}
float REFL(float m){return m==12.?.95:0.;}
float CLS(float m){return m==12.?1.:m==7.?3.:0.;}
vec3 sky(vec3 rd){float e=rd.y;vec3 c=mix(vec3(.03,.17,.85),vec3(.004,.012,.12),smoothstep(-.02,.26,e));vec2 u=rd.xy/abs(rd.z);
 vec3 q=vec3(u*vec2(3.6,7.5)/(1.+1.2*max(e,0.)),4.);float cl=fb(q+1.3*vec3(fb(q*1.4),fb(q*1.2+4.),0.));float d=length(u-vec2(.075,.185));float den=smoothstep(.42,.66,cl);float ed=den*(1.-smoothstep(.55,.8,cl));
 vec2 g=u*170.,i=floor(g),r=h22(i);c+=vec3(.6,.9,1.6)*smoothstep(.13,.0,length(fract(g)-.2-.6*r))*step(.93,h21(i+7.))*(1.-den);
 c=mix(c,vec3(.002,.006,.03),den*.93);c+=vec3(.08,.42,1.9)*ed*(.18+1.9*exp(-d*7.));
 float R=.047;float mo=smoothstep(R,R-.0014,d);float mar=fb(vec3(u*55.,9.));c=mix(c,vec3(1.7,2.7,4.2)*(.18+1.3*smoothstep(.25,.62,mar)),mo*(1.-.4*den));c+=vec3(.05,.24,1.1)*exp(-d*11.)*1.1;return c;}
vec3 haze(vec3 c,vec3 ro,vec3 rd,float t){float f=1.-exp(-max(t-18.,0.)*.0042);float y=ro.y+rd.y*t;vec3 hc=vec3(.012,.07,.40);c=mix(c,hc,sat(f*.62));return mix(c,vec3(.02,.11,.55),(1.-exp(-max(t-40.,0.)*.006))*exp(-max(y,0.)*.16)*.55);}
