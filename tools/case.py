# Caso de Behance: una sola tira de 1400 px que se corta en láminas. python tools/case.py
import base64,re,cv2,numpy as np
from PIL import Image
D='avances/caso2/'
# título por etapas: contorno -> tallado -> metal
t=np.array(Image.open(D+'title.png')).astype('f4');h,w=t.shape[:2];al=t[...,3]/255;ed=np.abs(cv2.Laplacian(cv2.GaussianBlur(t[...,:3].mean(2)*al,(0,0),2.4),cv2.CV_32F,ksize=5));out=cv2.dilate((al>.5).astype('u1'),None)-cv2.erode((al>.5).astype('u1'),None,iterations=5)
m=cv2.imread('avances/v3/doom.png',0) if 0 else None;dk=(t[...,:3].max(2)<34)&(al>.9);ink=cv2.morphologyEx(dk.astype('u1'),cv2.MORPH_OPEN,np.ones((5,5),'u1')).astype('f4');ink=(ink-cv2.erode(ink,None,iterations=3))*200;L=np.zeros_like(t);L[...,:3]=(150,178,255);L[...,3]=np.clip(out*255+cv2.GaussianBlur(ink,(0,0),1),0,255);S=t.copy();g=t[...,:3].mean(2,keepdims=True);S[...,:3]=np.clip(g*np.array([.44,.52,.92])*1.0,0,255)
x=np.arange(w)[None]+(np.arange(h)[:,None]-h/2)*-.45;k1=np.clip((x-w*.375)/8,0,1)[...,None];k2=np.clip((x-w*.635)/8,0,1)[...,None];Image.fromarray((L*(1-k1)+(S*(1-k2)+t*k2)*k1).astype('u1')).resize((2600,round(2600*h/w)),3).save(D+'stages.png')
def f64(n,w):return base64.b64encode(open(f'node_modules/@fontsource/{n}/files/{n}-latin-{w}-normal.woff2','rb').read()).decode()
css=''.join(f"@font-face{{font-family:{a};font-weight:{w};src:url(data:font/woff2;base64,{f64(n,w)})}}" for a,n,w in(('G','grenze',500),('G','grenze',700),('Q','grenze-gotisch',800)))
ui=open('src/ui.js',encoding='utf8').read();I=dict(re.findall(r"(\w+): '(<[^']+)'",ui));ic=lambda k:f'<svg class="ic" viewBox="0 0 24 24">{I[k]}</svg>'
p=cv2.imread(D+'poster-art.jpg').astype('f4')/255;cv2.imwrite(D+'poster-art2.jpg',(np.clip(p**.86*1.12,0,1)*255).astype('u1'),[1,95])
S=[];sec=lambda h,b,s='':S.append(f'<section style="height:{h}px;{s}">{b}</section>')
def pic(src,l,t,w,h,pos='50% 50%',z=1,x=''):return f'<div style="position:absolute;left:{l}px;top:{t}px;width:{w}px;height:{h}px;background:url({src}) {pos}/cover;z-index:{z};{x}"></div>'
im=lambda src,l,t,w,z=3,x='':f'<img src="{src}" style="left:{l}px;top:{t}px;width:{w}px;z-index:{z};{x}">'
tx=lambda l,t,w,b,z=5,x='':f'<div class="tx" style="left:{l}px;top:{t}px;width:{w}px;z-index:{z};{x}">{b}</div>'
fade=lambda a,b:f'-webkit-mask:linear-gradient(transparent,#000 {a}px,#000 calc(100% - {b}px),transparent);'
def bell(x,top,ln,s,c,rot=0,z=4,lab=''):
  # campana ahorcada; c = (claro, medio, oscuro)
  i=f'b{abs(hash((x,top,s)))%99999}';return f'<svg style="position:absolute;left:{x-150*s}px;top:{top}px;z-index:{z};overflow:visible;filter:drop-shadow(0 18px 16px #0009)" width="{300*s}" height="{ln+330*s}"><defs><linearGradient id="{i}"><stop offset="0" stop-color="{c[2]}"/><stop offset=".22" stop-color="{c[1]}"/><stop offset=".36" stop-color="{c[0]}"/><stop offset=".5" stop-color="{c[1]}"/><stop offset=".86" stop-color="{c[2]}"/><stop offset=".95" stop-color="{c[1]}"/></linearGradient></defs><path d="M{150*s} -400V{ln+12*s}" stroke="#160907" stroke-width="{13*s+3}"/><path d="M{150*s} -400V{ln+12*s}" stroke="#a98245" stroke-width="{8*s+1}" stroke-dasharray="{9*s} {5*s}"/><g transform="translate(0 {ln}) scale({s}) rotate({rot} 150 10)"><path d="M150 0a26 26 0 1 1-.1 0zm0 14a12 12 0 1 0 .1 0z" fill="url(#{i})" stroke="#160907" stroke-width="5" fill-rule="evenodd"/><circle cx="152" cy="306" r="26" fill="url(#{i})" stroke="#160907" stroke-width="5"/><path d="M150 44c60 0 74 34 78 92 4 60 18 96 62 128l-10 26H20l-10-26c44-32 58-68 62-128 4-58 18-92 78-92z" fill="url(#{i})" stroke="#160907" stroke-width="7" stroke-linejoin="round"/><path d="M72 142c50 14 106 14 156 0M66 176c54 16 114 16 168 0M22 262c80 22 176 22 256 0" fill="none" stroke="#1609078c" stroke-width="6"/><path d="M196 288l-14-40 16-22-12-34" fill="none" stroke="#160907" stroke-width="6"/></g></svg>'
