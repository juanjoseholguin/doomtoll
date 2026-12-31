P='const pl=(x,z,y,p,h)=>{const g=__g,s=g.st;at(x,z,y,p);run(3);s.cam.position.y+=h||0;s.render(0)};'
timeout 55 node tools/shoot.mjs avances/v3 960 540 "a1=$P await go('shore'); pl(-1,-4,.3,.12)" "a2=$P await go('shore'); pl(-1,-20,.45,.3)" "b1=$P await go('wood'); pl(0,2,-.05,.12)" "b2=$P await go('wood'); pl(-4,-14,-.6,.4)" "c1=$P await go('crypt'); pl(0,2,0,.1)" "c2=$P await go('crypt'); const [x,z]=__g.L.ev[1].at; pl(x,z+6,0,.08)" "d1=$P await go('kitchen'); const [x,z]=__g.L.ev[1].at; pl(x,z+4,0,.05)" "e1=$P await go('belfry'); pl(0,-94,0,.16)" "e2=$P await go('belfry'); pl(0,-94,-.75,.4)"
python -c "
from PIL import Image;import glob
f=sorted(glob.glob('avances/v3/*.jpg'));G=Image.new('RGB',(1920,1080))
for i,p in enumerate(f[:9]): G.paste(Image.open(p).resize((640,360)),(i%3*640,i//3*360))
G.save('avances/v2/pl.jpg')"
