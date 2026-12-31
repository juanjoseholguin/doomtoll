#version 300 es
precision highp float; precision highp sampler3D;
uniform sampler3D N; uniform vec2 RES; uniform vec2 JIT; uniform vec3 CP, CT; uniform float FOV; uniform int NAVM; uniform vec4 NAVB; uniform float DAWN;
layout(location=0) out vec4 oC; layout(location=1) out vec4 oN; 
#define sat(x) clamp(x,0.,1.)
const float PI=3.14159265;
float DET=1.; // 0 = sin detalle fino
float h11(float p){p=fract(p*.1031);p*=p+33.33;p*=p+p;return fract(p);}
float h21(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
vec2 h22(vec2 p){vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));q+=dot(q,q.yzx+33.33);return fract((q.xx+q.yz)*q.zy);}
float n3(vec3 p){vec3 i=floor(p),f=p-i;f=f*f*(3.-2.*f);return textureLod(N,(i+f+.5)/64.,0.).x;}
float fb(vec3 p){float a=.5,s=0.;for(int i=0;i<4;i++){s+=a*n3(p);p=p*2.03+7.1;a*=.5;}return s;}
float fb2(vec3 p){return .65*n3(p)+.35*n3(p*2.1+3.);}
float ridge(vec3 p){float a=.5,s=0.;for(int i=0;i<5;i++){float n=1.-abs(2.*n3(p)-1.);s+=a*n*n;p=p*2.07+3.7;a*=.5;}return s;}
float smin(float a,float b,float k){float h=max(k-abs(a-b),0.)/k;return min(a,b)-h*h*k*.25;}
float smax(float a,float b,float k){return -smin(-a,-b,k);}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
void U(inout vec2 a,float d,float m){if(d<a.x)a=vec2(d,m);}
void U(inout vec2 a,float d,int m){U(a,d,float(m));}
float sBox(vec3 p,vec3 b,float r){vec3 q=abs(p)-b+r;return length(max(q,0.))+min(max(q.x,max(q.y,q.z)),0.)-r;}
float sCap(vec3 p,vec3 a,vec3 b,float ra,float rb){vec3 q=p-a,d=b-a;float h=sat(dot(q,d)/dot(d,d));return length(q-d*h)-mix(ra,rb,h);}
float sCyl(vec3 p,float r,float h){vec2 d=abs(vec2(length(p.xz),p.y))-vec2(r,h);return min(max(d.x,d.y),0.)+length(max(d,0.));}
float sCone(vec3 p,float r,float h){vec2 q=vec2(length(p.xz),p.y);vec2 n=normalize(vec2(h,r));return max(dot(q-vec2(0.,h),n),-q.y);} // base en y=0
float sTor(vec3 p,float R,float r){return length(vec2(length(p.xz)-R,p.y))-r;}
float sEll(vec3 p,vec3 r){float k=length(p/r),q=length(p/(r*r));return k*(k-1.)/max(q,1e-5);}
// piedra de cantera: junta hundida y cara irregular
float brick(vec2 u,vec2 s){u/=s;u.x+=.5*mod(floor(u.y),2.)+.21*h11(floor(u.y));vec2 f=fract(u),c=floor(u);vec2 e=min(f,1.-f)*s;float d=min(e.x,e.y);return smoothstep(.0,.05*max(s.x,s.y)*.6,d)*(.65+.35*h21(c));}
// adoquín redondeado: devuelve altura 0..1
vec2 cob(vec2 p){vec2 i=floor(p),f=p-i;float a=9.,b=9.;float id=0.;for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 g=vec2(x,y),o=h22(i+g)*.62+.19;float d=length(g+o-f);if(d<a){b=a;a=d;id=h21(i+g);}else b=min(b,d);}return vec2(smoothstep(.0,.34,b-a),id);}
// hierba: briznas en celda
float grass(vec3 p,float y,float c,float h){float d=1e3;for(int k=0;k<2;k++){vec2 q=p.xz/c+float(k)*vec2(.5,.37);vec2 i=floor(q),f=q-i-.5;vec2 r=h22(i+float(k)*17.);f-=(r-.5)*.5;float H=h*(.45+.9*r.x)*(.6+.8*n3(vec3(p.xz*.9,3.)));float t=sat((p.y-y)/H);vec2 b=(vec2(cos(r.y*6.28),sin(r.y*6.28))*.55+vec2(.3,.1))*t*t*H/c;float w=.16*(1.-t);d=min(d,max((length(f-b)-w)*c,p.y-y-H));}return d*.55;}
struct Mat{vec3 a;float r,s;vec3 e;};
