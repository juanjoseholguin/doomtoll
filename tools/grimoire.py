# Caso de Behance como grimorio: tres tintas, grabados del juego y marcos propios. python tools/grimoire.py
import base64,sys;sys.path.insert(0,'tools')
from ornament import *
import cv2;_q=cv2.imread('avances/caso3/img/wick_b.png',-1).shape;WX=1040-430*_q[1]/_q[0]/2
K,B,R,A,Y,T='#08052e','#d5d0fc','#3216e0','#b8108e','#ffab46','#0c7d92';O='avances/caso3/'
f64=lambda n,w,s='normal':base64.b64encode(open(f'node_modules/@fontsource/{n}/files/{n}-latin-{w}-{s}.woff2','rb').read()).decode()
css=''.join(f"@font-face{{font-family:{a};font-weight:{w};font-style:{s};src:url(data:font/woff2;base64,{f64(n,w,s)})}}" for a,n,w,s in(('U','unifrakturcook',700,'normal'),('P','pirata-one',400,'normal'),('F','im-fell-english',400,'normal'),('F','im-fell-english',400,'italic')))
S=[];uid=[0];EN={1:R,8:R}
PV=[None]
def sec(h,bg,svg,html):
  from ornament import wax
  if PV[0] and PV[0]!=bg:svg=wax(0,0,1400,PV[0],60+len(S),110)+svg
  PV[0]=EN.get(len(S),bg);S.append(f'<section style="height:{h}px;background:{bg}"><svg class="bg" width="1400" height="{h}" viewBox="0 0 1400 {h}">{svg}</svg>{html}</section>')
def clip(P,src,x,y,w,h,pos='xMidYMid slice'):
  uid[0]+=1;i=f'c{uid[0]}';return f'<clipPath id="{i}"><path d="{d(P)}"/></clipPath><g clip-path="url(#{i})"><image href="{src}" x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="{pos}"/></g>'
def fill(P,c):return f'<path d="{d(P)}" fill="{c}"/>'
def fig(n,x,y,h=None,w=None,t='b',flip=0,rot=0):
  return f'<img src="img/{n}_{t}.png" style="left:{x}px;top:{y}px;{f"height:{h}px" if h else f"width:{w}px"};transform:{"scaleX(-1) " if flip else ""}rotate({rot}deg)">'
def tx(x,y,w,b,c='',s=''):return f'<div class="t {c}" style="left:{x}px;top:{y}px;width:{w}px;{s}">{b}</div>'
def flow(x,y,w,L,c=''):return f'<div class="t {c}" style="left:{x}px;top:{y}px;width:{w}px">'+''.join(f'<div class="{k}" style="{st}">{b}</div>' for b,k,st in L)+'</div>'
box=lambda x,y,w,h,m=0:rect(x-m,y-m,w+2*m,h+2*m)
def pic(n,x,y,w,h,shape='arch',t='b',color=''):
  P=arch(x,y,w,h) if shape=='arch' else oval(x+w/2,y+h/2,w/2,h/2) if shape=='oval' else rect(x,y,w,h);return P,clip(P,color or f'img/s_{n}_{t}.png',x,y,w,h)
grow=lambda x,y,w,h,m:arch(x-m,y-m*1.55,w+2*m,h+m*2.55)

# 1 portada
P,p=pic('poster',330,470,740,1290,t='b')
sec(2060,K,p+line(P,B,5)+tracery(grow(330,470,740,1290,14),B)+thorns(grow(330,470,740,1290,82),'#d618be',seed=8,s=1.15)+chain([(70,70),(1330,70)],B,False)+chain([(70,70),(70,1990)],B,False)+chain([(1330,70),(1330,1990)],B,False)+chain([(70,1990),(1330,1990)],B,False)+''.join(star(x,y,54,B) for x in(70,1330) for y in(70,1990)),
 f'<img src="img/title_b.png" style="left:130px;top:128px;width:1140px">'+fig('dirge',86,1010,h=800)+fig('needler',1062,1050,h=760,flip=1)+tx(100,1880,1200,'Breaker of the Long Night','p c',f'font-size:62px;color:{B}'))