BR=('#ffe7a6','#b7803a','#3a1c0c')
# 1 afiche
sec(1900,pic('key1.jpg',-150,0,1700,1277,'50% 0',1,fade(0,330))+'<div class="blk" style="top:930px;height:970px"></div>'+im('title.png',40,1090,1320,6)+tx(0,1450,1400,'<h2 class="c m">Breaker of the Long Night</h2><p class="c bill">A first-person dark fantasy game for the browser<br>designed, sculpted, scored and coded by Juan José Holguín</p>'))
# 2 historia en letra gigante llena de pintura
sec(1840,'<div class="giant" style="top:-20px"><span>He could</span><span>not stand</span><span>the noise</span><span>of mornings</span></div>'+tx(90,1290,600,'<p class="big">So King Hush stole the tongue out of every bell in the world. No bells, no dawn. It has been night for a hundred years.</p>')+tx(760,1290,560,'<p class="big">He missed one. Dagra swings it as a mace. In her other hand she carries Wick, who is a candle, and who has opinions.</p>')+bell(1300,-330,300,.6,BR,6,2)+bell(722,1540,130,.55,BR,-5))
# 3 identidad
sec(1900,tx(90,40,900,'<h2>Two sewn moons and a clapper</h2><p class="big">Blackletter, carved from bone and left out in the cold. Two of the letters have been sewn shut. One still rings.</p>')+im('stages.png',-40,480,1480,5)
 +tx(90,850,330,'<h3>Bones</h3><p>Grenze Gotisch, with horns grown out of the ends.</p>')+tx(530,850,360,'<h3>Carving</h3><p>Bevels cut from the distance to each edge.</p>')+tx(980,850,340,'<h3>Moonlight</h3><p>Cold on top, rot in the cracks, one warm clapper.</p>')
 +f'<div class="zoom" style="left:-60px;top:1130px;width:1520px;height:800px;background:url(title.png) -640px -190px/3900px auto no-repeat"></div>','')
# 4 color y letra
P=(('Ultramarine',('#7f9bff','#1a22c8','#050638')),('Electric',('#d6f3ff','#2f8dff','#07205e')),('Violet',('#dcb0ff','#7a24e0','#1f0652')),('Blood',('#ff8a7a','#c4121c','#38040c')),('Ember',('#ffe08a','#ff6a14','#6a1604')),('Bone',('#ffffff','#d8d2f0','#5a5390')))
sec(1700,''.join(bell(135+i*226,-420,520+(i%2)*150+(i==3)*40,.66,c,(-4,3,-2,4,-3,2)[i]) +tx(25+i*226,345+(i%2)*150+(i==3)*40,220,f'<h3 class="c" style="font-size:38px">{n}</h3>') for i,(n,c) in enumerate(P))
 +tx(90,700,1220,'<h2 style="font-size:150px">Night, and one fire</h2><p class="big" style="width:760px">Everything is ultramarine, violet and deep black. Only what can hurt you, or save you, is allowed to burn.</p>')
 +'<div class="abc" style="top:1130px">AaBbCcDdEe<br>FfGgHhKkLl<br>MmRrSsTtWw</div>'+tx(980,1190,340,'<h3>Grenze Gotisch</h3><p>Names, titles and threats.</p><h3 style="font-family:G;font-weight:700;margin-top:40px">Grenze</h3><p>Everything you need to read with a goblin in your face.</p>'))
