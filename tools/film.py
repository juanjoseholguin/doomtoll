import glob,cv2,imageio_ffmpeg as f
F=sum([sorted(glob.glob(f'avances/film/{k}/*.jpg')) for k in(1,2,3,4)],[])
w=f.write_frames('avances/doomtoll-gameplay.mp4',(1280,720),fps=25,quality=None,output_params=['-crf','31','-preset','medium','-movflags','+faststart'],pix_fmt_in='bgr24',macro_block_size=8);w.send(None)
for x in F:w.send(cv2.imread(x).tobytes())
w.close();print(len(F)/25,'s')
S='C:/Users/jjhol/AppData/Local/Temp/claude/s/689169576219/scratchpad/';import numpy as np
P=[cv2.resize(cv2.imread(F[int(i)]),(400,225)) for i in np.linspace(20,len(F)-5,16)];cv2.imwrite(S+'f.jpg',np.vstack([np.hstack(P[i:i+4]) for i in range(0,16,4)]))
