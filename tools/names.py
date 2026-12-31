import sys,numpy as np;sys.path.insert(0,'tools');from PIL import Image;from title import metal
from concurrent.futures import ThreadPoolExecutor as E;import os;os.makedirs('avances/caso2/n',exist_ok=True)
def f(i):
  im=Image.open(f'avances/v3/n{i}.png').convert('L');b=im.getbbox();im=im.crop((b[0]-24,b[1]-24,b[2]+24,b[3]+24));o=Image.fromarray(metal(np.array(im).astype('f4')/255,20,15));o=o.crop(o.getbbox());o.save(f'avances/caso2/n/{i}.png');return o
if __name__=='__main__':
  with E(3) as e:O=list(e.map(f,range(14)))
  G=Image.new('RGB',(1500,900),(24,8,6))
  for i,o in enumerate(O):t=o.resize((round(o.width*.32),round(o.height*.32)));G.paste(t,(20+i%2*740,8+i//2*126),t)
  G.save('avances/v2/pl.jpg')
