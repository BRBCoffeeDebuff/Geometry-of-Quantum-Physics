"""49I. Randomized physical reversals and a bound on conditional dial response."""
from math import log,ceil,pi,sin,asin
import numpy as np
from twodials import S,design,quantum,raw,functions
from phaseprice import out,maps
from common import save

def effective(a):
    x=(a[...,0]-a[...,2])/2
    y=(a[...,1]-a[...,3])/2
    w=np.arcsin(np.clip(a,-1,1))
    L=np.max(abs(w-np.roll(w,1,axis=-1)),axis=-1)/(pi/2)
    return x,y,L


def extra(L):
    return np.sin(np.clip(L-1,0,1)*(pi/2))


def checks():
    rng=np.random.default_rng(4909)
    rows=[]
    # Unsymmetrized conditional responses. Include a non-odd periodic example.
    for name,w in [
        ("constant",np.array([.91]*4)),
        ("nonodd",np.sin([.95,.12,-.54,-.37])),
        ("cosine",np.cos(np.arange(4)*pi/2-.51)),
        ("switch",np.array([1,1,-1,-1]))]:
        x,y,L=effective(w)
        assert x*x+y*y<=1+extra(L)+1.e-10
        rows.append(dict(control=name,x=x,y=y,speed=L,radius2=x*x+y*y,cap=1+extra(L)))
    assert rows[-1]["radius2"]>1.9 and rows[0]["radius2"]==0
    save("dialrate-controls",rows)
    rows=[]
    for n in [1000,10000,100000]:
        w=rng.uniform(-1,1,(n,3,4))
        x,y,L=effective(w)
        def pair(z):
            return (z*np.roll(z,1,axis=1)).mean(1)
        gap=x.prod(1)+7/9*x.mean(1)-2*pair(x)/3+pair(y)-10/9
        # Mixture of sign products after literal independent relabeling.
        for j in range(10):
            def dist(l):
                law=[np.prod((1+S*(h*w[j,np.arange(3),l+2*(h<0)]))/2,1) for h in S]
                return np.mean(law,0)
            f,B=functions("common")
            assert abs(np.sum(f*[dist(0),dist(1)])-B-gap[j])<1.e-10
        val=dict(samples=n,violation=np.max(x*x+y*y-1-extra(L)),
                 score_over=np.max(gap-extra(L).mean(1)))
        assert max(val["violation"],val["score_over"])<1.e-10
        rows.append(val)
    save("dialrate-random",rows)
    channels=[]
    state=out(maps()["pair"],0.)
    for j,phi in enumerate([[0.]*3,[pi/2]*3,*rng.uniform(-pi,pi,(10,3))]):
        probs=[]
        direct=raw(0.,phi)
        for h in S:
            p=quantum(state,np.array(phi)+pi*(h<0))
            prob=np.array([p[np.all(S==s*h,axis=1)][0] for s in S])
            probs.append(prob)
        err=np.max(abs(np.array(probs)-direct))
        assert err<1.e-9
        channels.append(dict(case=j,a=phi[0],b=phi[1],c=phi[2],err=err,minus=np.mean(probs,0)[-1]))
    save("dialrate-reverse",channels)

def test():
    p,sc,b=design("common")
    f,B=functions("common")
    D=sum(np.ptp(f,axis=1))/2
    rows=[]
    for speed in [1,1.01,1.02,1.03,1.04,1.05,1+2*asin(5/48)/pi,1.1,2]:
        slack=extra(speed)
        null=b+slack/D
        # Score incomplete launches at the new null to retain validity
        # for registration probabilities that depend on shared instructions.
        reference=null+.9**3*(5/48-slack)/D
        r=(reference-null)/2-.005
        n=ceil(2*log(200)/r**2) if r>0 else "insufficient"
        rows.append(dict(speed=speed,max_square=1+slack,null=null,prediction=reference,
                         cut=(reference+null)/2,margin=r,trials=n))
    save("dialrate-test",rows)
    curve=[]
    for l in np.linspace(1,2,151):
        z=sin(l*pi/4)
        x,y,L=effective(np.array([z,z,-z,-z]))
        assert abs(L-l)<1.e-7 and abs(x*x+y*y-1-extra(l))<1.e-10
        curve.append(dict(speed=l,max_square=1+extra(l),achieved=x*x+y*y,lower=5/48-extra(l)))
    save("dialrate-data",curve)

if __name__=="__main__":
    checks()
    test()
