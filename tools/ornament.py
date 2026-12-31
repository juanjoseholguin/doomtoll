# Marcos dibujados con código: arcos góticos, espinas, cadenas, huesos, dientes, tracería.
import math,random
def arch(x,y,w,h,n=40):
  a=w*math.sqrt(3)/2;s=y+a;P=[(x,y+h),(x,s)]
  P+=[(x+w-w*math.cos(t),s-w*math.sin(t)) for t in [math.pi/3*i/n for i in range(1,n+1)]];P+=[(x+w*math.cos(t),s-w*math.sin(t)) for t in [math.pi/3*(1-i/n) for i in range(1,n+1)]];return P+[(x+w,y+h)]
def rect(x,y,w,h):return[(x,y+h),(x,y),(x+w,y),(x+w,y+h)]
def oval(cx,cy,rx,ry,n=120):return[(cx+rx*math.cos(2*math.pi*i/n+math.pi/2),cy+ry*math.sin(2*math.pi*i/n+math.pi/2)) for i in range(n)]
def d(P,close=True):return'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+('Z' if close else '')
def walk(P,step,close=True):
  Q=P+[P[0]] if close else P;L=[0]
  for a,b in zip(Q,Q[1:]):L.append(L[-1]+math.dist(a,b))
  n=max(1,round(L[-1]/step));k=0;o=[]
  for i in range(n if close else n+1):
    t=L[-1]*i/n
    while k<len(L)-2 and L[k+1]<t:k+=1
    a,b=Q[k],Q[k+1];u=(t-L[k])/max(1e-6,L[k+1]-L[k]);o.append((a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))))
  return o
def stamp(P,step,f,close=True,s=1):return''.join(f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({s})">{f(i)}</g>' for i,(x,y,a) in enumerate(walk(P,step*s,close)))
def chain(P,c,close=True,s=1):return stamp(P,21,lambda i:f'<ellipse rx="16" ry="9.5" fill="none" stroke="{c}" stroke-width="5"/>' if i%2 else f'<path d="M-13 0H13" stroke="{c}" stroke-width="7" stroke-linecap="round"/>',close,s)
def bones(P,c,close=True,s=1):return stamp(P,64,lambda i:f'<path fill="{c}" d="M-20 -4C-8 -1.5 8 -1.5 20 -4C19 -12 30 -13 30 -5C37 -4 37 4 30 5C30 13 19 12 20 4C8 1.5 -8 1.5 -20 4C-19 12 -30 13 -30 5C-37 4 -37 -4 -30 -5C-30 -13 -19 -12 -20 -4Z"/>',close,s)
def teeth(P,c,close=True,s=1,seed=1):
  R=random.Random(seed);return stamp(P,19,lambda i:(lambda h,k:f'<path fill="{c}" d="M-9 1C-7 {-h*.5:.1f} {k-3:.1f} {-h*.8:.1f} {k:.1f} {-h:.1f}C{k+2:.1f} {-h*.6:.1f} 8 {-h*.4:.1f} 9 1Z"/>')(R.uniform(16,38),R.uniform(-5,5)),close,s)
def tracery(P,c,close=True,s=1):return stamp(P,34,lambda i:f'<path d="M-17 0V-10C-17 -24 -6 -30 0 -40C6 -30 17 -24 17 -10V0" fill="none" stroke="{c}" stroke-width="3.6"/><path d="M-8 0V-9C-8 -17 -3 -20 0 -26C3 -20 8 -17 8 -9V0Z" fill="{c}"/><circle cy="-46" r="3.6" fill="{c}"/>',close,s)
def thorns(P,c,close=True,s=1,seed=3,strands=2):
  R=random.Random(seed);o=''
  for k in range(strands):
    W=walk(P,7*s,close);A=R.uniform(6,8)*s;L=max(1,round(len(W)/22));Q=[]
    for i,(x,y,a) in enumerate(W):t=math.radians(a);v=A*math.sin(2*math.pi*L*i/len(W)+k*math.pi)+1.6*s*math.sin(i*.9+k);Q.append((x-math.sin(t)*v,y+math.cos(t)*v,a))
    o+=f'<path d="{d([(x,y) for x,y,_ in Q],close)}" fill="none" stroke="{c}" stroke-width="{4.6*s:.1f}" stroke-linejoin="round"/>'
    i=R.randint(1,5)
    while i<len(Q)-1:
      x,y,a=Q[i];up=R.choice((-1,1));h=R.uniform(13,30)*s;b=R.uniform(4,14)*s*R.choice((-1,1));o+=f'<path transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})" fill="{c}" d="M{-5*s:.1f} 0C{-2*s:.1f} {up*h*.4:.1f} {b*.4:.1f} {up*h*.7:.1f} {b:.1f} {up*h:.1f}C{b*.6+4*s:.1f} {up*h*.6:.1f} {4*s:.1f} {up*h*.3:.1f} {5*s:.1f} 0Z"/>';i+=R.randint(3,8)
  return o
def line(P,c,w=3,close=True):return f'<path d="{d(P,close)}" fill="none" stroke="{c}" stroke-width="{w}"/>'
def star(x,y,r,c):return f'<path fill="{c}" d="M{x} {y-r}Q{x+r*.08} {y-r*.08} {x+r*.62} {y}Q{x+r*.08} {y+r*.08} {x} {y+r}Q{x-r*.08} {y+r*.08} {x-r*.62} {y}Q{x-r*.08} {y-r*.08} {x} {y-r}Z"/>'
def wax(x,y,w,c,seed=4,depth=70):
  # borde de cera que escurre hacia abajo
  R=random.Random(seed);o=f'M{x} {y-3}H{x+w}V{y+8}';p=x+w
  while p>x:
    k=min(R.uniform(24,64),p-x)
    if p-x-k<16:k=p-x
    h=R.uniform(10,depth)*(1 if R.random()>.3 else .35)+8;o+=f'C{p-k*.12:.1f} {y+8+h*.3:.1f} {p-k*.2:.1f} {y+h:.1f} {p-k*.5:.1f} {y+h:.1f}C{p-k*.8:.1f} {y+h:.1f} {p-k*.88:.1f} {y+8+h*.3:.1f} {p-k:.1f} {y+8}';p-=k
  return f'<path fill="{c}" d="{o}Z"/>'
def bell(x,y,s,c,b,rot=0,cord=0):
  h=''.join(f'<path d="M{20+i*4.2} {-16+i*9}C{26+i*3.4} {-8+i*9} {30+i*3} {-6+i*9} {33+i*3.4} {-2+i*9}" stroke="{b}" stroke-width="2.6" fill="none"/>' for i in range(1,8))
  return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 -62V{-62-cord/s}" stroke="{c}" stroke-width="5" stroke-dasharray="9 3"/><circle cy="-55" r="10" fill="none" stroke="{c}" stroke-width="6"/><ellipse cx="4" cy="88" rx="12" ry="14" fill="{c}"/><path fill="{c}" d="M0 -46C38 -46 40 -8 46 24C50 48 62 60 74 74H-74C-62 60 -50 48 -46 24C-40 -8 -38 -46 0 -46Z"/><path d="M-58 58H58M-48 30H48" stroke="{b}" stroke-width="3"/>{h}<path d="M-18 74L-10 50L-20 38L-12 14" stroke="{b}" stroke-width="4" fill="none"/></g>'