# 5 lugares
PL=(('shore',8,'An electric sea under a galaxy that keeps turning.'),('wood',9,'The mushrooms are candles. The flowers look back.'),('road',10,'Stone hands hold up the bridge. They might let go.'),('kitchen',11,'Something smells delicious. It might be you.'),('belfry',12,'The last bell, and the one who hates it.'))
b=tx(90,30,1220,'<h2>Five places, five sick skies</h2>');y=250
import json
for i,(n,k,d) in enumerate(PL):
  r=i%2;W,H=Image.open(f'{D}n/{k}.png').size;nw=min(860,round(W*.86));hh=470
  b+=pic(f'../v3/s/{n}.jpg',0,y,1400,hh+90,'50% 45%',1,f'clip-path:polygon(0 {0 if r else 90}px,100% {90 if r else 0}px,100% {hh if r else hh+90}px,0 {hh+90 if r else hh}px);')+im(f'n/{k}.png',1310-nw if r else 80,y+hh-205,nw,4)+f'<p class="cap" style="top:{y+hh-205+round(nw*H/W)+2}px;{"right:100px" if r else "left:100px"}">{d}</p>';y+=hh+6
sec(y+110,b)
# 6 villanos
sec(1800,pic('v_all.jpg',-330,0,2060,1160,'50% 0',1,fade(120,260))+'<div class="blk" style="top:800px;height:600px"></div>'+im('n/4.png',50,800,400,5,'rotate:-3deg')+im('n/5.png',365,965,680,6)+im('n/3.png',900,800,460,5,'rotate:3deg')
 +tx(60,1150,390,'<p class="c">Digs your grave first, to be polite. Guard just in time to break him.</p>')+tx(500,1150,410,'<p class="c">Hit her stew back into her mouth.</p>')+tx(960,1150,390,'<p class="c">Blinded by bells. Parry her dive.</p>')
 +''.join(f'<img src="c2/{n}.png" style="left:{132+i*227}px;top:1340px;height:335px;translate:-50% 0;z-index:4;{x}"><p class="nm" style="left:{132+i*227-116}px;top:1695px">{a}</p>' for i,(n,a,x) in enumerate((('muffler','Muffler',''),('snuffer','Snuffer','filter:brightness(1.5)'),('tallow','Tallow',''),('needler','Needler','filter:brightness(1.6)'),('pall','Pallbearer','filter:brightness(1.3)'),('wick','Wick','height:235px;margin-top:100px')))))
# 7 póster a sangre
sec(2160,pic('poster-art2.jpg',0,0,1400,2100,'50% 50%',1,fade(150,240))+im('title.png',200,1690,1000,5)+tx(0,1960,1400,'<p class="c big" style="margin-top:0;font-weight:700">He sewed it shut himself.<br>He could not bear the noise of mornings.</p>'))
# 8 jugar
K=(('hit','Strike','Every hit rings, and lights the room.'),('toll','Toll','Hold, let go. A shockwave stuns the crowd.'),('guard','Guard','Just in time, it turns the blow around.'),('kick','Kick','Into walls, off bridges, through shields.'),('cast','Wick’s fire','Spark, hot wax or a ring of flame.'),('dash','Dash','Out of the way of the spoon.'))
sec(2000,pic('../v3/hi/eyes.jpg',0,0,1400,900,'20% 50%',1,fade(200,260))+tx(90,640,1220,'<h2 style="font-size:150px">You hold the only light</h2><p class="big" style="width:820px">Wick’s flame is your lamp and your health. As he burns down, the room goes dark with him.</p>')
 +'<div class="acts" style="top:1120px">'+''.join(f'<div>{ic(k)}<span><h3>{a}</h3><p>{d}</p></span></div>' for k,a,d in K)+'</div>'
 +'<div class="ph" style="left:60px;top:1590px;rotate:-3deg"><img src="f3/00.jpg"></div><div class="ph" style="left:720px;top:1560px;rotate:2.5deg"><img src="f3/01.jpg"></div>')
