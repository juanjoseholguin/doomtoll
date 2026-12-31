// El truco: cada fondo se horneó una vez con su color, relieve y profundidad. Aquí solo se vuelve a iluminar, y los personajes 3D entran y salen de él.
import * as T from 'three';
export const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), v4 = () => new T.Vector4(0, -99, 0, 0);
export const ASPECT = 2.2222;
export const U = { time: { value: 0 }, lamp: { value: V(0, -99, 0) }, lampC: { value: new T.Color(0) }, lampR: { value: 9 }, dl: { value: [v4(), v4(), v4(), v4()] }, dc: { value: [V(), V(), V(), V()] }, rg: { value: [v4(), v4(), v4()] }, rc: { value: [V(), V(), V()] }, moon: { value: V(0, 1, 0) }, moonC: { value: V() }, amb: { value: V() }, fog: { value: V() }, sh: { value: null }, shM: { value: new T.Matrix4() }, foot: { value: Array.from({ length: 8 }, v4) }, dawn: { value: 0 } };
const LIT = `uniform float time,lampR,dawn;uniform vec3 lamp,lampC,moon,moonC,amb,fog;uniform vec4 dl[4],rg[3];uniform vec3 dc[4],rc[3];
vec3 pl(vec3 p,vec3 n,vec3 v,vec3 lp,vec3 lc,float R,vec3 al,float sp,float sh){vec3 l=lp-p;float d=length(l);if(d>R)return vec3(0);l/=d;float a=1.-d/R;a=a*a/(1.+d*d*.16);float z=max((dot(n,l)+.12)/1.12,0.);vec3 h=normalize(l+v);return lc*a*(al*z+sp*z*pow(max(dot(n,h),0.),sh)*(sh+8.)/40.);}
vec3 rings(vec3 p,vec3 n,vec3 al){vec3 c=vec3(0);for(int i=0;i<3;i++){if(rg[i].w<=0.)continue;vec3 q=p-rg[i].xyz;float d=length(q),R=rg[i].w,k=d-R;float b=exp(-k*k*5.)+.30*exp(min(k,0.)*.9)*step(k,0.)*.6;float f=.35+.65*max(dot(n,-q/max(d,.1)),0.);c+=rc[i]*b*f*(al+.05)/(1.+R*.035);}return c;}`;
const FS = 'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}';
const NOI = `float h3(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}float vn(vec3 p){vec3 i=floor(p),f=p-i;f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}`;
const GR = 'vec3 tm(vec3 c){c=pow(1.-exp(-max(c,0.)),vec3(.4545));float l=dot(c,vec3(.3,.5,.2));c=clamp(mix(vec3(l),c,1.28),0.,1.);c=mix(c,c*c*(3.-2.*c),.62);return max(c-.022,0.)/.978;}';

