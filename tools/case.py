# Arma el caso: una sola pieza de 1400 px de ancho que se corta en láminas. python tools/case.py
import re,base64
C='c/';P='p/'
font=''.join(f"@font-face{{font-family:G;font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open(f'node_modules/@fontsource/grenze/files/grenze-latin-{w}-normal.woff2','rb').read()).decode()})}}" for w in(500,700))
ui=open('src/ui.js',encoding='utf8').read();I=dict(re.findall(r"(\w+): '(<[^']+)'",ui))
ic=lambda k,c='':f'<svg class="ic {c}" viewBox="0 0 24 24">{I[k]}</svg>'
im=lambda n,l,t,w,z=1,x='':f'<img src="{C}{n}.png" style="left:{l}px;top:{t}px;width:{w}px;z-index:{z};{x}">'
def plate(n,t,h,mt=0,mb=0,x='',pos='50% 50%'):
  return f'<div class="pl" style="top:{t}px;height:{h}px;background:url({P}{n}.jpg) {pos}/cover;-webkit-mask:linear-gradient(transparent,#000 {mt}px,#000 calc(100% - {mb}px),transparent);{x}"></div>'
# cadena continua que baja por todo el caso y termina en la campana
S=[]
def sec(h,b,c=''):S.append((h,b,c))
glow=lambda x,y,r,c,o=.8:f'<div class="gl" style="left:{x-r}px;top:{y-r}px;width:{2*r}px;height:{2*r}px;background:radial-gradient(closest-side,{c},transparent);opacity:{o}"></div>'
# 1 afiche
sec(2000,plate('sky',0,1500,0,700,'','60% 30%')+glow(700,760,720,'#ff4fae',.55)+glow(700,980,620,'#ff9a2a',.6)+glow(250,900,420,'#22d3ee',.35)+glow(1180,900,420,'#7c3aed',.6)
 +'<div class="rays"></div>'
 +im('hush',10,70,1380,1,'-webkit-mask:linear-gradient(#000 62%,transparent 96%)')
 +im('queen',830,600,560,2,'rotate:-8deg;filter:brightness(1.15)')+im('ladle',60,760,470,2,'-webkit-mask:linear-gradient(#000 70%,transparent 96%)')
 +im('dirge',985,850,380,3)+im('snuffer',300,900,190,3)+im('needler',925,960,205,3,'filter:brightness(1.5)')
 +im('tallow',20,1130,330,4)+im('pall',1040,1130,330,4)+im('muffler',905,1290,270,5)+im('moth',150,560,330,2,'rotate:12deg')
 +glow(700,1250,380,'#ffb347',.55)+im('dagra',380,850,640,6)
 +'<div class="smk" style="top:1480px;height:520px"></div><img class="logo" src="logo.svg" style="left:160px;top:1430px;width:1080px;z-index:8"><p class="tag" style="top:1838px">Every hit rings. Every ring lights the dark.</p><p class="cred" style="top:1896px">A first-person dark fantasy game for the browser. By Juan José Holguín</p>')
# 2 historia
sec(1180,plate('shore',0,1180,260,260,'','50% 50%')+'<div class="scr" style="top:180px;height:800px"></div>'+'<div class="tx" style="z-index:4;left:90px;top:300px;width:600px"><h2>The king could not stand the noise of mornings</h2><p>So he stole the tongue out of every bell in the world. No bells, no dawn. It has been night for a hundred years.</p><p>He missed one. Dagra swings it as a mace. In her other hand stands Wick, a candle who will not stop talking.</p></div>'+glow(1090,980,420,'#ff9a2a',.6)+im('wick',890,690,410,6,'rotate:4deg')+im('moth',985,-95,400,9,'rotate:-14deg'))
# 3 manos
btn=lambda x,y,k,a,b,d:f'<div class="cal" style="left:{x}px;top:{y}px">{ic(k)}<div><b>{a}</b><i>{b}</i><p>{d}</p></div></div>'
sec(1560,plate('../../v2/hi/fight',200,860,200,160,'','50% 40%')+'<div class="tx" style="left:90px;top:40px;width:760px;z-index:5"><h2>You hold the only light in the kingdom</h2></div>'
 +'<div class="tx" style="left:90px;top:1000px;width:1220px;z-index:5"><p class="big">Wick’s flame is your lamp and your health. As it burns down, the room goes dark with it.</p></div>'
 +'<div class="acts" style="top:1120px">'+''.join(btn(0,0,*q) for q in(('hit','Strike','Left click','Three hits, and the third one slams.'),('toll','Toll','Hold and let go','A shockwave that stuns a crowd.'),('guard','Guard','Right click','Just in time, it turns the blow around.'),('kick','Kick','F','Into walls, off bridges, through shields.'),('cast','Wick’s fire','E','Spark, hot wax or a ring of candles.'),('ult','Dawn','R','A full sun burns everything on screen.')))+'</div>')
