# Música del tráiler, sintetizada: 100 pulsos por minuto, re menor. Se calla cuando sale el rey.
import numpy as np,wave
from scipy.signal import butter,sosfilt,fftconvolve
sr=44100;BAR=2.4;T=22*BAR+3;N=int(T*sr);L=np.zeros(N);Rv=np.zeros(N);rng=np.random.default_rng(3);hz=lambda m:440*2**((m-69)/12)
def add(b,t,x,g=1):i=int(t*sr);n=min(len(x),N-i);b[i:i+n]+=x[:n]*g
lp=lambda x,f:sosfilt(butter(2,f,'low',fs=sr,output='sos'),x);hp=lambda x,f:sosfilt(butter(2,f,'high',fs=sr,output='sos'),x)
def bell(m,d=6):t=np.arange(int(d*sr))/sr;f=hz(m);return sum(a*np.sin(2*np.pi*f*r*t+p)*np.exp(-t*k/d*3) for r,a,k,p in((.5,.7,1,0),(1,1,1.4,1),(1.19,.7,1.8,2),(1.5,.5,2.2,0),(2,.8,2.4,1),(2.52,.4,4,0),(3.01,.35,5,2),(4.1,.22,7,1),(5.4,.15,10,0)))*np.minimum(1,t*900)*.3
def saw(m,d,cut,det=.12):t=np.arange(int(d*sr))/sr;x=sum(2*((hz(m+e)*t+p)%1)-1 for e,p in((-det,0),(0,.3),(det,.6)))/3;return lp(x,cut)*np.minimum(1,t*60)*np.minimum(1,(d-t)*25)
def pad(ms,d):t=np.arange(int(d*sr))/sr;x=sum(saw(m,d,1100,.16)+.6*np.sin(2*np.pi*hz(m)*t+.4*np.sin(5*t)) for m in ms)/len(ms);return x*np.minimum(1,t/1.0)*np.minimum(1,(d-t)/.9)
def kick():t=np.arange(int(.42*sr))/sr;return np.sin(2*np.pi*(46*t+30*(1-np.exp(-t*28))/14))*np.exp(-t*8)*1.2
def snare():t=np.arange(int(.5*sr))/sr;n=hp(rng.normal(0,.5,len(t)),700);return (n*np.where(t<.27,np.exp(-t*3),0)+np.sin(2*np.pi*185*t)*np.exp(-t*22))*.8
def tom(m):t=np.arange(int(.5*sr))/sr;return np.sin(2*np.pi*hz(m)*(t+.03*(1-np.exp(-t*20))))*np.exp(-t*7)
K,SN=kick(),snare();b4=BAR/4
for b in(0,1,2,3):add(Rv,b*BAR,bell(38),.8);
add(L,0,pad((26,38,45),4*BAR+.5),.42);add(Rv,2*BAR,pad((62,65,69),2*BAR),.16)
for i,m in enumerate((50,50,45,45,41,41,38,38)):add(Rv,3*BAR+i*b4/2,tom(m),.55)
RT=(38,38,34,36,38,38,41,36,34)
for k in range(9):
  b=4+k;t0=b*BAR;r=RT[k]
  for i in range(16):add(L,t0+i*b4/4,saw(r+(12 if i%8==6 else 0)-(0 if i%4 else 0),b4/4*.9,500+500*(i%4==0)+k*70),.34)
  for i in range(4):add(L,t0+i*b4,K,.75)
  for i in(1,3):add(L,t0+i*b4,SN,.42);add(Rv,t0+i*b4,SN,.16)
  add(Rv,t0,pad((r+24,r+31,r+(39 if r in(34,41,36) else 39)-(0 if r==38 else -1)),BAR),.24)
  for i,m in enumerate((74,77,81,77,72,77,79,77)):add(Rv,t0+i*b4/2,saw(m-12+(r-38 if r in(36,) else 0),b4/2*.8,2400),.075+.01*k)
  if k in(2,4,6):add(Rv,t0,bell(50,4),.5)
for i in range(8):add(Rv,12*BAR+i*b4/2,tom(50-i*1.6),.5)
# silencio: solo respiración y un latido
t=np.arange(int(2*BAR*sr))/sr;br=lp(rng.normal(0,1,len(t)),420)*(.5+.5*np.sin(2*np.pi*t/BAR-1.5))**2;add(L,13*BAR,br,.10)
for i in range(4):add(L,13*BAR+i*BAR/2,lp(K,90),.55);
for k,b in enumerate((15,16)):
  for i in range(16):add(L,b*BAR+i*b4/4,saw(26+12*(i%2),b4/4*.9,700+i*60+k*600),.36)
  for i in range(8):add(L,b*BAR+i*b4/2,K,.6)
  add(Rv,b*BAR,pad((62,65,68+k),BAR),.3)
g=bell(26,9)+.8*bell(38,9)+.5*bell(50,7).tolist().__len__()*0;add(Rv,16.5*BAR,g,1.25);add(L,16.5*BAR,g,.6)
for m0,b in(((50,57,62,66,69),17.2),((55,59,62,67,71),18.4),((50,57,62,66,74),19.4)):add(Rv,b*BAR,pad(m0,BAR*1.5),.34);add(L,b*BAR,pad((m0[0]-12,m0[0]),BAR*1.5),.24)
for i,(b,m) in enumerate(((19,38),(19.5,57),(20,62),(20.5,66),(21,50))):add(Rv,b*BAR,bell(m,6),.6-.04*i)
rt=np.arange(int(3.2*sr))/sr;IR=[lp(rng.normal(0,1,len(rt)),4200)*np.exp(-rt*2.1)*.012 for _ in(0,1)];dry=L+Rv
o=np.stack([dry+fftconvolve(Rv*1.0+L*.12,q)[:N]*1.1 for q in IR],1);o=np.tanh(o/np.percentile(np.abs(o),99.7)*.9)*.92;f=np.minimum(1,(T-np.arange(N)/sr)/3.2)[:,None];o*=np.maximum(f,0)
w=wave.open('avances/caso2/trailer.wav','wb');w.setparams((2,2,sr,0,'NONE',''));w.writeframes((o*32000).astype('<i2').tobytes());w.close();e=[float(np.sqrt((o[int(b*BAR*sr):int((b+1)*BAR*sr)]**2).mean()).round(2)) for b in range(22)];print(e)
