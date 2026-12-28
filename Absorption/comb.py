"""30I. Approximate mirror pairs in exact total energy sectors."""
from math import pi, exp
import numpy as np
from common import save
from chirp import rate

W=.75
D=256.
SITES=(2,8,32,128,512,1024)
HELD=(5,37,4096)
BETAS=(0.,16.,128.,256.,-37.,249.)
TOL=1.e-9
SEED=3000901


def direct(n,nodes,values=BETAS,control="pair"):
    """Propagate incident columns. For the main design equal separations repeat identically."""
    h=W/n
    d=np.arange(1,n)
    i=np.zeros_like(d)
    copies=n-d
    u,w=np.polynomial.legendre.leggauss(nodes)
    # Split at the attenuation cusp. Nodes are counted per half strip.
    u,w=np.r_[(u-1)/2,(u+1)/2],np.r_[w/2,w/2]
    if control=="fixed":
        i=np.arange(n//2)
        d=n-1-2*i
        copies=np.ones_like(d)
        stop=.25
    else:
        stop=h/4
    # One strip per unordered pair. Its reflection about its center has equal mean scores.
    a=(i+.5)*h
    b=(i+d+.5)*h
    x=((a+b)/2)[:,None]+stop*u
    y=np.stack((x-a[:,None],x-b[:,None]),axis=-1)
    if control!="fixed":
        k=np.rint(2*x/h).astype(int)
        assert np.all(k==(2*i+d+1)[:,None])
    mass=copies[:,None]*w*stop
    inputs=np.cos(pi*y/2)/np.sqrt(n)
    assert np.min(inputs)>0
    matched=np.min(inputs,axis=-1,keepdims=True)/inputs
    reject=np.sqrt(np.maximum(0.,1.-matched**2))
    # Split each input into transmitted and rejected paths by a real rotation.
    assert np.max(abs(matched**2+reject**2-1.))<TOL
    ys=np.stack(((b-a)/2,(a-b)/2),axis=1)
    bases=np.exp(-2j*pi*ys[...,None]*np.arange(2))/np.sqrt(2)
    U,s,Vh=np.linalg.svd(bases)
    # Build the two accepted rows and two orthogonal failure channels via dilation.
    gain=s[:,1,None]/s
    report=(Vh.conj().swapaxes(1,2)*gain[:,None,:])@U.conj().swapaxes(1,2)
    fail=np.sqrt(np.maximum(0.,1.-gain**2))[:,:,None]*U.conj().swapaxes(1,2)
    device=np.concatenate((report,fail),axis=1)
    iso=np.max(abs(device.conj().swapaxes(1,2)@device-np.eye(2)))
    cost=np.max(abs(6+y+np.stack([a,b],axis=1)[:,None,:]-(5+(1+x))[...,None]))
    assert max(iso,cost)<TOL and np.min(1+x)>=0
    total=np.sum(mass*np.sum(inputs**2,axis=2))
    assert total<=1+TOL
    if control=="swap":
        device=device[:,[1,0,2,3],:]
    out=[]
    for beta in values:
        score=np.array([0.,0.,1-total])
        for label in (0,1):
            vec=inputs*np.exp(1j*(beta*y*y-2*pi*label*y))
            kept=vec*matched
            if control=="dephase":
                probs=abs(kept)**2@(abs(device)**2).swapaxes(1,2)
            else:
                probs=abs(kept@device.swapaxes(1,2))**2
            lost=np.sum(abs(reject*vec)**2,axis=2)
            score+=np.array([np.sum(mass*probs[:,:,label]),np.sum(mass*probs[:,:,1-label]),
                             np.sum(mass*(lost+probs[:,:,2:].sum(axis=2)))])/2
        assert abs(score.sum()-1)<TOL and min(score)>-TOL
        out.append(score)
    return np.array(out),iso,cost


def closed(n,beta):
    h=W/n
    d=np.arange(1,n)
    r=d*h/2
    a=h/4
    def integral(b):
        def term(k):
            return np.cos(pi*r+k*a/2)*np.sinc(k*a/(2*pi))
        return a*(2*np.sinc(b*a/pi)+term(pi+b)+term(pi-b))/4
    overlap=abs(np.cos(2*pi*r))
    I=integral(4*beta*r)
    score=4*np.sum((1-d/n)*(1-overlap)*I)
    wrong=2*np.sum((1-d/n)*(integral(0)-I)/(1+overlap))
    return np.array([score+wrong,wrong,1-score-2*wrong])


def safe(n,D=D):
    z=D*W**2/(2*n)
    base=.11025-5/n**2-pi*W**2/(32*n)
    # Results are always in [-1,1]. The refined lower bound needs nonnegative factors.
    S=base*(1-z*z/2) if z*z<=2 and base>=0 else -1.
    return S,min(1.,z*z/4)


def study():
    rows=[]
    for n in SITES+HELD:
        coarse,_,_=direct(n,32)
        fine,iso,cost=direct(n,64)
        floor,cap=safe(n)
        for j,beta in enumerate(BETAS):
            truth=closed(n,beta)
            err=max(abs(fine[j]-truth))
            change=max(abs(coarse[j]-fine[j]))
            c,l,b=fine[j]
            assert err<TOL and change<1.e-6 and c-l>=floor-TOL and l<=cap+TOL
            rows.append(dict(n=n,beta=beta,held=int(n in HELD or j>=4),correct=c,wrong=l,
                             blank=b,score=c-l,lower=floor,wrong_cap=cap,step=change,
                             error=err,isometry=iso,energy=cost))
    save("comb-data",rows)


def controls():
    rows=[]
    for n in (8,37,1024):
        expected=closed(n,D)
        for mode in ("pair","swap","dephase","fixed"):
            raw=[]
            for nodes in (64,128):
                data,_,_=direct(n,nodes,(D,),mode)
                raw.append(data[0])
            err=max(abs(raw[1]-raw[0]))
            assert err<1.e-6
            c,l,b=raw[1]
            if mode=="swap":
                assert max(abs(raw[1]-expected[[1,0,2]]))<TOL
            if mode=="dephase":
                assert abs(c-l)<TOL
            rows.append(dict(n=n,control=mode,beta=D,correct=c,wrong=l,blank=b,score=c-l,
                             step=err))
    save("comb-control",rows)


def limits():
    h=rate(W)
    assert .11025<h<.11026
    rows=[]
    for n in (2,4,8,16,32,64,128,256,512,1024,2048,4096,8192,16384):
        for v in (0.,16.,128.,256.,1.e4,1.e8):
            c,l,b=closed(n,v)
            assert abs(closed(n,-v)[0]-c)<TOL and l>=-TOL
            if v==0.:
                assert abs(c-h)<=5/n**2+pi*W**2/(32*n)
            rows.append(dict(n=n,beta=v,correct=c,wrong=l,blank=b,score=c-l,
                             continuous=h,occupied_span=W*(1-1/n),register=n//2))
    save("comb-limits",rows)


def design():
    N,k=65536,6200
    bias=.003
    p=2*pi*pi/D+bias
    q=safe(1024)[0]-bias
    assert N*p<k<N*q
    size=exp(-(k-N*p)**2/(2*N))
    miss=exp(-(N*q-k+1)**2/(2*N))
    assert size<.01 and miss<.05
    rng=np.random.default_rng(SEED)
    rows=[]
    for tag,mean in (("null",p),("design",q)):
        # Endpoint-only artificial scores at the adverse means. Not asserted physical.
        samples=2*rng.binomial(N,(1+mean)/2,50000)-N
        rows.append(dict(case=tag,adverse=mean,bias=bias,launches=N,cutoff=k,
                         size_bound=size,power_bound=1-miss,replications=len(samples),
                         illustrative_hit=np.mean(samples>=k)))
    save("comb-cost",rows)


if __name__=="__main__":
    study()
    controls()
    limits()
    design()