# 4 enemigos
F=(('muffler','Muffler','Wears a mitten on his hammer so nobody hears it coming.',300),('tallow','Tallow','Burns at both ends. Keep him away from Wick.',330),('snuffer','Snuffer','Puts out lights for a living. You are a light.',210),('needler','Needler','Sews mouths shut. Guard in time and she gets her needles back.',225),('pall','Pallbearer','Brought his own lid. Kick it open.',345),('moth','Gutter moth','Only wants to hug the flame.',430))
x=[];pos=((40,250),(455,240),(945,190),(150,1010),(520,1000),(930,1090))
for (n,a,d,w),(l,t) in zip(F,pos):
  hh=590;cx=l+200
  x.append(glow(cx,t+330,290,{'muffler':'#22c55e','tallow':'#ff8a2a','snuffer':'#7c3aed','needler':'#ff2e88','pall':'#3b82f6','moth':'#2dd4bf'}[n],.55)+(f'<img src="{C}{n}.png" style="left:{cx}px;top:{t+(0 if n!="moth" else 110)}px;translate:-50% 0;'+(f'height:{hh}px' if n!='moth' else 'width:430px')+f';z-index:3;{"filter:brightness(1.6)" if n=="needler" else ""}">')+f'<div class="nm" style="left:{l}px;top:{t+hh+14-(130 if n=="moth" else 0)}px"><b>{a}</b><p>{d}</p></div>')
sec(1840,plate('wood',0,1840,300,300,'filter:brightness(.42) saturate(1.2)','30% 50%')+'<div class="tx" style="left:90px;top:60px;width:1200px"><h2>Everyone here works for the dark</h2></div>'+''.join(x)+im('moth',930,1700,520,9,'rotate:-22deg'))
# 5 jefes
B=(('queen','Mother Gutter','Parry her dive, or toll, to bring her down.','../../v2/hi/queen','50% 45%'),('dirge','Sir Dirge','Break his stance with guards made just in time.','../../v2/hi/dirge','50% 40%'),('ladle','Grandmother Ladle','Hit her glowing stew back into her mouth.','../../v2/hi/ladle','50% 50%'),('hush','King Hush','Pin his hands, then ring the great bell three times.','../../v2/hi/hush','50% 30%'))
h=690;x=[]
for i,(n,a,d,p,ps) in enumerate(B):
  r=i%2;x.append(plate(p,170+i*(h-60),h,120,120,'',ps)+f'<div class="scr {"rt" if r else ""}" style="top:{170+i*(h-60)+h-330}px;height:300px"></div>'+f'<div class="tx bs {"rt" if r else ""}" style="top:{170+i*(h-60)+h-250}px"><h3>{a}</h3><p>{d}</p></div>')