// ---------- personajes ----------
const VERT = `uniform mat4 B[18];attribute vec4 si,sw;attribute float mt;varying vec3 vP,vN,vO;varying float vM;varying float vZ;void main(){mat4 m=B[int(si.x)]*sw.x+B[int(si.y)]*sw.y+B[int(si.z)]*sw.z+B[int(si.w)]*sw.w;vec4 w=m*vec4(position,1.);vP=w.xyz;vN=mat3(m)*normal;vO=position;vM=mt;vec4 q=viewMatrix*w;vZ=-q.z;gl_Position=projectionMatrix*q;}`;
const FRAG = `precision highp float;varying vec3 vP,vN,vO;varying float vM;varying float vZ;uniform vec3 pal[13];uniform float glow,flash,gone,scl,wet;uniform vec3 fx;${LIT}${NOI}
float bmp(vec3 o,float m){float s=scl,r=0.;if(m<.5||m==11.)r=vn(o*26.*s)*.35+vn(o*70.*s)*.20+vn(o*170.*s)*.10;else if(m==1.||m==12.)r=vn(o*vec3(9.,2.,9.)*s)*1.3+vn(o*vec3(120.,120.,120.)*s)*.22;else if(m==2.)r=vn(o*34.*s)*.8+vn(o*95.*s)*.4;else if(m==3.||m==10.)r=vn(o*17.*s)*.55+vn(o*60.*s)*.30;else if(m==4.)r=vn(o*vec3(75.,9.,75.)*s)*1.6+vn(o*vec3(170.,22.,170.)*s)*.8;else if(m==9.)r=vn(o*22.*s)*.5;return r;}
void main(){float m=floor(vM+.5);if(gone>0.){float k=vn(vO*9.*scl)*.7+vn(vO*31.*scl)*.3;if(k<gone*1.1)discard;}
 vec3 n=normalize(vN);float b=bmp(vO,m);vec3 dx=dFdx(vP),dy=dFdy(vP);float hx=dFdx(b),hy=dFdy(b);vec3 r1=cross(dy,n),r2=cross(n,dx);float dt=dot(dx,r1);vec3 gr=sign(dt)*(hx*r1+hy*r2)*.011/scl;n=normalize(abs(dt)*n-gr);
 vec3 v=normalize(cameraPosition-vP);vec3 al=pal[int(m)];float sp=.35,sh=22.;float t=vn(vO*13.*scl);al*=.62+.7*t;
 if(m<.5||m==11.){sp=.55;sh=26.;al=mix(al,al*vec3(1.25,.72,.62),vn(vO*7.*scl)*.55);}else if(m==3.){sp=2.3;sh=46.;float p=smoothstep(.45,.75,vn(vO*8.*scl+4.)*.7+vn(vO*29.*scl)*.3);al=mix(al,vec3(.05,.19,.15),p*.55);sp*=1.-.6*p;}else if(m==10.){sp=1.5;sh=36.;}else if(m==4.){sp=.5;sh=14.;}else if(m==5.||m==6.||m==8.){sp=2.6;sh=110.;}else if(m==9.){sp=.9;sh=30.;}
 sp+=wet*1.1;
 vec3 L=normalize(moon);float nl=max(dot(n,L),0.);vec3 h=normalize(L+v);vec3 c=al*amb*(1.2+.9*n.y)+moonC*(al*nl+sp*nl*pow(max(dot(n,h),0.),sh)*(sh+8.)/40.*.6);
 float rim=pow(1.-max(dot(n,v),0.),3.);c+=normalize(moonC+.01)*rim*(.35+.4*max(n.y,0.))*(.35+sp*.25)*max(dot(n,normalize(vec3(L.x,.3,-abs(L.z)-.4))),0.)*2.2;
 {vec3 k=normalize(vec3(-.55,.75,.75));float kd=max(dot(n,k),0.);kd*=kd;vec3 kh=normalize(k+v);c+=mix(moonC,vec3(1.5,1.35,1.6),.45)*.42*(al*kd*1.25+sp*kd*pow(max(dot(n,kh),0.),sh)*(sh+8.)/40.*.32);}
 c+=pl(vP,n,v,lamp,lampC*.62,lampR,al,sp*.7,sh);if(m==3.||m==10.){float en=.5+.5*sin(n.y*5.+n.x*3.);c+=al*(moonC*.10+vec3(.22,.15,.08))*(en*en)*(1.3-.6*n.y);}for(int i=0;i<4;i++)if(dl[i].w>0.)c+=pl(vP,n,v,dl[i].xyz,dc[i],dl[i].w,al,sp,sh);c+=rings(vP,n,al*1.3);
 if(m==7.)c=al*(1.5+glow*6.);if(m==9.)c+=al*vec3(1.,.42,.1)*glow*(.35+.8*smoothstep(.1,.45,vO.y));
 c+=fx*flash*(.12+rim*2.2)+al*flash*.5;if(gone>0.){float k=vn(vO*9.*scl)*.7+vn(vO*31.*scl)*.3;c+=fx*6.*smoothstep(.10,.0,k-gone*1.1);}
 gl_FragColor=vec4(c,1.);}`;
