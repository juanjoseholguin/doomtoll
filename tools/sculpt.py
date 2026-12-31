# python tools/sculpt.py [nombre]  -> public/m/*.bin.gz : cada personaje es arcilla de volúmenes fundidos, con huesos y materiales
import numpy as np, json, gzip, sys, os
from skimage.measure import marching_cubes
SK,CA,LE,BR,FU,EW,DK,EM,TE,WX,IR,PT,CB=range(13)
H=['hips','spine','chest','neck','head','sL','eL','hL','sR','eR','hR','tL','kL','fL','tR','kR','fR'];HP=[-1,0,1,2,3,2,5,6,2,8,9,0,11,12,0,14,15]
A=lambda *a:np.array(a,np.float32)
def rotm(r):
    x,y,z=r;cx,sx,cy,sy,cz,sz=np.cos(x),np.sin(x),np.cos(y),np.sin(y),np.cos(z),np.sin(z)
    return (np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])).astype(np.float32)
class P:
    def __init__(s,f,c,R,b,m,k,op):s.f,s.c,s.R,s.b,s.m,s.k,s.op=f,np.array(c,np.float32),R,b,m,k,op
class Clay:
    def __init__(s):s.p=[];s.J={}
    def add(s,f,c,R,b,m,k=.03,op=0):s.p.append(P(f,c,R,b,m,k,op))
    def ell(s,b,m,c,r,k=.03,rot=None,op=0):
        c=A(*c);r=A(*r);M=rotm(rot) if rot else None
        def f(p):
            q=p-c
            if M is not None:q=q@M
            a=np.linalg.norm(q/r,axis=-1);g=np.linalg.norm(q/(r*r),axis=-1);return a*(a-1)/np.maximum(g,1e-5)
        s.add(f,c,float(r.max()),b,m,k,op)
    def cap(s,b,m,a,e,ra,rb,k=.03,op=0):
        a=A(*a);e=A(*e);d=e-a;l=float(d@d)+1e-9
        def f(p):q=p-a;h=np.clip(q@d/l,0,1);return np.linalg.norm(q-h[...,None]*d,axis=-1)-(ra+(rb-ra)*h)
        s.add(f,(a+e)/2,l**.5/2+max(ra,rb),b,m,k,op)
    def box(s,b,m,c,h,r=.01,rot=None,k=.01,op=0):
        c=A(*c);h=A(*h);M=rotm(rot) if rot else None
        def f(p):
            q=p-c
            if M is not None:q=q@M
            q=np.abs(q)-h+r;return np.linalg.norm(np.maximum(q,0),axis=-1)+np.minimum(q.max(-1),0)-r
        s.add(f,c,float(np.linalg.norm(h)),b,m,k,op)
    def rev(s,b,m,c,prof,y0,y1,k=.01,sz=1.,th=0,fold=0,fn=9,op=0): # perfil de revolución r(y)
        c=A(*c);ys=np.linspace(y0,y1,60);R=max(prof(y) for y in ys)+abs(fold)
        pv=np.vectorize(prof,otypes=[np.float32])
        tb=np.array([prof(y) for y in ys],np.float32)
        def f(p):
            q=p-c;y=q[...,1];x=q[...,0];z=q[...,2]/sz;r=np.sqrt(x*x+z*z);w=np.interp(y,ys,tb)
            if fold:w=w+fold*np.sin(np.arctan2(x,z)*fn+np.sin(y*7)*1.3)*np.clip((y1-y)/(y1-y0),0,1)
            d=(r-w)*.75*min(1,sz)
            if th:d=np.abs(d)-th
            return np.maximum(d,np.maximum(y-y1,y0-y))
        s.add(f,c+A(0,(y0+y1)/2,0),float(np.hypot(R,(y1-y0)/2)),b,m,k,op)
    def tor(s,b,m,c,R,r,rot=None,k=.01):
        c=A(*c);M=rotm(rot) if rot else None
        def f(p):
            q=p-c
            if M is not None:q=q@M
            return np.hypot(np.hypot(q[...,0],q[...,2])-R,q[...,1])-r
        s.add(f,c,R+r,b,m,k)
    def lr(s,fn): # dibuja izquierda y refleja a la derecha
        n=len(s.p);fn()
        for q in s.p[n:]:
            f=q.f;c=q.c*A(-1,1,1);b=(q.b[:-1]+'R') if q.b.endswith('L') else q.b
            s.p.append(P((lambda f:lambda p:f(p*A(-1,1,1)))(f),c,q.R,b,q.m,q.k,q.op))
    def field(s,p,ps):
        d=np.full(p.shape[:-1],9.,np.float32)
        for q in ps:
            e=q.f(p);
            if q.op:h=np.maximum(q.k-np.abs(d+e),0)/q.k;d=np.maximum(d,-e)+h*h*q.k*.25
            else:h=np.maximum(q.k-np.abs(d-e),0)/q.k;d=np.minimum(d,e)-h*h*q.k*.25
        return d
    def mesh(s,vx,ps):
        lo=np.min([q.c-q.R for q in ps if not q.op],0)-.05;hi=np.max([q.c+q.R for q in ps if not q.op],0)+.05
        n=np.ceil((hi-lo)/vx).astype(int);ax=[lo[i]+vx*np.arange(n[i]) for i in range(3)];D=np.full(n,9.,np.float32)
        for q in ps:
            m=q.R+.12;i0=np.maximum(((q.c-m-lo)/vx).astype(int),0);i1=np.minimum(((q.c+m-lo)/vx).astype(int)+2,n)
            if (i1<=i0).any():continue
            sl=tuple(slice(a,b) for a,b in zip(i0,i1));g=np.stack(np.meshgrid(*[ax[i][sl[i]] for i in range(3)],indexing='ij'),-1).astype(np.float32);e=q.f(g).astype(np.float32);d=D[sl]
            if q.op:h=np.maximum(q.k-np.abs(d+e),0)/q.k;D[sl]=np.maximum(d,-e)+h*h*q.k*.25
            else:h=np.maximum(q.k-np.abs(d-e),0)/q.k;D[sl]=np.minimum(d,e)-h*h*q.k*.25
        v,t,_,_=marching_cubes(D,0,spacing=(vx,)*3);v=(v+lo).astype(np.float32)
        def grad(v):
            e=vx*.35;g=np.stack([s.field(v+o,ps)-s.field(v-o,ps) for o in (np.eye(3,dtype=np.float32)*e)],-1);return g/np.maximum(np.linalg.norm(g,axis=-1,keepdims=True),1e-6)
        N=grad(v);v=v-N*np.clip(s.field(v,ps),-vx,vx)[:,None]*.8;N=grad(v)
        # orientación
        f=np.cross(v[t[:,1]]-v[t[:,0]],v[t[:,2]]-v[t[:,0]])
        if (f*N[t[:,0]]).sum(-1).mean()<0:t=t[:,::-1]
        return v,N,t
    def save(s,name,parts,bones=H,par=HP,sig=.03,extra={}):
        os.makedirs('public/m',exist_ok=True);out=[];o=0;V0=[]
        VV,NN,TT,SI,SW,MM=[],[],[],[],[],[]
        for vx,sel in parts:
            ps=[q for q in s.p if sel(q)];v,N,t=s.mesh(vx,ps);ds=np.stack([q.f(v) for q in ps if not q.op],-1);un=[q for q in ps if not q.op]
            mat=np.array([q.m for q in un])[ds.argmin(-1)];bi=np.array([bones.index(q.b) for q in un]);w=np.zeros((len(v),len(bones)),np.float32)
            for b in set(bi.tolist()):w[:,b]=np.exp(-np.maximum(ds[:,bi==b].min(-1),-.02)/sig)
            ix=np.argsort(-w,-1)[:,:4];ww=np.take_along_axis(w,ix,-1);ww/=ww.sum(-1,keepdims=True)
            if ix.shape[1]<4:k=4-ix.shape[1];ix=np.pad(ix,((0,0),(0,k)));ww=np.pad(ww,((0,0),(0,k)))
            VV.append(v);NN.append(N);TT.append(t+o);SI.append(ix);SW.append(ww);MM.append(mat);o+=len(v)
        v=np.concatenate(VV);t=np.concatenate(TT);sc=32000/np.abs(v).max();ww=np.round(np.concatenate(SW)*255).astype(np.uint8);ww[:,0]+=(255-ww.astype(int).sum(-1)).astype(np.uint8)
        blob=[(v*sc).astype('<i2').tobytes(),np.clip(np.concatenate(NN)*127,-127,127).astype('i1').tobytes(),np.concatenate(SI).astype('u1').tobytes(),ww.tobytes(),np.concatenate(MM).astype('u1').tobytes()]
        head=json.dumps(dict(n=len(v),i=int(t.size),sc=float(sc),bones=bones,par=par,J=[[float(x) for x in s.J[b]] for b in bones],**extra)).encode();head+=b' '*(-(len(head)+4)%4)
        raw=np.uint32(len(head)).tobytes()+head+t.astype('<u4').tobytes()+b''.join(blob);open(f'public/m/{name}.bin','wb').write(gzip.compress(raw,9));print(name,len(v),'v',t.size//3,'t',os.path.getsize(f'public/m/{name}.bin')//1024,'KB')
def human(c,hip=1.02,sp=.14,ch=.18,nk=.30,hd=.10,sx=.23,ua=.31,fa=.29,tx=.115,th=.47,sh=.45,arm=.62):
    J=c.J;J['hips']=A(0,hip,0);J['spine']=J['hips']+A(0,sp,0);J['chest']=J['spine']+A(0,ch,-.01);J['neck']=J['chest']+A(0,nk,-.02);J['head']=J['neck']+A(0,hd,.02)
    J['sL']=J['chest']+A(sx,nk-.08,-.01);d=A(np.sin(arm),-np.cos(arm),0);J['eL']=J['sL']+d*ua;J['hL']=J['eL']+d*fa;J['tL']=J['hips']+A(tx,-.05,0);J['kL']=J['tL']+A(.02,-th,.012);J['fL']=J['kL']+A(.01,-sh,-.012)
    for b in 'sehtkf':J[b+'R']=J[b+'L']*A(-1,1,1)
    return J
def fist(c,u=1.,m=SK):
    h=c.J['hL'];d=c.J['hL']-c.J['eL'];d=d/np.linalg.norm(d);s=np.array([d[1],-d[0],0]);g=lambda a,b,z:h+d*a*u+s*b*u+A(0,0,z*u)
    c.ell('hL',m,g(.05,0,0),(.042*u,.052*u,.046*u),.025)
    for i in range(4):
        z=.036-i*.024;c.cap('hL',m,g(.085,.012,z),g(.10,-.022,z),.0155*u,.0145*u,.008);c.cap('hL',m,g(.10,-.022,z),g(.062,-.045,z),.0145*u,.013*u,.007)
    c.cap('hL',m,g(.03,-.005,.045),g(.075,-.042,.05),.017*u,.014*u,.012)
def dagra():
    c=Clay();J=human(c);p=lambda b,x,y,z:J[b]+A(x,y,z);m=SK
    c.ell('hips',CA,p('hips',0,-.02,0),(.185,.13,.14),.03);c.ell('spine',m,p('spine',0,.03,.0),(.138,.19,.108),.06)
    c.ell('chest',m,p('chest',0,.10,-.005),(.225,.20,.145),.06)
    def L():
        c.ell('chest',m,p('chest',.10,.11,.10),(.105,.085,.065),.03);c.ell('chest',m,p('chest',.17,.05,-.05),(.085,.18,.085),.04)
        c.cap('chest',m,p('chest',.04,.29,-.03),p('chest',.21,.23,-.03),.068,.062,.05)
        for y,x in((-.05,.045),(.03,.048),(.105,.05)):c.ell('spine',m,p('spine',x,y,.10),(.045,.035,.028),.014)
        c.ell('spine',m,p('spine',.105,.02,.01),(.040,.12,.07),.03)
        d=(J['eL']-J['sL'])/np.linalg.norm(J['eL']-J['sL']);s=A(d[1],-d[0],0);a=lambda b,t,o,z:J[b]+d*t+s*o+A(0,0,z)
        c.ell('sL',m,a('sL',.02,-.01,0),(.088,.10,.092),.04,(0,0,.62));c.cap('sL',m,J['sL'],J['eL'],.062,.052,.04);c.ell('sL',m,a('sL',.17,.0,.035),(.058,.115,.058),.03,(0,0,.62));c.ell('sL',m,a('sL',.16,0,-.04),(.056,.12,.055),.03,(0,0,.62))
        c.cap('eL',m,J['eL'],J['hL'],.055,.04,.03);c.ell('eL',m,a('eL',.085,0,.004),(.066,.11,.062),.03,(0,0,.62))
        c.cap('eL',LE,a('eL',.115,0,0),a('eL',.255,0,0),.066,.053,.008)
        for t in(.12,.185,.25):c.tor('eL',BR,a('eL',t,0,0),.062-.05*(t-.12),.0095,(0,0,.62+0),.004)
        c.cap('tL',m,J['tL'],J['kL'],.115,.075,.05);c.ell('tL',m,p('tL',.02,-.17,.035),(.095,.19,.085),.04);c.ell('tL',m,p('tL',.0,-.17,-.045),(.085,.18,.075),.04)
        c.ell('kL',m,p('kL',0,0,.02),(.062,.066,.058),.03);c.cap('kL',m,J['kL'],J['fL'],.062,.046,.03);c.ell('kL',m,p('kL',.005,-.13,-.035),(.07,.13,.062),.03)
        # botas de piel con greba
        c.cap('kL',LE,p('kL',.004,-.12,0),p('kL',.01,-.42,-.01),.083,.066,.012);c.ell('kL',BR,p('kL',.0,-.20,.045),(.062,.17,.05),.01);c.ell('kL',BR,p('kL',0,-.02,.055),(.062,.07,.042),.012)
        for i in range(11):
            a2=i/11*6.283;c.ell('kL',FU,p('kL',.092*np.sin(a2),-.115+.012*np.sin(i*4.),.09*np.cos(a2)-.005),(.034,.055,.034),.02,(.35*np.cos(a2),0,-.35*np.sin(a2)))
        c.cap('fL',LE,p('fL',0,-.015,-.03),p('fL',.012,-.035,.15),.062,.052,.03);c.ell('fL',BR,p('fL',.013,-.03,.165),(.055,.042,.05),.008)
        fist(c,1.18)
        # tiras de la falda
        for i,x in enumerate((.05,.125,.185)):
            z=.13-.35*x;c.box('tL',LE,p('hips',x,-.20-.02*i,z),(.034,.15,.016),.012,(-.10,.5*x*2,.06*i),.006);c.ell('tL',BR,p('hips',x+.004*i,-.31-.02*i,z+.028),(.02,.02,.014),.004)
            c.box('tL',FU,p('hips',x,-.19,-.10+.25*x),(.05,.16,.03),.02,(.10,0,.05*i),.02)
    c.lr(L)
    c.box('hips',FU,p('hips',0,-.24,.135),(.06,.21,.02),.016,(-.06,0,0),.012);c.box('hips',FU,p('hips',0,-.24,-.13),(.09,.22,.03),.02,(.06,0,0),.02)
    c.rev('hips',LE,p('hips',0,.06,0),lambda y:.183+.006*np.cos(y*40),-.045,.05,.008,.76);c.tor('hips',BR,p('hips',0,.06,.148),.062,.017,(1.57,0,0),.006);c.ell('hips',BR,p('hips',0,.06,.15),(.03,.03,.02),.01)
    # peto de cuero cruzado y cinta del pecho
    for k in(-1,1):
        c.ell('chest',LE,p('chest',.088*k,.088,.112),(.104,.092,.088),.028);c.ell('chest',BR,p('chest',.090*k,.062,.146),(.070,.050,.052),.008)
    c.rev('spine',LE,p('spine',0,.10,0),lambda y:.166+.10*np.clip(y,0,1),-.05,.09,.01,.78)
    c.ell('chest',LE,p('chest',0,.095,.006),(.232,.095,.155),.012);c.box('chest',LE,p('chest',-.02,.10,.0),(.034,.30,.178),.03,(0,0,.75),.01)
    c.ell('chest',BR,p('chest',.0,.115,.168),(.045,.05,.02),.008)
    # cuello de piel de jabalí
    for i in range(26):
        a2=i/26*6.283;r=.175;c.ell('chest',FU,p('chest',(r+.045*abs(np.sin(a2)))*np.sin(a2),.275-.055*np.cos(a2)+.016*np.sin(i*5.),.135*np.cos(a2)-.03),(.047,.085,.045),.022,(.9*np.cos(a2),0,-.95*np.sin(a2)))
    # hombrera de bronce (derecha) con colmillos
    s=J['sR'];c.ell('sR',BR,s+A(-.02,.045,0),(.135,.10,.135),.008,(0,0,.45));c.ell('sR',BR,s+A(-.055,-.015,0),(.128,.075,.128),.006,(0,0,.75))
    for a2 in(-.7,0,.7):
        q=s+A(-.05,.115,.10*np.sin(a2)*1.1);c.cap('sR',TE,q,q+A(-.055,.06,0),.024,.015,.01);c.cap('sR',TE,q+A(-.055,.06,0),q+A(-.06,.125,0),.015,.004,.01)
    # cabeza
    h=J['head'];q=lambda x,y,z:h+A(x,y,z);c.cap('neck',m,p('neck',0,-.06,-.01),p('neck',0,.12,.02),.082,.075,.03)
    c.ell('head',m,q(0,.115,-.005),(.088,.115,.105),.02);c.ell('head',m,q(0,.044,.036),(.056,.066,.066),.035);c.ell('head',m,q(0,-.005,.075),(.034,.026,.028),.025)
    c.cap('head',m,q(0,.115,.092),q(0,.066,.118),.012,.0175,.012);c.ell('head',m,q(0,.022,.098),(.03,.010,.014),.008);c.ell('head',PT,q(0,.029,.102),(.026,.0062,.011),.005);c.ell('head',PT,q(0,.016,.101),(.023,.0068,.011),.005)
    def F():
        c.cap('head',m,q(.012,.128,.099),q(.062,.140,.074),.013,.011,.012);c.ell('head',m,q(.052,.062,.062),(.028,.022,.028),.025);c.ell('head',m,q(.017,.064,.105),(.013,.010,.012),.008);c.cap('head',m,q(.056,.022,.03),q(.018,-.010,.068),.018,.016,.02)
        c.ell('head',EW,q(.034,.102,.082),(.0185,.0125,.0145),.002);c.ell('head',DK,q(.032,.102,.0935),(.0068,.0085,.0055),.001);c.cap('head',FU,q(.014,.123,.110),q(.058,.137,.090),.0075,.0045,.003)
        c.ell('head',m,q(.09,.085,-.005),(.013,.032,.022),.008);c.tor('head',BR,q(.096,.035,.0),.018,.005,(0,0,1.57),.002)
    c.lr(F);c.box('head',PT,q(0,.098,.080),(.088,.013,.034),.012,None,.002)
    # melena y trenza gruesa
    c.ell('head',FU,q(0,.165,-.03),(.108,.095,.115),.012);c.ell('head',FU,q(0,.09,-.075),(.135,.16,.085),.03)
    for i in range(15):
        a2=(i-7)*.27;r0=.118;c.cap('head',FU,q(r0*np.sin(a2),.17,-.02-.075*np.cos(a2)),q((.175+.02*(i%2))*np.sin(a2),-.10-.05*(i%3),-.045-.115*np.cos(a2)),.036,.016,.012)
    for i in range(9):
        a2=(i-4)*.36;c.cap('head',FU,q(.05*np.sin(a2),.235,-.01),q(.115*np.sin(a2),.15,-.05-.03*np.cos(a2)),.03,.026,.012)
    c.lr(lambda:(c.cap('head',FU,q(.075,.17,.045),q(.10,.02,.03),.022,.017,.01),c.cap('head',FU,q(.10,.02,.03),q(.118,-.20,.085),.022,.013,.008),c.ell('head',BR,q(.103,-.06,.043),(.02,.013,.02),.002)))
    for i in range(9):
        y=.05-i*.066;w=.052-.0028*i;z=-.135-.035*np.sin(min(i,6)*.5);b='head' if i<3 else 'chest';c.ell(b,FU,q(.016*(-1)**i,y,z),(w,.045,w*.8),.012,(0,0,.45*(-1)**i))
    c.tor('chest',BR,q(0,-.50,-.150),.030,.012,None,.004);c.ell('chest',FU,q(0,-.56,-.150),(.032,.065,.03),.01)
    hh=lambda r:r.b=='head' or r.b=='neck';c.save('dagra',[(.0125,lambda r:not hh(r)),(.0072,hh)])
def wick():
    c=Clay();B=['base','body','top','aL','aR','lL','lR'];J=c.J;J.update(base=A(0,.16,0),body=A(0,.24,0),top=A(0,.40,0),aL=A(.075,.33,0),aR=A(-.075,.33,0),lL=A(.04,.15,0),lR=A(-.04,.15,0))
    c.rev('body',WX,(0,0,0),lambda y:.083+.022*np.exp(-(y-.14)*22)+.004*np.sin(y*60),.13,.43,.02);c.ell('top',WX,(0,.425,0),(.088,.03,.088),.015);c.ell('top',WX,(0,.45,0),(.055,.03,.055),.02,None,1)
    for i in range(9):
        a=i*.7;l=.04+.13*abs(np.sin(i*2.7));c.cap('top',WX,(.082*np.sin(a),.425,.082*np.cos(a)),(.095*np.sin(a),.42-l,.095*np.cos(a)),.018,.021,.014)
    c.cap('top',DK,(0,.42,0),(.006,.49,.004),.007,.006,.002)
    def F():
        c.ell('top',EW,(.034,.325,.085),(.027,.036,.02),.002);c.ell('top',DK,(.030,.322,.1035),(.0115,.016,.006),.001);c.cap('top',WX,(.012,.366,.092),(.062,.375,.072),.011,.009,.006)
        c.cap('aL',WX,(.078,.33,0),(.135,.26,.02),.017,.014,.01);c.cap('aL',WX,(.135,.26,.02),(.15,.22,.075),.014,.012,.008)
        for k in range(3):c.cap('aL',WX,(.15,.22,.075),(.15+.02*(k-1),.205,.108),.010,.007,.004)
        c.cap('lL',WX,(.042,.15,0),(.048,.03,.005),.024,.019,.012);c.ell('lL',WX,(.05,.016,.03),(.026,.017,.045),.01)
    c.lr(F);c.ell('top',WX,(0,.29,.095),(.017,.015,.024),.01);c.ell('body',DK,(0,.247,.084),(.034,.013,.014),.004);c.box('body',TE,(.0,.253,.094),(.02,.005,.004),.002,None,.001)
    c.save('wick',[(.0062,lambda r:1)],B,[-1,0,1,1,1,0,0],.012)
def snuffer():
    c=Clay();J=human(c,1.12,.16,.2,.28,.12,.17,.36,.36,.08,.52,.50,.4);p=lambda b,x,y,z:J[b]+A(x,y,z)
    c.rev('hips',CA,(0,0,0),lambda y:.13+.24*np.clip((1.0-y)/1.0,0,1)**1.4+.01*np.sin(y*21),.06,1.25,.05,.85,0,.03,9);c.rev('chest',CA,(0,0,-.01),lambda y:.15+.05*np.sin((y-1.2)*4),1.15,1.72,.08,.75,0,.012,7)
    c.ell('chest',CB,p('chest',0,.24,-.02),(.23,.13,.17),.03)
    for i in range(14):
        a=i/14*6.283;c.cap('chest',CB,p('chest',.20*np.sin(a),.22,.15*np.cos(a)-.02),p('chest',.26*np.sin(a),-.02-.12*abs(np.sin(i*2.3)),.19*np.cos(a)-.02),.045,.014,.03)
    def L():
        c.cap('sL',CA,J['sL'],J['eL'],.062,.062,.05);c.cap('eL',CA,J['eL'],J['eL']+(J['hL']-J['eL'])*.75,.062,.115,.04);c.cap('eL',SK,J['eL'],J['hL'],.03,.024,.01)
        h=J['hL'];d=(J['hL']-J['eL'])/.36;c.ell('hL',SK,h+d*.03,(.03,.04,.04),.02)
        for i in range(4):z=.036-i*.024;a=h+d*.06+A(0,0,z);b=a+d*.07+A(.012,0,z*.3);c.cap('hL',SK,a,b,.0115,.010,.006);c.cap('hL',SK,b,b+d*.055+A(-.03,0,0),.010,.004,.005)
        c.cap('fL',LE,p('fL',0,-.02,0),p('fL',0,-.05,.2),.05,.03,.03);c.cap('kL',CA,J['kL'],J['fL'],.05,.04,.02)
    c.lr(L)
    # capirote de bronce: apagavelas
    h=J['head'];c.rev('head',BR,h,lambda y:.205-.165*np.clip((y+.10)/.62,0,1)**.8+.02*np.exp(-(y+.10)*45),-.12,.52,.01,1.,.012);c.ell('head',BR,h+A(0,.545,0),(.036,.036,.036),.02)
    for y in(-.085,.10,.27):c.tor('head',BR,h+A(0,y,0),.205-.165*((y+.10)/.62)**.8,.011,None,.005)
    c.tor('head',BR,h+A(-.215,.02,0),.055,.014,(1.57,0,0),.008);c.box('head',DK,h+A(0,.035,.172),(.085,.013,.05),.01,(-.22,0,0),.002)
    c.lr(lambda:c.ell('head',EM,h+A(.036,.035,.176),(.017,.008,.05),.002));c.ell('head',DK,h+A(0,-.09,0),(.16,.05,.16),.02)
    c.save('snuffer',[(.0145,lambda r:1)],sig=.045)
def muffler():
    c=Clay();J=human(c,.52,.11,.14,.24,.06,.20,.26,.27,.12,.22,.21,.7);p=lambda b,x,y,z:J[b]+A(x,y,z);m=SK
    c.ell('hips',CA,p('hips',0,0,0),(.19,.13,.16),.05);c.ell('spine',m,p('spine',0,.03,.03),(.20,.17,.18),.06);c.ell('chest',m,p('chest',0,.06,-.02),(.21,.17,.16),.07)
    c.rev('hips',CA,p('hips',0,-.1,0),lambda y:.20+.03*np.sin(y*30),-.12,.08,.03,.85,0,.02,8)
    def L():
        c.cap('sL',m,J['sL'],J['eL'],.062,.05,.05);c.cap('eL',m,J['eL'],J['hL'],.055,.045,.03);c.cap('eL',CB,J['eL']+(J['hL']-J['eL'])*.35,J['hL'],.062,.06,.012);fist(c,1.5)
        c.cap('tL',m,J['tL'],J['kL'],.08,.062,.04);c.cap('kL',m,J['kL'],J['fL'],.06,.042,.03);c.ell('fL',m,p('fL',.01,-.035,.05),(.06,.035,.12),.03)
        for i in(-1,0,1):c.ell('fL',m,p('fL',.01+.036*i,-.04,.15),(.021,.022,.035),.012)
    c.lr(L);h=J['head'];q=lambda x,y,z:h+A(x,y,z)
    c.ell('head',m,q(0,.13,.02),(.20,.165,.18),.03);c.ell('head',m,q(0,.05,.08),(.16,.10,.13),.05);c.cap('head',m,q(0,.13,.17),q(0,.085,.30),.042,.028,.03)
    def F():
        c.ell('head',EW,q(.082,.165,.158),(.055,.048,.042),.003);c.ell('head',DK,q(.070,.160,.197),(.014,.026,.012),.001);c.cap('head',m,q(.02,.195,.205),q(.15,.235,.14),.026,.02,.015)
        c.cap('head',m,q(.16,.13,0),q(.33,.21,-.05),.055,.045,.04);c.cap('head',m,q(.33,.21,-.05),q(.47,.33,-.09),.045,.008,.04);c.cap('head',PT,q(.20,.15,.045),q(.40,.28,-.03),.026,.010,.01)
    c.lr(F)
    # trapos que le tapan la boca
    for i,(y,r) in enumerate(((.035,.19),(-.005,.18),(-.04,.165))):c.tor('head',CB,q(0,y,.045),r-.035,.036,(.12*(-1)**i,0,.10*(-1)**i),.012)
    c.cap('head',CB,q(.02,.0,-.13),q(.10,-.10,-.27),.035,.022,.02);c.cap('head',CB,q(-.02,0,-.13),q(-.06,-.15,-.24),.035,.018,.02)
    for i in range(7):c.ell('head',FU,q(.05*(i-3)*.6,.28+.02*np.cos(i*2),-.03-.02*(i%3)),(.018,.05,.018),.02,(-.3,0,-.2*(i-3)))
    c.save('muffler',[(.013,lambda r:1)],sig=.035)
def ladle():
    c=Clay();J=human(c,.9,.35,.45,.55,.05,.95,.85,.8,.4,.4,.3,.55);p=lambda b,x,y,z:J[b]+A(x,y,z);m=SK
    c.ell('hips',CA,p('hips',0,0,0),(1.15,.85,.95),.2);c.ell('spine',m,p('spine',0,.1,.05),(1.15,.85,.95),.3);c.ell('chest',m,p('chest',0,.15,0),(1.05,.65,.8),.3);c.ell('chest',CB,p('chest',0,-.35,.18),(.98,.85,.86),.06)
    h=J['head'];q=lambda x,y,z:h+A(x,y,z)
    c.ell('head',m,q(0,.22,.12),(.92,.50,.74),.15);c.ell('jaw',m,q(0,-.10,.20),(.88,.36,.74),.10);J['jaw']=q(0,.02,-.35)
    # boca de sapo con dientes
    c.ell('jaw',DK,q(0,.045,.42),(.74,.085,.52),.03,None,1);c.ell('head',PT,q(0,.02,.30),(.72,.07,.50),.01)
    for i in range(11):
        a=(i-5)*.235;s=1+.5*(i%3==0);c.cap('head',TE,q(.72*np.sin(a),.115,.13+.72*np.cos(a)),q(.70*np.sin(a),.115-.085*s,.15+.72*np.cos(a)),.048,.012,.01)
        if i%2:c.cap('jaw',TE,q(.70*np.sin(a+.1),-.03,.13+.70*np.cos(a+.1)),q(.69*np.sin(a+.1),.09,.14+.70*np.cos(a+.1)),.05,.012,.01)
    def L():
        c.ell('head',m,q(.46,.60,.38),(.27,.25,.25),.08);c.ell('head',EW,q(.475,.62,.47),(.215,.20,.19),.004);c.ell('head',DK,q(.45,.615,.645),(.105,.036,.03),.002);c.ell('head',m,q(.47,.745,.50),(.25,.10,.22),.03,(.2,0,-.25))
        c.ell('head',m,q(.09,.33,.84),(.055,.045,.05),.03);c.ell('head',DK,q(.09,.335,.885),(.024,.02,.02),.01)
        c.cap('sL',CA,J['sL'],J['eL'],.33,.26,.15);c.cap('eL',m,J['eL'],J['hL'],.23,.17,.1);u=J['hL'];d=(J['hL']-J['eL'])/.8;c.ell('hL',m,u+d*.1,(.21,.22,.20),.08)
        for i in range(4):z=.19-i*.125;a=u+d*.22+A(0,0,z);c.cap('hL',m,a,a+d*.17+A(-.05,0,0),.072,.06,.03);c.cap('hL',m,a+d*.17+A(-.05,0,0),a+d*.17+A(-.20,.10,0),.06,.07,.03)
        rs=np.random.RandomState(4)
        for i in range(26):
            th=rs.uniform(.2,2.9);ph=rs.uniform(.1,1.4);r=rs.uniform(.03,.075);c.ell('head',m,q(.90*np.sin(th)*np.sin(ph),.24+.48*np.cos(ph)*.98,.10+.70*np.cos(th)*np.sin(ph)),(r,r,r),.05)
    c.lr(L)
    # cofia
    for i in range(16):
        a=i/16*6.283;c.ell('head',CB,q(.50*np.sin(a),.80+.02*np.sin(i*3),-.10+.42*np.cos(a)),(.13,.10,.13),.06)
    c.ell('head',CB,q(0,.95,-.12),(.50,.32,.44),.08)
    c.save('ladle',[(.036,lambda r:r.b not in('head','jaw')),(.026,lambda r:r.b in('head','jaw'))],H+['jaw'],HP+[4],.10)
def hush():
    c=Clay();J=human(c,.6,.6,.7,.95,.35,1.15,1.35,1.35,.4,.5,.4,.55);p=lambda b,x,y,z:J[b]+A(x,y,z);m=SK
    c.rev('spine',CA,(0,0,0),lambda y:1.05+.25*np.cos(y*1.3),-.4,2.0,.2,.7,0,.09,11);c.ell('chest',CA,p('chest',0,.35,0),(1.25,.8,.75),.3)
    for i in range(5):c.lr(lambda:c.cap('chest',TE,p('chest',.10,.55-.22*i,.70-.02*i),p('chest',.75-.05*i,.42-.24*i,.42),.06,.035,.03))
    for i in range(22):
        a=i/22*6.283;c.cap('chest',FU,p('chest',.95*np.sin(a),.85,.55*np.cos(a)-.05),p('chest',1.35*np.sin(a),.55+.25*np.sin(i*2.7),.85*np.cos(a)-.05),.16,.03,.09)
    h=J['head'];q=lambda x,y,z:h+A(x,y,z);c.cap('neck',m,p('neck',0,-.3,0),p('neck',0,.4,.05),.26,.22,.1)
    c.ell('head',m,q(0,.50,.0),(.44,.58,.48),.08);c.ell('head',m,q(0,.10,.16),(.30,.36,.30),.12);c.cap('head',m,q(0,.56,.43),q(0,.24,.66),.07,.055,.06);c.cap('head',m,q(0,.24,.66),q(0,.14,.62),.055,.03,.04)
    c.ell('head',DK,q(0,-.005,.40),(.25,.022,.09),.01)
    for i in range(8):
        x=(i-3.5)*.062;c.cap('head',IR,q(x-.015,.065,.425-.5*x*x),q(x+.02,-.075,.415-.5*x*x),.012,.012,.003)
    def L():
        c.ell('head',m,q(.19,.44,.40),(.135,.11,.10),.06,None,1);c.ell('head',EW,q(.185,.435,.345),(.085,.062,.06),.004);c.ell('head',EM,q(.178,.432,.392),(.030,.042,.02),.002);c.cap('head',m,q(.05,.56,.47),q(.34,.66,.30),.055,.045,.05)
        c.ell('head',m,q(.28,.22,.24),(.12,.10,.14),.07);c.ell('head',m,q(.27,.06,.28),(.09,.16,.10),.06,None,1);c.cap('head',m,q(.42,.42,-.02),q(.72,.62,-.16),.10,.02,.08)
        c.cap('sL',CA,J['sL'],J['eL'],.33,.20,.2);c.cap('eL',m,J['eL'],J['hL'],.15,.11,.08);c.cap('eL',CA,J['eL'],J['eL']+(J['hL']-J['eL'])*.55,.24,.38,.1);u=J['hL'];d=(J['hL']-J['eL'])/1.35;c.ell('hL',m,u+d*.18,(.20,.27,.24),.1)
        for i in range(4):
            z=.24-i*.16;a=u+d*.36+A(0,0,z);b=a+d*.36+A(.04,0,z*.4);e=b+d*.30+A(-.10,0,0);c.cap('hL',m,a,b,.072,.058,.04);c.ell('hL',m,b,(.075,.075,.075),.03);c.cap('hL',m,b,e,.056,.04,.03);c.cap('hL',TE,e,e+d*.20+A(-.09,0,0),.04,.006,.015)
        a=u+d*.12+A(-.02,0,.24);c.cap('hL',m,a,a+d*.26+A(-.10,0,.14),.07,.05,.04);c.cap('hL',TE,a+d*.26+A(-.10,0,.14),a+d*.42+A(-.18,0,.16),.04,.006,.015)
        for k in(.25,.65):c.tor('hL',BR,u+d*(.36+k*.36)+A(.02,0,.24-.16+.02),.075,.02,(0,0,.55),.004)
    c.lr(L)
    # corona de badajos robados
    c.tor('head',BR,q(0,.80,-.02),.44,.055,(.05,0,0),.01);c.tor('head',BR,q(0,.90,-.02),.42,.03,(.05,0,0),.01)
    for i in range(9):
        a=(i-4)*.69;x,z=.45*np.sin(a),.45*np.cos(a)-.02;hh=.55+.42*(i%2==0)-.03*abs(i-4);c.cap('head',BR,q(x,.82,z),q(x*1.12,.82+hh,z*1.12),.035,.03,.02);c.ell('head',BR,q(x*1.14,.86+hh,z*1.14),(.085,.115,.085),.03);c.cap('head',BR,q(x*1.15,.94+hh,z*1.15),q(x*1.17,1.06+hh,z*1.17),.035,.012,.02)
    c.save('hush',[(.045,lambda r:r.b not in('head','hL','hR')),(.026,lambda r:r.b in('head','hL','hR'))],sig=.09)
def props():
    c=Clay();c.J['r']=A(0,0,0) # Doomtoll: badajo. Mango en y, cabeza arriba
    c.cap('r',BR,(0,-.55,0),(0,.62,0),.021,.034,.02);c.ell('r',BR,(0,.80,0),(.145,.19,.145),.05);c.cap('r',BR,(0,.92,0),(0,1.10,0),.075,.035,.05);c.ell('r',BR,(0,1.12,0),(.05,.05,.05),.02);c.tor('r',BR,(0,.80,0),.143,.018,None,.008);c.tor('r',BR,(0,.63,0),.045,.02,None,.01);c.tor('r',BR,(0,.70,0),.095,.012,None,.006)
    c.tor('r',BR,(0,-.62,0),.062,.018,(1.57,0,0),.012)
    for i in range(15):c.tor('r',LE,(0,-.42+i*.036,0),.026,.014,(.18,0,0),.006)
    c.save('toll',[(.0095,lambda r:1)],['r'],[-1])
    c=Clay();c.J.update(r=A(0,0,0),b=A(0,1.86,0)) # piedra con campana
    c.box('r',IR,(-.62,1.0,0),(.17,1.08,.19),.06,(0,0,.05),.05);c.box('r',IR,(.62,1.0,0),(.17,1.08,.19),.06,(0,0,-.05),.05);c.box('r',IR,(0,2.12,0),(.98,.17,.23),.06,(0,0,.02),.04);c.ell('r',IR,(0,.05,0),(1.05,.16,.5),.08);c.ell('r',IR,(0,2.33,0),(.35,.12,.18),.08)
    pr=lambda y:.25+.17*np.exp(-(y+.52)*7)-.10*np.clip((y-.08)/.2,0,1)**2
    c.rev('b',BR,(0,1.62,0),pr,-.52,.26,.02);c.rev('b',DK,(0,1.62,0),lambda y:pr(y)-.05,-.60,.12,.01,1.,0,0,9,1);c.tor('b',BR,(0,1.18,0),.375,.022,None,.01);c.tor('b',BR,(0,1.30,0),.31,.014,None,.006);c.tor('b',BR,(0,1.74,0),.255,.014,None,.006);c.tor('b',BR,(0,1.93,0),.06,.02,(1.57,0,0),.01)
    c.save('stone',[(.019,lambda r:1)],['r','b'],[-1,0],.02)
    c=Clay();c.J['r']=A(0,0,0);c.cap('r',LE,(0,-.95,0),(0,1.05,0),.021,.021,.01)
    pts=[(0,1.05),(.03,1.22),(.16,1.33),(.30,1.27),(.33,1.13),(.25,1.04)]
    for a,b in zip(pts,pts[1:]):c.cap('r',IR,(a[0],a[1],0),(b[0],b[1],0),.026,.02,.015)
    c.tor('r',BR,(0,1.02,0),.03,.014,None,.006);c.save('hook',[(.011,lambda r:1)],['r'],[-1])
    c=Clay();c.J['r']=A(0,0,0);c.cap('r',LE,(0,-1.4,0),(0,1.3,0),.07,.055,.02);c.ell('r',IR,(0,1.55,.12),(.46,.36,.46),.06);c.ell('r',IR,(0,1.72,.20),(.40,.34,.40),.03,None,1);c.save('spoon',[(.026,lambda r:1)],['r'],[-1])
    c=Clay();c.J['r']=A(0,0,0);c.cap('r',LE,(0,-.42,0),(0,.35,0),.026,.034,.01)
    for i in range(12):a=i*2.4;c.ell('r',CB,(.07*np.sin(a),.42+.06*np.cos(i*1.7),.07*np.cos(a)),(.09,.10,.09),.03)
    c.tor('r',LE,(0,.33,0),.05,.018,None,.01);c.save('club',[(.0115,lambda r:1)],['r'],[-1])
F=dict(dagra=dagra,wick=wick,snuffer=snuffer,muffler=muffler,ladle=ladle,hush=hush,props=props)
for n in(sys.argv[1:] or F):F[n]()