# 2 la leyenda
P,p=pic('gate',760,250,480,900)
sec(2640,B,p+line(P,K,5)+bones(grow(760,250,480,900,34),K,s=.8)+thorns([(0,1400),(1400,1400)],K,False,seed=12,s=1.3)+f'<rect y="1400" width="1400" height="1240" fill="{R}"/>'+thorns([(0,1400),(1400,1400)],K,False,seed=12,s=1.3)+bell(1010,1660,1.25,Y,A,0,250)+bell(1240,1640,.8,Y,A,7,240)+bell(130,1600,.75,Y,A,-5,200)+''.join(star(x,y,34,K) for x,y in((660,150),(1310,130))),
 tx(110,190,620,'It has been night for a hundred years','u',f'font-size:122px;line-height:.92')+
 tx(110,760,560,'King Hush hated the noise of mornings. He sewed his own mouth shut, and it was not enough. So he climbed every tower and stole the tongue out of every bell in the world.','f',"font-size:38px;line-height:1.32")+
 tx(110,1130,560,'No bell, no morning.','p','font-size:70px')+
 tx(100,1820,1200,'He missed one','u',f'font-size:212px;line-height:.9;color:{Y}')+
 fig('club',860,2010,h=640,rot=8)+
 tx(110,2290,620,'Dagra carries it on her shoulder. Everyone thinks it is a mace. It is the clapper of the first bell, and it still remembers how to ring.','f',f'font-size:38px;line-height:1.32;color:{B}'))

# 3 la heroína
lab=lambda x,y,w,h,b,al='left':tx(x,y,w,f'<b>{h}</b>{b}','l',f'text-align:{al}')
P=oval(1040,1870,240,300)
A3=grow(440,470,520,1010,0)
sec(2340,K,fill(A3,A)+line(A3,B,5)+teeth(grow(440,470,520,1010,8),B,s=1.25)+chain(grow(440,470,520,1010,72),B,s=.9)+fill(P,R)+clip(P,'img/wick_b.png',745,1640,590,790,'xMidYMin meet')+thorns(oval(1040,1870,278,338),'#d618be',seed=5,s=1.1),
 tx(100,190,1200,'The breaker','u c',f'font-size:150px;color:{B}')+fig('dagra',376,600,h=870)+
 lab(70,760,240,'The clapper','Heavy, cracked, older than the towers. Hold it, let go, and it tolls.','left')+lab(1105,760,235,'The candle','Lit. Talks. Will not be put down.')+lab(70,1170,240,'The belt bell','Hers since she was small. It has no tongue either.')+lab(1105,1170,235,'The boots','Iron toe. Shields and bridges are both easier with a kick.')+
 tx(100,1610,640,'Wick','u',f'font-size:170px;color:{B};line-height:.9')+tx(100,1790,620,'Her light, her guide and her worst critic. He throws fire when asked and advice when not.','f',f'font-size:38px;line-height:1.32;color:{B}')+
 tx(100,2030,620,'&ldquo;Do not eat the mushrooms. They are candles. They were people who ate the mushrooms.&rdquo;','f',f'font-size:36px;line-height:1.32;font-style:italic;color:{B}'))

# 4 los lugares
L=[('shore','The Low Tide','The sea went out and never came back. The bells that drowned in it are still hanging there.','Strike the drowned bell.'),('wood','Candlecap Wood','Every cap is burning. Something with hands for a crown is circling the lights.','Make all three bells ring at once.'),('road','The Broken Causeway','A bridge with more graves than stones. Whoever built it kept measuring.','Ring the stone, then cross before the light fades.'),('kitchen','Ladle&rsquo;s Kitchen','It smells delicious. Nobody who followed the smell has complained since.','Knock her stew back at her.'),('belfry','The Belfry','All these windows and nobody left to look through them. The last stairs go up to the great bell.','Hold the strike under the great bell.')]
s='';h=tx(100,170,1200,'The road to the last bell','u',f'font-size:112px;line-height:.92;white-space:nowrap');y=470
for i,(n,a,b,c) in enumerate(L):
  x=90 if i%2==0 else 690;X=790 if i%2==0 else 100;P,p=pic(n,x,y,620,560);F=(thorns,bones,teeth,tracery,chain)[i];g=grow(x,y,620,560,(30,30,6,12,30)[i]);s+=p+line(P,K,5)+(F(g,(A,K,R,A,K)[i],s=.95));h+=flow(X,y+150,510,[(a,'u','font-size:76px;line-height:.95'),(b,'f','font-size:34px;line-height:1.32;margin:22px 0 26px'),(c,'p',f'font-size:40px;color:{A};line-height:1.1')]);y+=700
sec(4060,B,s+'',h)