# 9 final
sec(1300,pic('../v3/s/belfry-dawn.jpg',0,0,1400,1300,'42% 50%',1,fade(330,0))+im('n/7.png',170,470,1060,5)+tx(0,850,1400,'<p class="c big" style="font-weight:700;font-size:46px">doomtoll-game.vercel.app</p>')+'<div class="blk" style="top:900px;height:600px;background:linear-gradient(transparent,#05041f 60%)"></div>'+tx(0,1170,1400,'<p class="c" style="font-size:26px">No generated images. Every picture here is the game’s own models and light, painted over in code.</p>'))
css+='''*{box-sizing:border-box;margin:0}body{width:1400px;overflow-x:clip;background:linear-gradient(#04031a,#0c0a52 11%,#070430 26%,#1b0a5c 42%,#0a0a4a 58%,#05041f 76%,#1a0c66);color:#dfe3ff;font:500 28px/1.28 G;text-shadow:0 2px 0 #03021a,0 0 20px #03021acc}
section{position:relative;width:1400px}section>img,.tx,.blk,.zoom,.acts,.giant,.abc,.cap,.nm,.post,.box,.ph{position:absolute}h2,h3,.giant,.abc,.nm{font-family:Q;font-weight:800}h2{font-size:128px;line-height:.86;text-wrap:balance;color:#e6e8ff}h2.m{font-size:92px}h3{font-size:50px;line-height:1;color:#ffb648}.c{text-align:center}.tx p{margin-top:14px;text-wrap:pretty}.tx p.big{font-size:36px;margin-top:26px}.bill{font-size:30px;color:#b9c3f2}
.blk{left:0;right:0;background:linear-gradient(transparent,#04031ad9 45%,#04031a 75%,#04031a 86%,transparent);z-index:3}
.giant{left:0;width:1400px;text-align:center;font-size:350px;line-height:.86;color:transparent;background:url(key1.jpg) 46% 8%/2500px auto;-webkit-background-clip:text;text-shadow:none;z-index:3;padding-bottom:60px;filter:brightness(1.45) drop-shadow(0 2px 0 #b9ccff) drop-shadow(0 -2px 0 #b9ccff) drop-shadow(0 12px 0 #0b1470) drop-shadow(0 30px 30px #000)}.giant span{display:block;white-space:nowrap}.giant span:last-child{font-size:286px;line-height:1.05}
.zoom{z-index:4;-webkit-mask:linear-gradient(transparent,#000 60px,#000 82%,transparent)}
.abc{left:80px;font-size:172px;line-height:.98;z-index:4;color:#d5dbfb;text-shadow:none;filter:drop-shadow(0 6px 0 #0a0d52)}
.cap{z-index:5;font-size:31px;font-weight:700}.nm{width:232px;text-align:center;font-size:35px;color:#ffb648;line-height:.95;z-index:5}
.acts{left:90px;right:90px;display:grid;grid-template-columns:repeat(3,1fr);gap:40px 36px;z-index:5}.acts>div{display:flex;gap:18px}.acts p{font-size:25px;line-height:1.2;margin-top:4px}.acts h3{font-size:44px}.ic{width:82px;height:82px;padding:17px;flex:none;fill:none;stroke:#ffc24a;stroke-width:1.9;stroke-linejoin:round;stroke-linecap:round;background:#12106a;border-radius:50%;box-shadow:0 0 0 3px #b9762a}
.ph{width:620px;padding:12px;background:#03021a;border-radius:38px;box-shadow:0 0 0 2px #6b4a26,0 30px 50px #000b;z-index:5}.ph img{width:100%;display:block;border-radius:28px}
body::after{content:"";position:absolute;inset:0;z-index:99;pointer-events:none;opacity:.20;mix-blend-mode:overlay;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='500' height='500'%3E%3Cfilter id='a'%3E%3CfeTurbulence baseFrequency='.8' numOctaves='3'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='500' height='500' filter='url(%23a)'/%3E%3C/svg%3E")}body{position:relative}'''
open(D+'caso.html','w',encoding='utf8').write(f'<!doctype html><meta charset=utf8><style>{css}</style><body>'+''.join(S));print(len(S))

from PIL import Image as X
k=X.open(D+'key1.jpg').convert('RGB');W,H=1616,1264;w=1700;q=k.resize((w,round(w*k.height/k.width)),3);c=X.new('RGB',(W,H),(4,3,26));c.paste(q,(-70,-6));g=X.new('L',(1,H));g.putdata([int(255*max(0,min(1,(y-840)/300))) for y in range(H)]);c.paste((4,3,26),(0,0),g.resize((W,H)));t=X.open(D+'title.png');t=t.resize((1230,round(1230*t.height/t.width)),3);c.paste(t,((W-1230)//2,H-t.height-22),t);c.save(D+'cover.jpg',quality=93)
w=1200;im=k.resize((w,round(w*k.height/k.width)),3).crop((0,190,w,820));g=X.new('L',(1,630));g.putdata([int(255*max(0,min(1,(y-470)/200))) for y in range(630)]);im.paste((4,3,26),(0,0),g.resize((w,630)));t=X.open(D+'title.png');tt=t.resize((470,round(470*t.height/t.width)),3);im.paste(tt,(w-470-60,630-tt.height-34),tt);im.save('public/og.jpg',quality=88)
