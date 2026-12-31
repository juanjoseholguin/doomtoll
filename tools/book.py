# Figuras del cuento sin 3D, con la misma luz que el resto. python tools/book.py
import sys;sys.path.insert(0,'tools')
import cv2,numpy as np;from PIL import Image;from paint import grade
for n in('muffler','snuffer','ladle','hush'):
  a=Image.open(f'avances/caso2/c2/{n}.png').convert('RGBA');a.resize((round(a.width*620/a.height),620),3).save(f'public/b/{n}.webp',quality=86)
for n in('hero','hit'):
  m=np.array(Image.open(f'avances/caso2/{n}0.webp').convert('RGBA')).astype('f4');C=m[...,2::-1]/255;C=np.clip(C*.40+grade(C,1.1,.7,1.1)*.60,0,1);m[...,:3]=C[...,::-1]*255;Image.fromarray(m.astype('u1')).save(f'public/b/{n}.webp',quality=86)
