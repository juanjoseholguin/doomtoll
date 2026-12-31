import sys;from PIL import Image
o,c,*f=sys.argv[1:];c=int(c);I=[Image.open(x).convert('RGB') for x in f];w,h=I[0].size;G=Image.new('RGB',(w*c,h*-(-len(I)//c)))
for i,m in enumerate(I):G.paste(m.resize((w,h)),(i%c*w,i//c*h))
G.save(o,quality=88)
