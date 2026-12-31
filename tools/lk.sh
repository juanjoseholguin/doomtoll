# bash tools/lk.sh <nombre> <columnas> "<js>" [ancho alto]
rm -f avances/v2/$1_*.jpg; timeout 100 node tools/look.mjs avances/v2/$1.jpg ${4:-800} ${5:-450} "$3" 2>&1 | grep -v favicon | cut -c1-2500; python tools/grid.py avances/v2/$1.jpg $2 avances/v2/$1_*.jpg