# 5 bestiario
C=[('muffler','Muffler','Small, many, armed with something soft and heavy. They come first because nobody will miss them.','Three strikes.'),('snuffer','Snuffer','A tall hood that puts lights out by hand. Every third swing burns red.','Step through the red.'),('needler','Needler','She sews mouths shut from across the room, one needle at a time.','Guard in time and she gets them back.'),('pall','Pallbearer','He brought his own coffin lid, and he hides behind it.','Kick the lid, or toll.'),('tallow','Tallow','Burning at both ends and running at you. He does not want to be alone when it happens.','Get away from him.'),('moth','Shroud moth','It only wants the candle. Unluckily, you are holding the candle.','Hit it as it drops.')]
s='';h=tx(100,190,1200,'Things that hate a noise','u',f'white-space:nowrap;font-size:116px;line-height:.92;color:{B}');
for i,(n,a,b,c) in enumerate(C):
  cx=(80,510,940)[i%3];yy=440+(i//3)*1190;P=arch(cx,yy,380,720);G=grow(cx,yy,380,720,20);s+=fill(P,(R,A,T,A,R,'#5a12b8')[i])+line(P,B,5)+(chain if i%3==1 else thorns)(G,B,s=.75);t='b'
  import cv2;q=cv2.imread(O+f'img/{n}_b.png',-1).shape;r=min(350/q[1],610/q[0]);w,hh=q[1]*r,q[0]*r;h+=fig(n,cx+190-w/2,yy+(700-hh if n!='moth' else 300),w=w)+flow(cx,yy+760,385,[(a,'u',f'font-size:62px;color:{B}'),(b,'f',f'font-size:30px;line-height:1.3;color:{B};margin:8px 0 18px'),(c,'p','font-size:36px;line-height:1.1;color:#ffab46')])
s+=''.join(f'<path transform="translate({1130+dx} {yy+dy}) scale({k})" fill="{Y}" d="M0 40C-30 38 -34 8 -18 -12C-14 0 -8 0 -8 -8C-10 -30 2 -44 8 -60C10 -36 34 -20 30 10C28 32 14 40 0 40Z"/>' for dx,dy,k in((0,600,1.5),(-90,625,.9),(92,618,1.0)));sec(2880,K,s,h)

# 6 la corte
def boss(y,h,bg,fg,ac,n,name,x,fy,fh,tx0,ty,b,q,how,fl=0,sz=150,wd=560):
  return f'<rect y="{y}" width="1400" height="{h}" fill="{bg}"/>',fig(n,x,y+fy,h=fh,flip=fl)+flow(tx0,y+ty,wd,[(name,'u',f'font-size:{sz}px;line-height:.88;color:{fg};width:640px'),(b,'f',f'font-size:36px;line-height:1.32;color:{fg};margin:30px 0 34px'),(q,'f',f'font-size:42px;line-height:1.22;font-style:italic;color:{ac};margin-bottom:34px'),(how,'p',f'font-size:42px;line-height:1.1;color:{fg}')])
Q=[boss(0,1080,A,B,'#ffd08a','queen','Mother Gutter',560,150,760,90,130,'Queen of the moths, crowned with other people&rsquo;s hands. She has been trying to eat the moon and will settle for a candle.','&ldquo;So bright. So close. Come here, little light.&rdquo;','She dives in gold. Guard at the last moment and bring her down.',0,150,450),
 boss(1080,1180,B,K,A,'dirge','Sir Dirge',90,60,1090,740,150,'Gravedigger, knight, choir of one. He dug a grave for every hour of the night, and that is a lot of hours.','&ldquo;Two graves are ready. I measured you from the bridge.&rdquo;','Break his stance with a perfect guard. Jump the red waves.',0,150),
 boss(2260,1180,K,B,'#ffab46','ladle','Grand&shy;mother Ladle',640,90,1040,90,150,'Half cook, half cauldron. She is always polite to the ingredients.','&ldquo;Mmm. Meat, and a garnish that is already lit.&rdquo;','When the stew glows, strike it back at her. Then ring the pot.',0,122)]
g=grow(360,3730,680,860,0)
sec(4900,R,''.join(q[0] for q in Q)+f'<rect y="3440" width="1400" height="1460" fill="{R}"/>'+wax(0,1080,1400,A,9,120)+wax(0,3440,1400,K,15,130)+thorns([(0,2260),(1400,2260)],K,False,seed=22,s=1.4)+fill(g,K)+line(g,B,5)+teeth(grow(360,3730,680,860,8),K,s=1.5,seed=4)+thorns(grow(360,3730,680,860,76),B,seed=31,s=1.1),
 ''.join(q[1] for q in Q)+f'<img src="img/hush_b.png" style="left:290px;top:3850px;width:820px">'+tx(60,4690,1280,'King Hush','u c',f'font-size:196px;color:{Y};line-height:.9')+tx(60,3960,230,'. . .','u',f'font-size:90px;color:{B}')+tx(60,4070,190,'is all he ever says.','f',f'font-size:32px;line-height:1.25;color:{B}')+tx(1165,3960,200,'His hands land hard. Strike them.','f',f'font-size:32px;line-height:1.25;color:{B}')+tx(1165,4170,200,'Three tolls under the great bell and the night breaks.','f',f'font-size:32px;line-height:1.25;color:{B}'))

# 7 cómo se pelea
M=[('Strike','Three hits. The third one slams.'),('Toll','Hold, let go. The ring stuns a crowd.'),('Guard','On the gold flash, it staggers them.'),('Kick','Into walls, off bridges, through shields.'),('Dash','Slips through anything, red included.'),('Jump','Clears ground waves and gaps.'),('Wick&rsquo;s fire','Costs a flame. Hitting earns it back.'),('Dawn','When the sun is full, burn everything.')]
s=tracery(box(70,520,1260,900,10),K)+line(box(70,520,1260,900),K,5);h=tx(70,210,1300,'How to break a night','u','font-size:152px;line-height:.92')
for i,(a,b) in enumerate(M):
  x,y=120+(i%2)*620,580+(i//2)*205;h+=tx(x,y,540,a,'u',f'font-size:62px;color:{A}')+tx(x,y+78,540,b,'f','font-size:34px;line-height:1.25');s+=star(x-22,y+42,17,K)
s+=f'<rect y="1530" width="1400" height="560" fill="{K}"/>'+wax(0,2090,1400,K,3,120)
for i,(a,b,c) in enumerate((('Spark','A bolt that finds its target.',0),('Hot wax','A puddle that holds them in place and burns.',1),('Halo','Five flames circle you and burn what gets close.',2))):
  cx=250+i*450;s+=fill(oval(cx,1730,92,112),A)+chain(oval(cx,1730,116,136),B,s=.75);fl=lambda x,y,k:f'<path transform="translate({x} {y}) scale({k})" fill="{Y}" d="M0 40C-30 38 -34 8 -18 -12C-14 0 -8 0 -8 -8C-10 -30 2 -44 8 -60C10 -36 34 -20 30 10C28 32 14 40 0 40Z"/>';s+=fl(cx,1736,1.25) if c==0 else (f'<ellipse cx="{cx}" cy="1775" rx="66" ry="20" fill="{Y}"/>'+fl(cx-6,1735,.75)+wax(cx-50,1776,100,Y,7,40)) if c==1 else ''.join(fl(cx+58*math.cos(t*1.2566-1.57),1732+66*math.sin(t*1.2566-1.57),.42) for t in range(5));h+=tx(cx-190,1885,380,a,'u c',f'font-size:60px;color:{B}')+tx(cx-175,1965,350,b,'f c',f'font-size:30px;line-height:1.25;color:{B}')
h+=tx(100,2270,1200,'Every stolen tongue you return buys a blessing','p','font-size:62px;line-height:1.05')
Z=[('Thick candle','Two more points of light'),('Heavy clapper','Slams and tolls hit harder'),('Long wick','Carry two more flames'),('Iron boot','Kicks launch further'),('Good wax','Wax drops heal twice as much'),('Echo','A perfect guard gives light back'),('Light feet','Faster steps, twice the dashes'),('Wildfire','Wick&rsquo;s spells burn stronger')]
for i,(a,b) in enumerate(Z):
  x,y=70+(i%4)*322,2420+(i//4)*300;s+=fill(box(x+14,y+14,266,236),K if i%2==0 else A)+(thorns(box(x+14,y+14,266,236),K,seed=40+i,s=.7) if i%2 else teeth(box(x+14,y+14,266,236,2),K,s=.7,seed=i));h+=tx(x+34,y+44,226,a,'u c',f'font-size:44px;line-height:.95;color:{B}')+tx(x+34,y+150,226,b,'f c',f'font-size:28px;line-height:1.2;color:{B}')
sec(3080,B,s,h)

# 8 el juego en color
J='../v3/';G=[(J+'s/shore.jpg',90,470,560,900,thorns),(J+'s/belfry.jpg',750,470,560,900,chain),(J+'hi/queen.jpg',90,1500,1220,640,bones),(J+'s/kitchen.jpg',90,2230,560,560,teeth),(J+'s/road.jpg',750,2230,560,560,tracery)];s='';
for i,(q,x,y,w,hh,F) in enumerate(G):
  P=rect(x,y,w,hh) if i==2 else arch(x,y,w,hh);g=box(x,y,w,hh,24) if i==2 else grow(x,y,w,hh,(24,24,0,6,10)[i]);s+=clip(P,q,x,y,w,hh)+line(P,B,4)+F(g,B,s=.85)
sec(2930,K,s,tx(100,130,1200,'And this is how it plays','u',f'font-size:130px;line-height:.94;color:{B}')+tx(100,320,1200,'These are frames of the game itself, first person, running in a browser.','f',f'font-size:36px;color:{B}'))

# 9 oficio y cierre
s=f'<rect y="1240" width="1400" height="1660" fill="{R}"/>'+thorns([(0,1240),(1400,1240)],K,False,seed=51,s=1.4)
P,p=pic('hero',360,1430,680,760,t='b');s+=p+line(P,K,6)+teeth(grow(360,1430,680,760,8),K,s=1.3,seed=9)+chain(grow(360,1430,680,760,68),B)
c3=f'<img src="img/raw_dirge.png" style="left:110px;top:520px;height:560px">'
sec(2900,B,s,tx(100,230,1200,'Carved, not drawn','u','font-size:140px')+c3+fig('dirge',500,520,h=560,t='w')+fig('dirge',890,520,h=560,t='b')+
 tx(110,1100,360,'Sculpted in code','p c','font-size:40px;width:330px')+tx(490,1100,360,'Cut like a woodblock','p c','font-size:40px;width:340px')+tx(890,1100,360,'Inked','p c','font-size:40px;width:330px')+
 tx(150,2330,1100,'Every engraving here starts as a model from the game. A program follows its shadows and cuts the lines.','f c',f'font-size:38px;line-height:1.32;color:{B}')+
 tx(150,2490,1100,'World, characters, code and music by Juan José Holguín,<br>made with the help of artificial intelligence','p c',f'font-size:46px;line-height:1.3;color:{Y}')+
 tx(100,2650,1200,'Try the demo: https://doomtoll-game.vercel.app<br>Code: https://github.com/juanjoseholguin/doomtoll','p c',f'font-size:50px;line-height:1.4;color:{B}'))
css+=f'''*{{box-sizing:border-box;margin:0}}body{{width:1400px;color:{K}}}section{{position:relative;width:1400px;overflow:hidden}}section>*{{position:absolute}}.bg{{left:0;top:0}}.t{{z-index:4}}.u{{font-family:U;font-weight:700}}.p{{font-family:P}}.f{{font-family:F}}.c{{text-align:center}}.l{{font:32px/1.25 F;color:{B}}}.l b{{display:block;font:46px/1.05 P;color:#ffab46;margin-bottom:10px}}'''
open(O+'caso.html','w',encoding='utf8').write(f'<!doctype html><meta charset=utf8><style>{css}</style><body>'+''.join(S));print(len(S))

# portada del proyecto
S.clear();PV[0]=None;P,p=pic('poster',400,60,600,1100);g=lambda m:grow(400,60,600,1100,m)
sec(1095,K,p+line(P,B,5)+tracery(g(12),B)+thorns(g(74),'#d618be',seed=8,s=1.1)+f'<linearGradient id="z" x2="0" y2="1"><stop offset="0" stop-color="{K}" stop-opacity="0"/><stop offset=".55" stop-color="{K}"/></linearGradient><rect x="0" y="640" width="1400" height="455" fill="url(#z)"/>'+chain([(36,36),(1364,36)],B,False)+chain([(36,36),(36,1059)],B,False)+chain([(1364,36),(1364,1059)],B,False)+chain([(36,1059),(1364,1059)],B,False)+''.join(star(x,y,40,B) for x in(36,1364) for y in(36,1059)),
 fig('dirge',92,150,h=800)+fig('needler',1010,170,h=760,flip=1)+'<img src="img/title_b.png" style="left:85px;top:735px;width:1230px;z-index:9;filter:drop-shadow(0 0 14px #08052e) drop-shadow(0 0 14px #08052e)">')
open(O+'cover.html','w',encoding='utf8').write(f'<!doctype html><meta charset=utf8><style>{css}</style><body>'+S[0])
