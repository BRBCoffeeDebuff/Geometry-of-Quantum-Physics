"""Local energy and report comparison by a controlled phase on the same probe."""
from itertools import product
from math import ceil, log
import numpy as np
from scipy.special import i0, sici
from scipy.stats import poisson
from common import save

RULES=['capture','pad swap','label swap','both swapped','hidden','split',
       'borrowed','powered shift','lost label','dephasing','spoofed control']


def devices(n,name):
    label=n.copy()
    pad=n.astype(float)
    visibility=1.
    if name in ('label swap','both swapped'):
        label=label[:,::-1]
    if name in ('pad swap','both swapped'):
        pad=pad[:,::-1]
    elif name in ('hidden','spoofed control'):
        pad*=0
    elif name=='split':
        pad[:]=n.sum(axis=1)[:,None]/2
    elif name=='powered shift':
        pad[:,0]+=8
    elif name=='dephasing':
        visibility=.96
    # Borrowed capture stores the proper amount but an external supply pays it.
    return label,pad,visibility


def averaged(n,name):
    j,y,v=devices(n,name)
    if name=='spoofed control':
        y=j
    x=n-j
    z=y-j
    separate=v*np.prod(np.sinc(x)*np.sinc(z),axis=1)
    common=v*np.sinc(x.sum(axis=1))*np.sinc(z.sum(axis=1))
    if name=='lost label':
        return np.ones(len(n)),np.ones(len(n))
    return (1-separate)/2,(1-common)/2


def sums():
    rows=[]
    for a,b in [(.5,.5),(.25,.75)]:
        eq=np.exp(-a-b)*i0(2*np.sqrt(a*b))
        for L in [3,6,12,24]:
            n=np.array(list(product(range(L),repeat=2)))
            w=poisson.pmf(n[:,0],a)*poisson.pmf(n[:,1],b)
            for name in RULES:
                x,c=averaged(n,name)
                val=w@x
                target={'capture':0.,'pad swap':(1-eq)/2,'label swap':(1-eq)/2,
                        'both swapped':(1-eq)/2,'hidden':(1-np.exp(-a-b))/2,
                        'borrowed':0.,'powered shift':.5,'lost label':1.,
                        'dephasing':.02,'spoofed control':0.}.get(name)
                if L==24 and target is not None:
                    assert abs(val-target)<1e-9
                rows.append(dict(a=a,b=b,cutoff=L,rule=name,probability=val,
                                 common=w@c,analytic=target if target is not None else "",
                                 omitted=1-w.sum()))
    save("local-data",rows)


def interfere(n,name,u,v,random):
    # Evolve the two complex amplitudes in each simulated arm.
    j,y,vis=devices(n,name)
    if name=='spoofed control':
        y=j
    if name=='continuous':
        y[:,0]+=random.random(len(n))
    if name=='lost label':
        return np.ones(len(n))
    # Phase controls on opposite reference paths, then a label-dependent correction.
    arm0=np.exp(1j*np.sum(u*n,axis=1))/np.sqrt(2)
    arm1=np.exp(1j*np.sum(v*y,axis=1))/np.sqrt(2)
    arm0*=np.exp(-1j*np.sum(u*j,axis=1))
    arm1*=np.exp(-1j*np.sum(v*j,axis=1))
    if vis!=1.:
        arm1*=np.where(random.random(len(n))<(1-vis)/2,-1.,1.)
    return abs((arm0-arm1)/np.sqrt(2))**2


def monte():
    g=np.random.default_rng(3709)
    rows=[]
    count=2*2*(len(RULES)+1)
    for a,b in [(.5,.5),(.25,.75)]:
        pattern=np.array(list(product(range(24),repeat=2)))
        w=np.prod(poisson.pmf(pattern,[a,b]),axis=1)
        for N in [4096,65536]:
            band=np.sqrt(np.log(2*count/.01)/(2*N))
            for name in RULES+['continuous']:
                n=g.poisson([a,b],size=(N,2))
                u,v=g.uniform(-np.pi,np.pi,size=(2,N,2))
                prob=interfere(n,name,u,v,g)
                freq=np.mean(g.random(N)<prob)
                if name=='continuous':
                    expected=(1-sici(np.pi)[0]/np.pi)/2
                else:
                    expected=w@averaged(pattern,name)[0]
                assert abs(freq-expected)<=band
                rows.append(dict(a=a,b=b,rule=name,trials=N,expected=expected,
                                 amplitude_mean=np.mean(prob),observed=freq,margin=band))
    save("local-samples",rows)


def angles():
    # Per-row coherent circuit on a grid for one nonzero pad difference.
    rows=[]
    g=np.random.default_rng(3710)
    for M in [4,8,16,32,64,256,1024]:
        v=np.zeros((M,2))
        v[:,0]=2*np.pi*np.arange(M)/M-np.pi
        n=np.zeros((M,2),int)
        for x in sorted({.25,.5,1.,8.,float(M),float(M)+.25}):
            # Full controlled phase followed by Hadamard and projection.
            amp=np.ones((2,M),complex)/np.sqrt(2)
            amp[1]*=np.exp(1j*x*v[:,0])
            amp=(np.array([[1.,1.],[1.,-1.]])@amp)/np.sqrt(2)
            p=np.mean(abs(amp[1])**2)
            predicted=.5*(1-np.mean(np.cos(v[:,0]*x)))
            if x==8:
                assert abs(p-interfere(n,'powered shift',v,v,g).mean())<1e-9
            assert abs(p-predicted)<1e-9
            rows.append(dict(steps=M,shift=x,uniform=(1-np.sinc(x))/2,grid=p,
                             formula=predicted,alias=int(x%M==0)))
    save("local-angles",rows)


def reference():
    gap=(1-np.sinc(.25))/2
    p=.5*np.exp(-1)
    rows=[]
    for theta in [0.,.002,.02,.1,np.pi/2]:
        c,s=np.cos(theta),np.sin(theta)
        R=np.array([[c,s],[-s,c]])
        # Prepare the pad and label that the rotated basis measurement reports.
        mismatch=1-(R**2).diagonal()
        D=.5*p*mismatch.sum()
        bound=np.sqrt(max(0.,D)/(p*gap))
        for phi in [0.,np.pi/2,np.pi]:
            a=np.array([np.sqrt(.7),np.sqrt(.3)*np.exp(1j*phi)])
            first=abs((R@a)[0])**2
            assert abs(first-.7)<=bound+1e-12
            rows.append(dict(angle=theta,phase=phi,first=first,discrepancy=D,
                             joint_tv_bound=min(1.,bound),error=abs(first-.7),
                             label_bound=min(1.,np.sqrt(max(0.,2*D)/p))))
    save("local-rotate",rows)
    design=[]
    for fraction in [1.,.1,.01]:
        d=.5*fraction*(1-np.exp(-1)*i0(1))
        for bias in [.005,.0005]:
            x=d/2-bias
            N=ceil(log(100)/(2*x*x)) if x>0 else ''
            design.append(dict(swap_rate=fraction,ideal=0.,swapped=d,threshold=d/2,
                               bias=bias,risk=.01,launches=N))
    save('local-test',design)


if __name__=="__main__":
    sums()
    monte()
    angles()
    reference()