x.append(im('needler',1080,-250,0,1,'display:none'))
sec(170+4*(h-60)-20,'<div class="tx" style="left:90px;top:40px;width:1200px;z-index:4"><h2>Four bosses, four ideas</h2></div>'+''.join(x))
# 6 lugares y color
L=(('shore','The Low Tide','#3aa7ff','#ff5fb0'),('wood','Candlecap Wood','#8b3dff','#2dd48f'),('crypt','The Broken Causeway','#ff7a1a','#7c4dff'),('kitchen','The Kitchen','#6fe01e','#ff9a1f'),('belfry','The Belfry','#6d5bff','#ff6ec7'))
sec(1500,'<div class="tx" style="left:90px;top:50px;width:1200px;z-index:4"><h2>Two coloured gels per place</h2><p class="big">Fantasy films of the eighties lit fog with coloured sheets on the lamps. Each place keeps one pair, so you always know where you are.</p></div><div class="fan">'+''.join(f'<div style="background:url({P}{n}.jpg) {q}/cover"><span><i style="background:{a}"></i><i style="background:{b}"></i>{t}</span></div>' for (n,t,a,b),q in zip(L,('52% 50%','18% 50%','50% 50%','50% 50%','50% 50%')))+'</div>')
# 7 capas
sec(1500,'<div class="tx" style="left:90px;top:210px;width:1220px;z-index:4"><h2>One frame, four passes</h2></div><div class="cut">'+''.join(f'<div style="background-image:url({P}l{i}.jpg);--i:{i-1}"></div>' for i in(1,2,3,4))+'</div><div class="cutl">'+''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a,b in(('Shape','Places are built by JavaScript. Characters are sculpted in Python.'),('Baked light','Lamps, windows and gels stored in a 3D texture.'),('Live flame','Wick, sparks and the ring of every hit.'),('Smoke and film','Volumetric fog, glow and grain on top.')))+'</div>')
# 8 celular
sec(1500,glow(1050,700,620,'#ff7a2a',.35)+glow(250,800,560,'#7c3aed',.5)+'<div class="tx" style="left:90px;top:60px;width:820px;z-index:4"><h2 style="width:820px">Every button says what it does</h2><p class="big">Name and icon on each one, and a controls page for keyboard, touch and gamepad. In English and Spanish.</p></div><div class="ph l" style="left:70px;top:640px"><img src="f1/00.jpg"></div><div class="ph l" style="left:270px;top:1170px"><img src="f1/01.jpg"></div><div class="ph p" style="left:985px;top:-90px"><img src="f2/00.jpg"></div>')
# 9 final
sec(1300,plate('dawn',0,1300,300,0,'','50% 45%')+'<div class="tx" style="left:0;top:600px;width:1400px;text-align:center;z-index:4;color:#2a0f3d;text-shadow:none"><h2 style="margin:0">Now go and wake them up</h2><p class="big" style="font-weight:700;font-size:42px">doomtoll-game.vercel.app</p></div>'+im('dagra',455,250,490,5,'display:none'))
css=font+'''*{box-sizing:border-box;margin:0}body{width:1400px;background:linear-gradient(#07051a,#170b45 30%,#0d0830 60%,#1d0f3f);color:#ffeec4;font:500 27px/1.28 G;text-shadow:0 2px 0 #05040f,0 0 22px #05040fcc}
section{position:relative;width:1400px}body{overflow-x:clip}section>img,.pl,.gl,.smk,.rays,.tx,.tag,.cred,.acts{position:absolute}.pl{left:0;right:0}
h2{font-weight:700;font-size:92px;line-height:.95;letter-spacing:-.005em;margin-bottom:26px;text-wrap:balance}h3{font-weight:700;font-size:68px;line-height:1}.tx p{margin-top:14px;font-size:30px}.tx p.big{font-size:34px;line-height:1.25;text-wrap:pretty}
.gl{mix-blend-mode:screen}.smk{left:0;right:0;background:linear-gradient(transparent,#0a0622e0 45%,#0a0622 80%,transparent);z-index:7}.rays{left:-300px;right:-300px;top:-200px;height:1900px;background:repeating-conic-gradient(from 0deg at 50% 52%,#ffb0e022 0 3deg,transparent 3deg 9deg);-webkit-mask:radial-gradient(closest-side at 50% 52%,#000,transparent)}
.logo{filter:drop-shadow(0 14px 30px #05040f)}.tag{left:0;right:0;text-align:center;font-weight:700;font-size:44px;z-index:9}.cred{left:0;right:0;text-align:center;font-size:23px;z-index:9;color:#d9c9a4}
.ic{width:74px;height:74px;padding:15px;flex:none;fill:none;stroke:#ffc24a;stroke-width:1.9;stroke-linejoin:round;stroke-linecap:round;background:#1a1550;border-radius:50%;box-shadow:0 0 0 3px #b9762a}
.acts{left:90px;right:90px;display:grid;grid-template-columns:repeat(3,1fr);gap:46px 40px}.cal{display:flex;gap:20px}.cal b{font-size:34px;line-height:1;margin-right:10px}.cal i{font-style:normal;color:#ffc24a;font-weight:700;font-size:23px}.cal p{font-size:24px;line-height:1.2;margin-top:6px}
.nm{position:absolute;width:400px;text-align:center;z-index:5;padding:0 18px}.nm b{font-size:46px;line-height:1.05;display:block}.nm p{font-size:25px;line-height:1.2;text-wrap:balance}
.scr{position:absolute;left:0;width:1000px;background:radial-gradient(farthest-side at 25% 55%,#07051ae6,#07051a99 55%,transparent);z-index:3}.scr.rt{left:auto;right:0;background:radial-gradient(farthest-side at 75% 55%,#07051ae6,#07051a99 55%,transparent)}.bs{left:90px;width:620px;z-index:4}.bs.rt{left:auto;right:90px;text-align:right}
.fan{position:absolute;left:-60px;right:-60px;top:410px;height:1230px;z-index:2;display:flex}.fan div{flex:1;position:relative;clip-path:polygon(70px 0,calc(100% + 0px) 0,calc(100% - 70px) 100%,0 100%);margin-right:-62px}.fan div:last-child{margin-right:0}.fan span{position:absolute;left:0;bottom:44px;writing-mode:vertical-rl;rotate:184deg;left:96px;font-weight:700;font-size:40px;line-height:1;white-space:nowrap;display:flex;align-items:center;gap:12px}.fan i{width:34px;height:34px;border-radius:50%;box-shadow:0 0 0 3px #05040f}
.cut{position:absolute;left:0;right:0;top:360px;height:788px}.cut div{position:absolute;inset:0;background-size:1400px 788px;--a:calc(var(--i)*25% + 60px);clip-path:polygon(calc(var(--i)*350px + 50px) 0,1400px 0,1400px 100%,calc(var(--i)*350px - 50px) 100%);filter:drop-shadow(0 0 0 #000)}.cut div:first-child{clip-path:none}
.cutl{position:absolute;left:40px;right:40px;top:1180px;display:grid;grid-template-columns:repeat(4,1fr);gap:34px}.cutl b{font-size:40px;color:#ffc24a;line-height:1.1}.cutl p{font-size:25px;line-height:1.22}
.ph{position:absolute;background:#05040f;border-radius:44px;padding:14px;box-shadow:0 0 0 3px #6b5a8a,0 40px 80px #000b;z-index:3}.ph img{display:block;width:100%;height:100%;border-radius:32px;object-fit:cover}.ph.l{width:860px;height:414px}.ph.p{width:370px;height:772px}
.chain{position:absolute;top:0;bottom:0;width:22px;z-index:2;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='22' height='60'%3E%3Cg fill='none' stroke='%23b9762a' stroke-width='5'%3E%3Crect x='4' y='3' width='14' height='30' rx='7'/%3E%3Cpath d='M11 30v30' stroke='%23f0c060'/%3E%3C/g%3E%3C/svg%3E") repeat-y}
'''
y=0;out=''
for i,(h,b,c) in enumerate(S):
  bg='#07051a';ch='' if i in(0,) else ''
  out+=f'<section style="height:{h}px">{b}{ch}</section>\n'
