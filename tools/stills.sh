# Todas las imágenes del juego con los colores actuales. bash tools/stills.sh <1|2|3>
P='const pl=(x,z,y,p,h)=>{const g=__g,s=g.st;at(x,z,y,p);run(3);s.vm.visible=false;g.flame.s=g.halo_.s=0;s.cam.position.y+=h||0;s.render(0)};'
[ "$1" = 1 ] && PORT=9481 timeout 58 node tools/shoot.mjs avances/v3/s 2400 1080 "shore=$P await go('shore'); pl(1,-19,.35,.16,.5)" "wood=$P await go('wood'); pl(-3,-12,-.35,.2,.4)" "road=$P await go('crypt'); pl(0,2,0,.12,.6)" "kitchen=$P await go('kitchen'); const [x,z]=__g.L.ev[1].at; pl(x,z+4,0,.05,.3)" "belfry=$P await go('belfry'); pl(3,-90,-.5,.3,.3)" "belfry-dawn=$P await go('belfry'); for(let i=0;i<150;i++)__g.sunrise(.05); pl(3,-90,-.5,.3,.3)"
[ "$1" = 2 ] && PORT=9482 timeout 58 node tools/shoot.mjs avances/v3/hi 2000 1125 "queen=await go('wood');boss();run(95)" "hush=await go('belfry');boss();run(130)" "eyes=$P await go('wood'); pl(-3.6,-6.6,.75,.05,-.3)"
[ "$1" = 3 ] && timeout 100 node tools/cast.mjs dagra wick muffler snuffer needler pall tallow
exit 0