const C = (h) => { const c = new T.Color(h); return V(c.r, c.g, c.b); };
export const PAL = {
  dagra: ['#a8673f', '#4a1420', '#4a2614', '#d08a34', '#d9d2c8', '#f2ead8', '#160c0a', '#000', '#e8dcc0', '#fff', '#667', '#8e1420', '#5a2a18'], wick: ['#fff', '#fff', '#fff', '#c84', '#fff', '#fffdf0', '#1a0a08', '#fc6', '#fff', '#ecc98a', '#444', '#c33', '#fff'],
  snuffer: ['#8f9aa8', '#23203c', '#1c1414', '#c98a34', '#444', '#fff', '#050409', '#7fe9ff', '#ccc', '#fff', '#555', '#333', '#3a3060'], muffler: ['#4f7a2c', '#5a3018', '#3c2416', '#b8822e', '#2a1a14', '#ffd84a', '#120804', '#000', '#eee', '#fff', '#555', '#a8443a', '#8c7a62'],
  ladle: ['#44801f', '#6a2030', '#442', '#b8822e', '#333', '#f7e07a', '#0c0a04', '#000', '#efe2b8', '#fff', '#667', '#8a1f34', '#a89a88'], hush: ['#8fa6e6', '#2c1a66', '#222', '#d6922f', '#2a2048', '#d8dcff', '#030208', '#ff3a1c', '#cfc8b4', '#fff', '#15151c', '#446', '#333'],
  toll: ['#000', '#000', '#4a2010', '#e09a3a', '#000', '#000', '#000', '#000', '#000', '#000', '#000', '#000', '#000'], stone: ['#000', '#000', '#000', '#d08a34', '#000', '#000', '#050508', '#000', '#000', '#000', '#5b5a70', '#000', '#000'], hook: ['#000', '#000', '#3c2416', '#c98a34', '#000', '#000', '#000', '#000', '#000', '#000', '#9aa0b0', '#000', '#000'],
};
PAL.spoon = PAL.hook; PAL.club = PAL.muffler; for (const k in PAL) PAL[k] = PAL[k].map((c) => C(c));
const cache = {};
export async function mesh(name) {
  return (cache[name] ??= (async () => { const r = await fetch(`m/${name}.bin`); if (!r.ok) throw Error(name); let b = await r.arrayBuffer(); const u = new Uint8Array(b); if (u[0] === 31 && u[1] === 139) b = await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
    const hl = new DataView(b).getUint32(0, true), h = JSON.parse(new TextDecoder().decode(new Uint8Array(b, 4, hl))); let o = 4 + hl; const cut = (A, n) => { const s = A.BYTES_PER_ELEMENT * n, a = new A(b.slice(o, o + s)); o += s; return a; }; const ix = cut(Uint32Array, h.i), P = cut(Int16Array, h.n * 3), N = cut(Int8Array, h.n * 3), si = cut(Uint8Array, h.n * 4), sw = cut(Uint8Array, h.n * 4), mt = cut(Uint8Array, h.n);
    const g = new T.BufferGeometry(); g.setIndex(new T.BufferAttribute(ix, 1)); g.setAttribute('position', new T.BufferAttribute(Float32Array.from(P, (v) => v / h.sc), 3)); g.setAttribute('normal', new T.BufferAttribute(N, 3, true)); g.setAttribute('si', new T.BufferAttribute(si, 4)); g.setAttribute('sw', new T.BufferAttribute(sw, 4, true)); g.setAttribute('mt', new T.BufferAttribute(mt, 1)); return { g, h, J: h.J.map((a) => V(...a)) }; })());
}
export const shadowMat = {};
export function body(m, name, scl = 1) {
  const B = Array.from({ length: 18 }, () => new T.Matrix4()), un = { ...U, B: { value: B }, pal: { value: PAL[name] }, glow: { value: 1 }, flash: { value: 0 }, gone: { value: 0 }, scl: { value: scl }, wet: { value: 0 }, fx: { value: V(.4, .8, 1.6) } };
  const mat = new T.ShaderMaterial({ vertexShader: VERT, fragmentShader: FRAG, uniforms: un }), o = new T.Mesh(m.g, mat); o.frustumCulled = false; o.userData.dep = new T.ShaderMaterial({ vertexShader: VERT, fragmentShader: 'void main(){gl_FragColor=vec4(1.);}', uniforms: { B: un.B }, side: T.DoubleSide }); o.B = B; o.u = un; return o;
}
// tablones de luz del puente
export function plankMat() { return new T.ShaderMaterial({ transparent: false, uniforms: { ...U, k: { value: 0 } }, vertexShader: 'attribute float id;varying vec3 vP;varying float vI,vZ;varying vec3 vL;void main(){vP=position;vI=id;vL=normal;vec4 q=viewMatrix*vec4(position,1.);vZ=-q.z;gl_Position=projectionMatrix*q;}', fragmentShader: `varying vec3 vP;varying float vI,vZ;varying vec3 vL;uniform float k,time;${NOI}void main(){float a=k*1.35-vI*.35;float n=vn(vP*4.+vec3(0,time*.6,0));if(a<n)discard;float e=smoothstep(.25,.0,a-n);vec3 c=mix(vec3(.9,.42,.08),vec3(1.6,1.0,.4),vn(vP*vec3(3.,9.,14.)))*(.35+.8*max(vL.y,0.)+.5*max(vL.z,0.));gl_FragColor=vec4(c*(.7+.3*sin(time*9.+vI*20.))+vec3(3.,1.5,.4)*e,1.);}` }); }