open('avances/caso2/caso.html','w',encoding='utf8').write('<!doctype html><meta charset="utf-8"><style>'+css+'</style>'+out)
print(sum(q[0] for q in S))
# portada 808x632 (se captura a 2x)
im2=lambda n,l,t,w,z=1,x='':f'<img src="{C}{n}.png" style="left:{l}px;top:{t}px;width:{w}px;z-index:{z};{x}">'
cov='<section style="width:1400px;height:1095px;background:#120a38">'+plate('sky',0,1095,0,0,'','60% 30%')+glow(700,470,620,'#ff4fae',.6)+glow(700,640,520,'#ff9a2a',.6)+glow(220,560,380,'#22d3ee',.35)+im2('hush',110,-60,1180,1,'-webkit-mask:linear-gradient(#000 60%,transparent 96%)')+im2('queen',960,250,400,2,'rotate:-8deg;filter:brightness(1.15)')+im2('ladle',40,330,360,2,'-webkit-mask:linear-gradient(#000 70%,transparent 96%)')+glow(700,640,330,'#ffb347',.5)+im2('dagra',380,130,640,6)+'<div class="smk" style="top:640px;height:455px"></div><img class="logo" src="logo.svg" style="left:170px;top:655px;width:1060px;z-index:8"></section>'
open('avances/caso2/cover.html','w',encoding='utf8').write('<!doctype html><meta charset="utf-8"><style>'+css+'</style>'+cov)
