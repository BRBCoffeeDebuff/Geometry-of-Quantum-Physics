"""Trace visibility, coherent dark output and the top state of a finite oscillator."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.stats import binom
import mpmath as mp
name='fourthpower'
rng=np.random.default_rng(72021)
def populations(d):
    w=np.exp(-np.arange(d,dtype=float))
    return w/w.sum()
def drive(d):
    b=np.diag(np.sqrt(np.arange(1,d)),1)
    X=(b+b.T)/np.sqrt(2)
    Y=(b-b.T)/np.sqrt(2)/1j
    return X,Y
def circuit(X,Y,s,t):
    return expm(1j*s*X)@expm(1j*t*Y)@expm(-1j*s*X)@expm(-1j*t*Y)
def dark(A,w,z):
    return (abs(A-z*np.eye(len(w)))**2).sum(axis=0)@w/4
def reference(d,h):
    mp.mp.dps=57
    x=mp.matrix(d)
    y=mp.matrix(d)
    for j in range(1,d):
        x[j-1,j]=x[j,j-1]=mp.sqrt(mp.mpf(j)/2)
        y[j-1,j]=-1j*x[j-1,j]
        y[j,j-1]=1j*x[j,j-1]
    w=[mp.exp(-i) for i in range(d)]
    r=mp.eye(d)
    for op in [x,y,-x,-y]:
        mat=op*(1j*h)
        # Independent displacement power series.
        pulse=mp.eye(d)
        term=mp.eye(d)
        for order in range(1,60):
            term=term*mat/order
            pulse+=term
            if mp.norm(term)<mp.mpf('1.e-53'):
                break
        r=r*pulse
    mean=sum(w[i]*r[i,i] for i in range(d))/sum(w)
    fixed=(1-mp.re(mp.exp(1j*h*h)*mean))/2
    best=(1-abs(mean))/2
    return float(fixed/h**4),float(best/h**4)
rows=[]
held=[]
checks=[]
precision=[]
for d in [4,8,16,32,64]:
    X,Y=drive(d)
    I=np.eye(d)
    w=populations(d)
    H=np.diag(np.arange(1,d+1))
    q=X@Y-Y@X
    B=I.copy()
    B[-1,-1]-=d
    assert np.linalg.norm(q-1j*B)<1.e-10
    margin=min(np.linalg.eigvalsh(2*H-A@A)[0] for A in (X,Y))
    assert margin>-1.e-10
    mu=1-d*w[-1]
    fixed=d*d*w[-1]/4
    best=fixed*(1-w[-1])
    assert abs(dark(q,w,1j)-fixed)<1.e-12 and abs(dark(q,w,1j*mu)-best)<1.e-12
    for h in [.25,.125,.0625,.03125,.015625,.0078125,.00390625,.002,.001]:
        L=circuit(X,Y,h,h)
        mean=np.diag(L)@w
        z=mean/abs(mean)
        p=dark(L,w,np.exp(-1j*h*h))
        v=dark(L,w,z)
        ground=dark(L,I[:,0],np.exp(-1j*h*h))
        rows.append(dict(d=d,h=h,top=w[-1],exact_fixed=fixed,ratio_fixed=p/h**4,
          exact_best=best,ratio_best=v/h**4,subtraction=(1-abs(mean))/(2*h**4),
          ground_ratio=ground/h**4,slope=-np.angle(mean)/h**2,expected_slope=mu))
        if d<=8 and h in [.25,.001]:
            f,g=reference(d,mp.mpf(str(h)))
            assert abs(f-p/h**4)+abs(g-v/h**4)<1.e-10
            if h==.001:
                assert max(abs(f/fixed-1),abs(g/best-1))<.01
            precision.append(dict(d=d,h=h,fixed=f,best=g,rel_fixed=f/fixed-1,rel_best=g/best-1))
    for h in [1.,2.,3.]:
        L=circuit(X,Y,h,h)
        back=circuit(Y,X,h,h)
        p=dark(L,w,np.exp(-1j*h*h))
        mean=np.diag(L)@w
        held.append(dict(d=d,h=h,dark=p,visibility=abs(mean),fixed_control=dark(circuit(X,X,h,h),w,np.exp(-1j*h*h)),
               ground=dark(L,I[:,0],np.exp(-1j*h*h)),best=dark(L,w,mean/abs(mean))))
        reverse=np.linalg.norm(L.conj().T-back)
        assert reverse<1.e-10
        assert abs(p-(1-(np.exp(1j*h*h)*mean).real)/2)<1.e-10
        assert abs(held[-1]['fixed_control']-np.sin(h*h/2)**2)<1.e-10
        checks.append(dict(d=d,h=h,CCR=np.linalg.norm(q-1j*B),margin=margin,
           reversal=reverse,unitarity=np.linalg.norm(L.conj().T@L-I)))
        assert checks[-1]['unitarity']<1.e-10
save(name+'-data',rows)
save(name+'-held',held)
save(name+'-precision',precision)
save(name+'-checks',checks)
p8=next(r['dark'] for r in held if r['d']==8 and r['h']==3)
trials=[]
for N in [200,2000]:
    for case,p in [('full',0.),('finite',p8)]:
        y=(rng.random(N)<p).mean()
        se=np.sqrt(p*(1-p)/N)
        assert abs(y-p)<5*se+2/N
        false=binom.sf(N//10-1,N,.01)
        miss=binom.cdf(N//10-1,N,p8-.01)
        trials.append(dict(n=N,case=case,p=p,obs=y,se=se,false=false,miss=miss,
           pass_target=int(max(false,miss)<.001)))
save(name+'-trials',trials)
fig,(ax,bx)=figure(name,'What fourth-order errors reveal',(10.8,4.3))
for d,c in [(4,orange),(8,blue),(16,green),(32,gray)]:
    a=[r for r in rows if r['d']==d]
    ax.loglog([r['h'] for r in a],[r['ratio_best'] for r in a],marker='o',color=c,label=f'{d} levels')
    ax.axhline(a[0]['exact_best'],color=c,ls=':',alpha=.7)
ax.set(xlabel='Side of square',ylabel='Minimum dark probability / side⁴',title='Faithful input exposes each cutoff')
ax.legend(fontsize=8,loc='center right')
for h,c in [(1,green),(2,blue),(3,orange)]:
    sub=[r for r in held if r['h']==h]
    bx.semilogy([r['d'] for r in sub],[r['dark'] for r in sub],marker='o',color=c,label=f'Side {h}')
bx.set(title='Fixed reference on larger loops',xlabel='Oscillator dimension',ylabel='Dark probability',
       xticks=[4,8,16,32,64])
bx.legend(fontsize=8)
finish(fig,name)
