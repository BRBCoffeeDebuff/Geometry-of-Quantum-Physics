"""One-time bandwidth comparison for a spectral projection on the receiver."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm,block_diag
rng=np.random.default_rng(620811)
def observe(H,T,delta,W):
    z=expm(-1j*T*H)[:,0]
    e,V=np.linalg.eigh(H[1:,1:])
    y=V[:,e>=delta-1.e-12]
    w=np.r_[0.,y@(y.conj().T@z[1:])]
    p=np.vdot(w,w).real
    d=1-abs(z[0])**2
    if p>1.e-12:
        w/=np.sqrt(p)
        x=np.vdot(w,H@w).real
        gap=.5*sum(abs(np.linalg.eigvalsh(np.outer(z,z.conj())-np.outer(w,w.conj()))))
        assert x>=delta-1.e-9 and x<=W*gap+1.e-9 and abs(gap-np.sqrt(max(0.,1-p)))<1.e-9
    return p,d

def pair(W,delta):
    g=np.sqrt(W*W-delta**2)/2
    return np.array([[0.,g],[g,delta]])
curve,tests,random,thresholds=[],[],[],[]
for delta in np.linspace(.001,.999,151):
    H=pair(1.,delta)
    p,d=observe(H,np.pi,delta,1.)
    assert abs(p-(1-delta**2))<1.e-9 and abs(d-p)<1.e-9
    early=abs(expm(-1j*H*np.pi/2)[1,0])**2
    assert abs(early-p/2)<1.e-9
    curve.append(dict(offset=delta,late=p,early=early))
for n in [3,6,13,24]:
    for positive in [True,False]:
        slack=[]
        active=0
        for _ in range(200):
            D=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            H=(D+D.conj().T)/2
            H[0,0]=0.
            if positive:
                H[1:,1:]+=np.eye(n-1)*abs(min(0.,np.linalg.eigvalsh(H[1:,1:])[0]))
            H/=np.ptp(np.linalg.eigvalsh(H))
            delta=rng.uniform(.05,.95)
            p,d=observe(H,rng.uniform(.1,25),delta,1.)
            slack.append(1-delta**2-p)
            active+=int(p>1.e-10)
            if positive:
                early=1-abs(expm(-1j*np.pi/2*H)[0,0])**2
                assert p<=early/(early+.5*delta**2)+1.e-9
        assert min(slack)>-1.e-9
        random.append(dict(size=n,positive=positive,launches=len(slack),active=active,slack=min(slack)))
for name,H,T,W in [('saturated',pair(1.,.8),np.pi,1.),
                     ('spectator',block_diag(pair(1.,.8),[10.]),np.pi,1.),
                     ('underreported',pair(2.,.8),np.pi/2,2.),
                     ('resonant plus spectator',block_diag(pair(1.,0.),[10.]),np.pi,1.)]:
    p,d=observe(H,T,.8,W)
    tests.append(dict(case=name,occupied_width=W,departure=d,high=p,ceiling=1-(.8/W)**2,
                      claimed_if_width_one=.36,reported=p))
    if name.startswith('resonant'):
        v=np.sqrt([0.,.9,.1])
        r=abs(v@expm(-1j*T*H)[:,0])**2
        assert abs(v@H@v-1)<1.e-9 and abs(r-.9)<1.e-9 and p==0
        tests.append(dict(case='mixed pointer',occupied_width=W,departure=d,high=p,ceiling=.36,claimed_if_width_one=.36,reported=r))
for D in np.linspace(0,.5,251):
    thresholds.append(dict(early=D,one=.36,two=D/(D+.32)))
save("ceiling-data",curve)
save("ceiling-tests",tests)
save("ceiling-random",random)
save("ceiling-compare",thresholds)
fig,(a,b)=figure('ceiling','When is it worth taking an earlier reading?',size=(10.,3.75))
a.plot([x['offset'] for x in curve],[x['late'] for x in curve],color=blue)
a.plot(.8,.36,'o',color=orange)
a.set(title="Only the later reading",xlabel="Band threshold / occupied width",ylabel="Largest high-band probability",xlim=(0,1),ylim=(0,1.03))
a.text(.76,.32,'36%',ha='right',color=orange)
x=np.array([r['early'] for r in thresholds])
y=np.array([r['two'] for r in thresholds])
b.axhline(.36,color=blue,label="Width alone")
b.plot(x,y,color=orange,label="Using early departure")
b.fill_between(x,0,np.minimum(y,.36),color=green,alpha=.1)
for D,Y in [(.09,.30),(.45,.43)]:
    b.errorbar(D,Y,xerr=.01,yerr=.01,fmt='o',color=green)
b.axvline(.18,color=gray,ls=':',lw=1)
b.set(title="Threshold at 0.8 widths",xlabel="Early departure probability",ylabel="Upper limit on later high-band rate",xlim=(0,.5),ylim=(0,.65))
b.legend(fontsize=8,loc="lower right")
finish(fig,'ceiling')