// ---------- escena horneada ----------
export class Stage {
  constructor(canvas) {
    const r = (this.r = new T.WebGLRenderer({ canvas, antialias: false, alpha: false, powerPreference: 'high-performance', stencil: false, depth: false })); r.autoClear = false; r.outputColorSpace = T.LinearSRGBColorSpace; r.shadowMap.enabled = false; T.ColorManagement.enabled = true;
    this.actors = new T.Scene(); this.fx = new T.Scene(); this.cam = new T.PerspectiveCamera(34, ASPECT, .5, 500); this.q = new T.Mesh(new T.PlaneGeometry(2, 2)); this.q.frustumCulled = false; this.qs = new T.Scene(); this.qs.add(this.q); this.qc = new T.Camera(); this.v = { x: .5, y: .5, z: 1 }; this.want = { x: .5, y: .5, z: 1 }; this.shake = 0; this.scale = 1; this.maxH = 720; this.tex = {}; this.blackout = 1; this.punch = 0;
    this.sun = new T.OrthographicCamera(-15, 15, 11, -9, 1, 70); this.shRT = new T.WebGLRenderTarget(1024, 1024, { depthTexture: new T.DepthTexture(1024, 1024) }); U.sh.value = this.shRT.depthTexture;
    const hf = { type: T.HalfFloatType, minFilter: T.LinearFilter, magFilter: T.LinearFilter, depthBuffer: false }; this.cRT = new T.WebGLRenderTarget(4, 4, { ...hf, minFilter: T.NearestFilter, magFilter: T.NearestFilter, depthBuffer: true, depthTexture: new T.DepthTexture(4, 4, T.UnsignedIntType) }); this.mRT = new T.WebGLRenderTarget(4, 4, hf); this.b1 = new T.WebGLRenderTarget(4, 4, hf); this.b2 = new T.WebGLRenderTarget(4, 4, hf);
    const S = (f, u) => new T.ShaderMaterial({ vertexShader: FS, fragmentShader: 'precision highp float;varying vec2 vUv;' + f, uniforms: u, depthTest: false, depthWrite: false });
    this.view = { value: new T.Vector4(0, 0, 1, 1) }; this.cu = { bg: { value: null }, bn: { value: null }, bd: { value: null }, bg2: { value: null }, ch: { value: this.cRT.texture }, cd: { value: this.cRT.depthTexture }, vw: this.view, CP: { value: V() }, F: { value: V() }, R: { value: V() }, Up: { value: V() }, tf: { value: new T.Vector2() }, nf: { value: new T.Vector2() }, cnf: { value: new T.Vector2(.5, 500) }, px: { value: new T.Vector2() }, kind: { value: 0 }, dc0: { value: V(0, -99, 0) }, dR: { value: 0 } };
    this.mC = S(`uniform sampler2D bg,bn,bd,bg2,ch,cd,sh;uniform vec4 vw;uniform vec3 CP,F,R,Up,dc0;uniform vec2 tf,nf,cnf,px;uniform float dR;uniform mat4 shM;uniform vec4 foot[8];${LIT}${NOI}${GR}
vec3 inv(vec3 c){return -log(1.-min(pow(c,vec3(2.2)),vec3(.985)));}
void main(){vec2 u=vw.xy+vUv*vw.zw;vec4 D=texture2D(bd,u);float dq=(D.x*255.*16.+floor(D.y*255./16.+.02));float cl=floor(D.z*255./40.+.5);float z=nf.x*pow(nf.y/nf.x,min(dq/4094.,1.));bool sky=dq>4094.5;
 vec2 s=u*2.-1.;vec3 rd=F+R*s.x*tf.x+Up*s.y*tf.y;vec3 p=CP+rd*(sky?9e3:z);vec2 w=vec2(0);
 if(cl==1.){float a=clamp(z*.03,.0,1.);w=vec2(sin(p.x*1.3+p.z*2.1+time*1.7)+sin(p.z*3.7-time*2.3),sin(p.z*2.6+time*1.3+sin(p.x*.8+time))*1.4)*px*mix(2.2,.9,a);}
 else if(cl==2.){float t=time*.045;w=(vec2(vn(vec3(s*3.,t)),vn(vec3(s*3.+9.,t)))-.5)*.022*smoothstep(.42,.75,u.y);}
 else if(cl==4.){w=(vec2(vn(vec3(p.xz*1.7,time*.6)),vn(vec3(p.xz*1.7+5.,time*.6)))-.5)*.022;}
 vec3 b=texture2D(bg,u+w).rgb;float turn=0.;vec3 c=inv(b);
 if(dR>0.){float d=sky?dR*.0+80.*(.4+.6*length(s-vec2(0,.2))):length(p-dc0);turn=smoothstep(dR,dR-3.,d);c=mix(c,inv(texture2D(bg2,u+w).rgb),turn);c+=vec3(3.,1.5,.5)*exp(-pow((d-dR)*.45,2.))*step(d,220.);}
 if(cl==3.){float f=.7+.55*vn(vec3(p.xy*1.5,time*7.))+.25*sin(time*11.+p.x);c*=f;}else if(cl==4.)c*=.8+.5*vn(vec3(p.xz*2.,time*1.2));else if(cl==1.)c*=1.+.5*(vn(vec3(p.xz*vec2(1.6,4.),time*1.4))-.5);
 if(!sky){vec4 nn=texture2D(bn,u);vec2 e=nn.xy*2.-1.;vec3 n=vec3(e,1.-abs(e.x)-abs(e.y));if(n.z<0.)n.xy=(1.-abs(n.yx))*vec2(n.x>=0.?1.:-1.,n.y>=0.?1.:-1.);n=normalize(n);vec3 v=normalize(CP-p);
  float lm=dot(c,vec3(.33));vec3 al=mix(vec3(.17,.155,.15),c/(lm+.05)*.16,.35)*(.55+.9*smoothstep(0.,.5,lm));float sp=.22;if(cl==1.)sp=1.2;
  // sombra de los personajes bajo la luna
  if(z<34.){vec4 q=shM*vec4(p+n*.05,1.);vec3 h=q.xyz*.5+.5;if(all(greaterThan(h,vec3(.002)))&&all(lessThan(h,vec3(.998)))){float o=0.;for(int i=0;i<5;i++){vec2 k=i==0?vec2(0):i==1?vec2(1.4,.5):i==2?vec2(-.5,1.4):i==3?vec2(-1.4,-.5):vec2(.5,-1.4);o+=step(texture2D(sh,h.xy+k/1024.).x,h.z-.0025);}c*=1.-.15*o*max(dot(n,normalize(moon)),.25)*(1.-dawn*.3);}
   for(int i=0;i<8;i++){vec3 q2=p-foot[i].xyz;c*=1.-.62*exp(-dot(q2.xz,q2.xz)/(foot[i].w*foot[i].w+.001))*smoothstep(.7,.0,abs(q2.y))*step(.001,foot[i].w);}}
  c+=pl(p,n,v,lamp,lampC,lampR,al,sp,16.);for(int i=0;i<4;i++)if(dl[i].w>0.)c+=pl(p,n,v,dl[i].xyz,dc[i],dl[i].w,al,sp,16.);c+=rings(p,n,al*1.6);
 }
 vec4 k=texture2D(ch,vUv);if(k.a>.5){float d=texture2D(cd,vUv).x;float cz=cnf.x*cnf.y/(cnf.y-d*(cnf.y-cnf.x));if(cz<z){c=inv(tm(mix(k.rgb,fog,clamp((cz-15.)*.018,0.,.5))));}}
 gl_FragColor=vec4(c,1.);}`, { ...U, ...this.cu });
    // los fondos ya traen su curva: se invierte para sumar luz y se repone al final solo donde hace falta
    this.mB = S('uniform sampler2D t;uniform vec2 d;uniform float th;void main(){vec3 c=vec3(0);for(int i=-4;i<=4;i++){float w=exp(-float(i*i)*.11);vec3 k=texture2D(t,vUv+d*float(i)).rgb;c+=(th>0.?min(max(k-th,0.),vec3(4.)):k)*w;}gl_FragColor=vec4(c/4.9,1.);}', { t: { value: null }, d: { value: new T.Vector2() }, th: { value: 0 } });
    this.mF = S(`uniform sampler2D t,b;uniform vec2 px;uniform float time,k,pz,sil,hurt;${NOI}float g(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){vec2 u=vUv,s=u-.5;u=.5+s*(1.-pz);float ca=.0009+.004*hurt;vec3 c=vec3(texture2D(t,u+s*ca).r,texture2D(t,u).g,texture2D(t,u-s*ca).b);vec3 h=texture2D(b,u).rgb;c+=h*vec3(1.05,.62,.62)*.55;
 c=pow(1.-exp(-max(c,0.)),vec3(.4545));float l=dot(c,vec3(.3,.5,.2));c=mix(c,vec3(l)*vec3(.62,.72,1.),sil*.85);vec2 q=floor(vUv/px);float n=g(q+fract(time*7.13)*311.);c+=(n-.5)*(.055+.05*(1.-l))*(1.-.4*l);c*=1.-dot(s,s)*.75;c=mix(c,c*vec3(1.2,.35,.3),hurt*smoothstep(.1,.6,length(s)));
 float d=fract(dot(floor(gl_FragCoord.xy),vec2(.7548,.5698)));c=floor(c*63.+d)/63.;gl_FragColor=vec4(c*k,1.);}`, { t: { value: this.mRT.texture }, b: { value: this.b2.texture }, px: { value: new T.Vector2() }, time: U.time, k: { value: 0 }, pz: { value: 0 }, sil: { value: 0 }, hurt: { value: 0 } });
  }
  async load(name, dawn) {
    if (!this.tex[name]) { const L = new T.TextureLoader(), one = (f, near) => L.loadAsync(`s/${f}.webp`).then((t) => { t.colorSpace = T.NoColorSpace; t.generateMipmaps = false; t.minFilter = t.magFilter = near ? T.NearestFilter : T.LinearFilter; t.wrapS = t.wrapT = T.ClampToEdgeWrapping; return t; }); const [c, n, d, j, nav, w] = await Promise.all([one(name), one(name + '-n'), one(name + '-d', 1), fetch(`s/${name}.json`).then((r) => r.json()), fetch(`s/${name}.nav`).then((r) => r.arrayBuffer()), dawn ? one(name + '-dawn') : null]); this.tex[name] = { c, n, d, j, nav: new Uint8Array(nav), w }; }
    return this.tex[name];
  }
  async set(name, dawn) {
    const s = await this.load(name, dawn), j = s.j, u = this.cu; this.s = s; u.bg.value = s.c; u.bn.value = s.n; u.bd.value = s.d; u.bg2.value = s.w || s.c; u.dR.value = 0; const f = V(...j.at).sub(V(...j.pos)).normalize(), r = f.clone().cross(V(0, 1, 0)).normalize(), up = r.clone().cross(f), t = Math.tan(j.fov * Math.PI / 360);
    u.CP.value.set(...j.pos); u.F.value.copy(f); u.R.value.copy(r); u.Up.value.copy(up); u.tf.value.set(t * j.aspect, t); u.nf.value.set(j.near, j.far); this.cam.fov = j.fov; this.cam.aspect = j.aspect; this.cam.position.set(...j.pos); this.cam.lookAt(...j.at); this.cam.updateMatrixWorld(); for (const k in this.tex) if (this.tex[k] !== s) { const o = this.tex[k];[o.c, o.n, o.d, o.w].forEach((x) => x?.dispose()); }
  }
  // zona caminable
  nav(x, z) { const [a, b, c, d] = this.s.j.nav, i = Math.round((x - a) / (c - a) * 255), k = Math.round((z - b) / (d - b) * 255); if (i < 0 || k < 0 || i > 255 || k > 255) return { y: 0, ok: false }; const o = (k * 256 + i) * 2, n = this.s.nav; return { y: n[o] / 20 - 6, ok: n[o + 1] > 0 }; }
  resize(w, h) {
    const H = Math.min(h, this.maxH) * this.scale | 0, W = Math.round(w / h * H); if (W === this.W && H === this.H && w === this.cw) return; this.cw = w; this.W = W; this.H = H; this.ar = w / h; this.r.setSize(w, h, false); this.r.setPixelRatio(1); this.r.setSize(Math.min(w, Math.round(W * 1.5)), Math.min(h, Math.round(H * 1.5)), false); this.cRT.setSize(W, H); this.mRT.setSize(W, H); this.b1.setSize(W >> 2, H >> 2); this.b2.setSize(W >> 2, H >> 2); this.cu.px.value.set(1 / W, 1 / H); this.mF.uniforms.px.value.set(1 / W, 1 / H);
  }
  quad(m, rt) { this.q.material = m; this.r.setRenderTarget(rt); this.r.render(this.qs, this.qc); }
  render(dt) {
    const r = this.r, v = this.v, w = this.want, k = 1 - Math.exp(-dt * 2.6); v.x += (w.x - v.x) * k; v.y += (w.y - v.y) * k; v.z += (w.z - v.z) * (1 - Math.exp(-dt * 1.6)); let h = v.z, wd = this.ar / ASPECT * h; if (wd > 1) { h /= wd; wd = 1; } this.shake *= Math.exp(-dt * 7); const t = U.time.value, sx = this.still ? 0 : (Math.sin(t * 61) + Math.sin(t * 43)) * this.shake * .004 + Math.sin(t * .37) * .0012, sy = this.still ? 0 : (Math.sin(t * 53) + Math.cos(t * 71)) * this.shake * .005 + Math.sin(t * .29) * .0012, x = Math.min(1 - wd, Math.max(0, v.x - wd / 2 + sx * (wd < .995))), y = Math.min(1 - h, Math.max(0, v.y - h / 2 + sy)); this.view.value.set(x, y, wd, h); this.vis = [x, wd];
    const F = 4096; this.cam.setViewOffset(F * ASPECT, F, x * F * ASPECT, (1 - y - h) * F, wd * F * ASPECT, h * F); this.cam.updateProjectionMatrix();
    const L = U.moon.value, s = this.sun; s.position.copy(L).normalize().multiplyScalar(32); s.position.y = Math.max(s.position.y, 9); s.lookAt(0, 0, 0); s.updateMatrixWorld(); s.updateProjectionMatrix(); U.shM.value.multiplyMatrices(s.projectionMatrix, s.matrixWorldInverse);
    const sw = []; this.actors.traverse((o) => { if (o.isMesh) { sw.push([o, o.material, o.visible]); if (o.userData.dep) o.material = o.userData.dep; else o.visible = false; } }); r.setRenderTarget(this.shRT); r.clear(); r.render(this.actors, s); for (const [o, m, vi] of sw) { o.material = m; o.visible = vi; }
    r.setClearColor(0, 0); r.setRenderTarget(this.cRT); r.clear(); r.render(this.actors, this.cam); this.quad(this.mC, this.mRT); r.setRenderTarget(this.mRT); r.render(this.fx, this.cam);
    const b = this.mB.uniforms; b.t.value = this.mRT.texture; b.th.value = .55; b.d.value.set(3.2 / this.W, 0); this.quad(this.mB, this.b1); b.th.value = 0; b.t.value = this.b1.texture; b.d.value.set(0, 6.5 / this.H); this.quad(this.mB, this.b2); b.t.value = this.b2.texture; b.d.value.set(9 / this.W, 0); this.quad(this.mB, this.b1); b.t.value = this.b1.texture; b.d.value.set(0, 9 / this.H); this.quad(this.mB, this.b2);
    this.punch *= Math.exp(-dt * 6); const f = this.mF.uniforms; f.pz.value = this.still ? 0 : this.punch * .03; f.k.value += (this.blackout - f.k.value) * (1 - Math.exp(-dt * 5)); this.quad(this.mF, null);
  }
  // punto del mundo a pantalla (0..1)
  screen(p) { const q = p.clone().project(this.cam); return [q.x * .5 + .5, .5 - q.y * .5]; }
}
// ---------- partículas y llamas ----------
export class Sparks {
  constructor(st, N = 700) {
    this.N = N; this.i = 0; const g = new T.InstancedBufferGeometry(); g.setAttribute('position', new T.BufferAttribute(new Float32Array([-1, -1, 0, 1, -1, 0, 1, 1, 0, -1, 1, 0]), 3)); g.setIndex([0, 1, 2, 0, 2, 3]); this.a = new T.InstancedBufferAttribute(new Float32Array(N * 4), 4); this.b = new T.InstancedBufferAttribute(new Float32Array(N * 4), 4); this.c = new T.InstancedBufferAttribute(new Float32Array(N * 4), 4); g.setAttribute('a', this.a); g.setAttribute('b', this.b); g.setAttribute('c', this.c); g.instanceCount = N; this.P = Array.from({ length: N }, () => ({ l: 0 }));
    // b: rgb + tipo (0 chispa, 1 llama, 2 humo, 3 burbuja, 4 mancha en el piso, 5 aro en el piso); c: vida, estiramiento, semilla
    const m = new T.ShaderMaterial({ uniforms: { ...U, bd: st.cu.bd, cd: st.cu.cd, vw: st.view, nf: st.cu.nf, cnf: st.cu.cnf }, transparent: true, depthTest: false, depthWrite: false, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, vertexShader: `attribute vec4 a,b,c;varying vec2 q;varying vec4 vb,vc;varying vec4 vs;varying float vz;void main(){q=position.xy;vb=b;vc=c;vec4 w;if(b.w>3.5){w=viewMatrix*vec4(a.xyz+vec3(position.x*a.w,.03,position.y*a.w),1.);}else{w=viewMatrix*vec4(a.xyz,1.);w.xy+=position.xy*a.w*vec2(1.,c.y);}vz=-w.z;gl_Position=c.x<=0.?vec4(9.):projectionMatrix*w;vs=gl_Position;}`,
      fragmentShader: `precision highp float;varying vec2 q;varying vec4 vb,vc;varying vec4 vs;varying float vz;uniform sampler2D bd,cd;uniform vec4 vw;uniform vec2 nf,cnf;uniform float time;${NOI}void main(){vec2 s=vs.xy/vs.w*.5+.5;vec4 D=texture2D(bd,vw.xy+s*vw.zw);float dq=(D.x*255.*16.+floor(D.y*255./16.+.02));float z=nf.x*pow(nf.y/nf.x,min(dq/4094.,1.));float d=texture2D(cd,s).x;float cz=d>=1.?1e4:cnf.x*cnf.y/(cnf.y-d*(cnf.y-cnf.x));float t=vb.w;float bias=t>3.5?.35:.12;float f=smoothstep(-.02,.25,min(z,t>3.5?cz+.0:cz)-vz+bias);if(f<=0.)discard;float r=length(q),a=0.,al=0.;
 if(t<.5){a=exp(-r*r*5.)*vc.x;}else if(t<1.5){vec2 u=q;u.x+=(vn(vec3(u.y*1.6-time*3.2,vc.z,time*.8))-.5)*.7*(u.y+1.)*.5;float w=mix(.62,.05,smoothstep(-.7,1.,u.y));float b=smoothstep(w,w*.15,abs(u.x))*smoothstep(-1.,-.6,u.y)*smoothstep(1.,.2,u.y+.4*vn(vec3(u*2.,time*3.)));a=b*vc.x;gl_FragColor=vec4(mix(vb.rgb,vb.rgb*vec3(1.6,2.6,4.),smoothstep(.45,.95,b)*smoothstep(.4,-.6,u.y))*a*f,0.);return;}
 else if(t<2.5){float n=vn(vec3(q*1.7+vc.z,vc.x*2.));a=smoothstep(1.,.1,r+n*.5)*vc.x*.5;al=a*f*.55;}else if(t<3.5){a=(smoothstep(1.,.82,r)*(.25+.9*smoothstep(.55,.95,r))+exp(-dot(q-vec2(-.35,.4),q-vec2(-.35,.4))*26.)*1.5)*vc.x;al=.25*a*f;}else if(t<4.5){float n=vn(vec3(q*3.+vc.z,time*.7));a=smoothstep(1.,.75,r+n*.28)*vc.x*(.5+n);al=.6*a*f;}else{a=(exp(-pow((r-.86)*14.,2.))+.16*smoothstep(.9,.2,r)*step(vc.y,99.))*vc.x*(.75+.25*sin(time*14.));}
 gl_FragColor=vec4(vb.rgb*a*f,al);}` });
    this.m = new T.Mesh(g, m); this.m.frustumCulled = false; st.fx.add(this.m);
  }
  add(p, v, col, size, life, type = 0, o = {}) { const q = this.P[(this.i = (this.i + 1) % this.N)]; Object.assign(q, { p: p.clone(), v: v.clone(), c: col, s: size, l: life, L: life, t: type, g: o.g ?? (type === 0 ? 6 : 0), k: o.k || 0, st: o.st || 1, sd: Math.random() * 99, h: o.hold, gr: o.grow || 0, f: o.f }); return q; }
  burst(p, n, col, sp = 4, size = .05, life = .6, o = {}) { for (let i = 0; i < n; i++) this.add(p, V(Math.random() - .5, Math.random() * .9 - .15, Math.random() - .5).normalize().multiplyScalar(sp * (.3 + Math.random())), col, size * (.5 + Math.random()), life * (.5 + Math.random()), o.t || 0, o); }
  tick(dt) { const { a, b, c } = this; for (let i = 0; i < this.N; i++) { const q = this.P[i]; if (q.l > 0) { if (!q.h) q.l -= dt; q.v.y -= q.g * dt; q.v.multiplyScalar(Math.exp(-(q.k || 0) * dt)); q.p.addScaledVector(q.v, dt); q.s += q.gr * dt; if (q.f) q.p.copy(q.f()); const k = Math.max(0, Math.min(1, q.l / q.L)); a.array.set([q.p.x, q.p.y, q.p.z, q.s], i * 4); b.array.set([q.c[0], q.c[1], q.c[2], q.t], i * 4); c.array.set([q.h ? 1 : q.t > 3.5 ? Math.min(1, k * 4) * Math.min(1, (q.L - q.l) * 6 + .15) : k, q.st, q.sd, 0], i * 4); } else c.array[i * 4] = 0; } a.needsUpdate = b.needsUpdate = c.needsUpdate = true; }
  clear() { for (const q of this.P) q.l = 0; }
}
