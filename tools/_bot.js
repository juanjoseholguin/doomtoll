g.st.scale=.3;g.st.W=0;g.st.resize(innerWidth,innerHeight);const log=[];let H=g.hero,nexted=null,deaths=0,minw=9;g.h.out=()=>{deaths++;g.mode='play';H.wax=6;H.st='idle';};let ended=0;const oe=g.h.end;g.h.end=()=>{ended=1;oe();};
const real=g.go.bind(g);await go(ST);g.go=(id)=>{nexted=id;g.busy=1;return Promise.resolve();};const I=g.in;let T=0;const t0=performance.now();
while(T<170&&!nexted&&!ended&&performance.now()-t0<42000){T+=1/30;I.x=I.z=0;I.guard=false;let tgt=null;
 if(H.st!=='fall'){const f=g.near(99);const S=g.id;let goal=null;
 if(S==='shore'&&!g.flag.rang)goal={x:5.4,z:-1.6,r:1.6,face:1};else if(S==='wood'&&!g.flag.done&&(!f||Math.hypot(f.pos.x-H.pos.x,f.pos.z-H.pos.z)>3)){const s=g.stones.filter(s=>s.on<2.5)[0]||g.stones[0];goal={x:s.pos.x,z:s.pos.z,r:2.2};}
 else if(S==='road'&&!g.flag.x&&(!f||g.bridgeT>0)){if(g.bridgeT>4||(g.bridgeT>0&&H.pos.x>1))goal={x:8,z:0,r:.3};else goal={x:-3.6,z:-1.9,r:2.2};}
 else if(S==='kitchen'&&g.boss.st==='daze')goal={x:0,z:-2.9,r:2.6};
 else if(S==='kitchen'){const q=g.globs.find(q=>q.hot&&!q.back);if(q&&q.t>q.T-.32){I.hit=.2;}goal=f?{x:f.pos.x,z:f.pos.z,r:1.8}:{x:Math.sin(T*.7)*5,z:1.6,r:.4,no:1};}
 else if(S==='belfry'&&g.boss.st==='open')goal={x:0,z:-.6,r:1,hold:1};
 else if(S==='belfry'&&g.boss.st==='slam'&&g.boss.tm<.95&&g.boss.H[g.boss.k].aim){const A=g.boss.H[g.boss.k].aim;goal={x:A.x+(A.x>0?-3:3),z:1.5,r:.3,no:1};}
 else if(f)goal={x:f.pos.x,z:f.pos.z,r:1.9};else if(g.exit)goal={x:13,z:.6,r:.1};
 if(goal){const dx=goal.x-H.pos.x,dz=goal.z-H.pos.z,d=Math.hypot(dx,dz);if(d>goal.r){I.x=dx/d;I.z=dz/d;}else if(goal.hold){if(!I.held){I.held=true;I.t=g.t;}if(H.full)I.held=false;}else if(!goal.no&&H.st==='idle')I.hit=.15;}
 if(!(goal&&goal.hold))I.held=false;
 if(g.foes.some(f=>f.st==='wind'&&f.tm>.35&&Math.hypot(f.pos.x-H.pos.x,f.pos.z-H.pos.z)<3)&&H.st==='idle')I.guard=true;}
 g.tick(1/30);minw=Math.min(minw,H.wax);if(!isFinite(H.pos.x+H.pos.y)){log.push('NaN');break;}}
return JSON.stringify({ST,T:+T.toFixed(1),real:+((performance.now()-t0)/1000).toFixed(1),nexted,ended,deaths,minw,flag:g.flag,foes:g.foes.map(f=>[f.kind,f.hp,f.st,+f.pos.x.toFixed(1),+f.pos.z.toFixed(1)]),pos:H.pos.toArray().map(v=>+v.toFixed(1)),boss:g.boss&&[g.boss.st,g.boss.hp,g.boss.tolls,g.boss.hv],best:g.stat.best,log});
