uniform sampler2D tO,tD,tT,tN,tS,tA; uniform int LI,HOP; uniform float SD;
#define TF(s) texelFetch(s,ivec2(gl_FragCoord.xy),0)
#ifdef P_RAY
void main(){vec2 fc=gl_FragCoord.xy+OFF;if(HOP==0){vec3 f=normalize(CT-CP),r=normalize(cross(f,vec3(0,1,0))),u=cross(r,f);vec2 q=(fc+JIT-.5*RES)/RES.y*2.*tan(FOV*.5);oC=vec4(CP,1.);oN=vec4(normalize(r*q.x+u*q.y+f),dot(normalize(r*q.x+u*q.y+f),f));}
 else{vec4 o=TF(tO),d=TF(tD),t=TF(tT),n=TF(tN);if(t.x<0.||REFL(t.y)<=0.){oC=vec4(0);oN=vec4(0,1,0,0);return;}vec3 rr=reflect(d.xyz,n.xyz);rr.y=abs(rr.y);oC=vec4(o.xyz+d.xyz*t.x+n.xyz*.03,REFL(t.y)*(.04+.96*pow(1.-max(dot(n.xyz,-d.xyz),0.),5.)));oN=vec4(rr,1.);}}
#endif
#ifdef P_MARCH
void main(){vec4 o=TF(tO);vec3 d=TF(tD).xyz;oC=vec4(-1.);oN=vec4(0);if(o.w<=0.)return;float t=.05;for(int i=0;i<380;i++){vec2 h=map(o.xyz+d*t);if(h.x<.00025*t+.0004){oC=vec4(t,h.y,0,1);return;}t+=max(h.x*.8,.0004*t);if(t>TMAX)break;}}
#endif
#ifdef P_NRM
void main(){vec4 T=TF(tT);oN=vec4(0);oC=vec4(0);if(T.x<0.)return;vec3 p=TF(tO).xyz+TF(tD).xyz*T.x;float e=max(.0008,T.x*.0006);vec3 n=vec3(0);for(int i=0;i<4;i++){vec3 k=.5773*(2.*vec3(float(((i+3)>>1)&1),float((i>>1)&1),float(i&1))-1.);n+=k*map(p+k*e).x;}oC=vec4(normalize(n),0.);}
#endif
#ifdef P_AO
void main(){vec4 T=TF(tT);oN=vec4(0);oC=vec4(1);if(T.x<0.)return;vec3 p=TF(tO).xyz+TF(tD).xyz*T.x,n=TF(tN).xyz;float o=0.,s=1.;for(int i=0;i<6;i++){float h=.02+.029*float(i*i)+.05*float(i);o+=(h-map(p+n*h).x)*s;s*=.72;}oC=vec4(sat(1.-1.35*o));}
#endif
#ifdef P_SHAD
void main(){vec4 T=TF(tT);oN=vec4(0);oC=vec4(0);if(T.x<0.)return;vec3 n=TF(tN).xyz,p=TF(tO).xyz+TF(tD).xyz*T.x+n*.015,l;float tm=MSH,k=22.;if(LI<0)l=normalize(MOON);else{vec4 q=LP(LI);l=q.xyz-p;tm=length(l);if(tm>q.w)return;l/=tm;tm-=.35;k=14.;}if(dot(n,l)<=0.)return;float r=1.,t=.03;for(int i=0;i<100;i++){float h=map(p+l*t).x;r=min(r,k*h/t);t+=clamp(h*.8,.015+t*.012,4.);if(r<.004||t>tm)break;}oC=vec4(sat(r));}
#endif
#ifdef P_LIT
void main(){vec4 T=TF(tT);oN=vec4(0);oC=vec4(0,0,0,1);if(T.x<0.)return;float s=TF(tS).x;if(s<=0.)return;vec3 rd=TF(tD).xyz,n=TF(tN).xyz,p=TF(tO).xyz+rd*T.x,v=-rd,l;Mat M=mater(p,n,T.y);vec3 c;float a=1.;if(LI<0){l=normalize(MOON);c=MOONC;}else{vec4 q=LP(LI);l=q.xyz-p;float d=length(l);l/=d;a=max(1.-d/q.w,0.);a=a*a/(1.+d*d*.35);c=LC(LI);}float z=max(dot(n,l),0.);vec3 h=normalize(l+v);float sh=mix(150.,8.,M.r);oC=vec4(c*a*s*z*(M.a+M.s*pow(max(dot(n,h),0.),sh)*(sh+8.)/40.),1.);}
#endif
#ifdef P_END
void main(){vec4 T=TF(tT),o=TF(tO);vec3 rd=TF(tD).xyz;oN=vec4(0);if(o.w<=0.){oC=vec4(0);return;}vec3 c;if(T.x<0.){c=sky(rd);oN=vec4(1e4,2,0,0);}else{vec3 n=TF(tN).xyz,p=o.xyz+rd*T.x;Mat M=mater(p,n,T.y);float A=TF(tA).x;A*=A;c=TF(tS).xyz+M.a*AMB(n)*A+RIM*pow(1.-max(dot(n,-rd),0.),3.)*A*(.25+M.s)*max(n.y*.5+.5,0.)+M.e;c=haze(c,o.xyz,rd,T.x);oN=vec4(T.x*TF(tD).w,CLS(T.y),0,0);}oC=vec4(min(c*(HOP==0?1.:o.w),4.),1.);}
#endif
#ifdef P_NAV
void main(){vec2 u=(gl_FragCoord.xy+OFF)/RES;vec3 p=vec3(mix(NAVB.x,NAVB.z,u.x),NAVY,mix(NAVB.y,NAVB.w,u.y));DET=0.;float t=0.,m=-1.,y=-99.;vec2 b=vec2(0);vec2 g=vec2(0);oN=vec4(0);
 for(int i=0;i<150;i++){vec3 q=p;if(m<0.)q.y-=t;else if(i==145){q.y=y+.9;}else if(i==146)q.y=y+1.5;else if(i==147){q.y=y+.15;}else continue;vec2 h=map(q);if(m<0.){if(h.x<.002){m=h.y;y=p.y-t;}else{t+=h.x*.8;if(t>20.)break;}}else if(i==145)b.x=h.x;else if(i==146)b.y=h.x+.1;else g.x=h.x;}
 oC=vec4(y,m<0.?0.:min(b.x,b.y),1.,m);}
#endif
