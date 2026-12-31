import glob,cv2,numpy as np,imageio_ffmpeg as f
def go(n,parts,crf):
  F=sum([sorted(glob.glob(f'avances/film2/{k}/*.jpg')) for k in parts],[]);w=f.write_frames(f'avances/caso2/{n}.mp4',(1280,720),fps=30,quality=None,output_params=['-crf',crf,'-preset','medium','-movflags','+faststart'],pix_fmt_in='bgr24',macro_block_size=8);w.send(None)
  for x in F:w.send(cv2.imread(x).tobytes())
  w.close();print(n,len(F)/30,'s');return F
G=go('doomtoll-play',(1,2,3),'29')*0+go('doomtoll-bosses',(4,5,6),'29')
P=[cv2.resize(cv2.imread(G[int(i)]),(400,225)) for i in np.linspace(5,len(G)-2,20)];cv2.imwrite('avances/v2/f.jpg',np.vstack([np.hstack(P[i:i+5]) for i in range(0,20,5)]))
