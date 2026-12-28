"""32B. Independent private optical transformations and random pair disagreement."""
from itertools import product,permutations
from math import exp,expm1
from scipy.optimize import milp, Bounds, LinearConstraint
from scipy.stats import binom
from scipy.integrate import quad
import numpy as np
from common import save


def ceiling(m,d):
    b=m+m%2
    return (b+max(0.,d*(b*d-2)))/(2*(b-1))


def corners(d):
    return np.array([(0.,0.),(1.,1.),(d,0.),(0.,d),(1.,1-d),(1-d,1.)])


def brute(m,d):
    choices=corners(d)[np.array(list(product(range(6),repeat=m)))]
    x,y=choices[:,:,0],choices[:,:,1]
    return (sum(x[:,i]*(1-y[:,j])+(1-x[:,i])*y[:,j]
                for i,j in permutations(range(m),2))/(m*(m-1))).max()


def by_counts(m,d):
    # Aggregate unordered pairs of vertex types. Each receiver uses just one type.
    points=corners(d)
    p,q=points.T
    gain=p[:,None]+q[None,:]-2*p[:,None]*q[None,:]
    def partitions(n,k):
        if k==1:
            yield (n,)
        else:
            for i in range(n+1):
                for tail in partitions(n-i,k-1):
                    yield (i,)+tail
    counts=np.array(list(partitions(m,len(points))))
    total=((counts@gain)*counts).sum(axis=1)-counts@gain.diagonal()
    return total.max()/(m*(m-1))


def mixed_integer(m,d):
    # Separately model each response law as a bit on the common interval and
    # two independent bits on the exclusive intervals. Conditional outcomes
    # are directly optimized via edge disagreement constraints.
    edges=[]
    for i,j in permutations(range(m),2):
        for a,wa in ((3*i,1-d),(3*i+1,d)):
            for b,wb in ((3*j,1-d),(3*j+2,d)):
                if wa*wb>0:
                    edges.append((a,b,wa*wb/(m*(m-1))))
    n=3*m+len(edges)
    obj=np.zeros(n)
    mat=np.zeros((2*len(edges),n))
    for k,(a,b,w) in enumerate(edges):
        obj[3*m+k]=-w
        mat[2*k,[a,b,3*m+k]]=[-1.,-1.,1.]
        mat[2*k+1,[a,b,3*m+k]]=[1.,1.,1.]
    integrality=np.r_[np.ones(3*m),np.zeros(len(edges))]
    lo,hi=np.zeros(n),np.ones(n)
    # Complement symmetry of all bits.
    hi[0]=0
    result=milp(obj,integrality=integrality,bounds=Bounds(lo,hi),
                constraints=LinearConstraint(mat,-np.inf,np.tile([0.,2.],len(edges))),
                options={"mip_rel_gap":1e-10})
    assert result.success
    return -result.fun


def check():
    data,curves=[],[]
    for m in (2,3,4,5,6,8):
        for d in (0.,.05,.2,.4,.5,.65,.8,1.,.33):
            s=ceiling(m,d)
            numeric=by_counts(m,d)
            direct=brute(m,d) if m<=6 else ""
            opt=mixed_integer(m,d) if m<=5 or d in (0.,.2,.8,1.) else ""
            assert abs(s-numeric)<1e-9
            assert direct=="" or abs(s-direct)<1e-9
            assert opt=="" or abs(s-opt)<1e-6
            data.append(dict(m=m,d=d,hold=int(m==5 or d==.33),formula=s,counts=numeric,
                             brute=direct,optimizer=opt,coupled=ceiling(m,0)+(1-ceiling(m,0))*d))
        for d in np.linspace(0,1,201):
            curves.append(dict(m=m,d=d,sharp=ceiling(m,d),
                               coupled=ceiling(m,0)+(1-ceiling(m,0))*d))
    save("blur-data",data)
    save("blur-curve",curves)


def optical(w,coherent=False):
    # Average the conditional silent laws, retaining per-arm loss variation.
    eta=.8
    dark=.0001
    def moment(order):
        return -expm1(-order*w)/(order*w) if w else 1.
    a=eta*moment(1)/2
    b=eta**2*moment(2)/4
    if coherent:
        local=quad(lambda u:exp(-.99*eta*exp(-u*w)/2),0,1,epsabs=1e-13)[0]
        joint=local**2
    else:
        local=1-.99*a+.01*b
        joint=1-1.98*a+.01*(2*b+2*a*a)
        # Independent Gauss integration on the two optical losses.
        v,p=np.polynomial.legendre.leggauss(12)
        x=eta*np.exp(-w*(v+1)/2)/2
        f=lambda a:.02+.97*(1-a)+.01*(1-a)**2
        assert abs(p@f(x)/2-local)<1e-9
        assert abs(p@f(x[:,None]+x[None,:])@p/4-joint)<1e-9
    v=local*(1-dark)
    z=joint*(1-dark)**2
    return np.array([z,v-z,v-z,1-2*v+z])


def scan():
    rows,controls=[],[]
    for w in np.linspace(0,.6,301):
        d=min(1.,.024/w) if w else 1.
        probs=optical(w)
        s=probs[1]+probs[2]
        rows.append(dict(width=w,tv=d,ceiling=ceiling(4,d),single=s,margin=s-ceiling(4,d),
                         coupled=(2+d)/3))
    save("blur-loss",rows)
    for n in (2,6,10,11,101,1001,10001):
        # Exact matching in units of .12/(5*(n-1)). Compare an incommensurate shift.
        v=set(5*np.arange(n))
        match=len(v.intersection({x+n-1 for x in v}))
        controls.append(dict(levels=n,shift=.024,matching=match,tv=1-match/n))
        controls.append(dict(levels=n,shift=.024/np.sqrt(2),matching=0,tv=1.))
    save("blur-discrete",controls)


def trials():
    w=.12
    n=16384
    rng=np.random.default_rng(3202001)
    release=optical(w)
    models={"source":release,"coherent":optical(w,True),
            "optimal":np.array([1,2,2,1])/6,
            "shared":np.array([0.,.5,.5,0.]),"leak":np.array([0.,.5,.5,0.]),
            "extra_mode":np.array([0.,.5,.5,0.]),"ten_levels":np.array([0.,.5,.5,0.])}
    counts,local=[],[]
    for name,prob in models.items():
        left=rng.integers(4,size=n)
        right=rng.integers(3,size=n)
        right+=right>=left
        # Log power offsets before controls differ by .024 in broken label examples.
        a,b=rng.random((2,n))*w
        coin=rng.random(n)<.5
        if name in ("source","coherent"):
            k=rng.poisson(.99,n) if name=="coherent" else rng.choice(3,n,p=[.02,.97,.01])
            l=rng.binomial(k,.5)
            x=(rng.binomial(l,.8*np.exp(-a))>0)|(rng.random(n)<.0001)
            y=(rng.binomial(k-l,.8*np.exp(-b))>0)|(rng.random(n)<.0001)
        elif name=="optimal":
            x,y=left<2,right<2
        elif name=="shared":
            # Equal attenuation randomness. An alternating response flips after a fixed shift.
            x=(np.floor(a/.024).astype(int)%2==0)^coin
            y=(np.floor((a+.024)/.024).astype(int)%2==0)^coin
        elif name=="leak":
            observed_left,observed_right=a,b+.024
            x=(observed_left-a<.012)^coin
            y=(observed_right-b<.012)^coin
        elif name=="extra_mode":
            # Read a polarization flag instead of the randomized scalar mode.
            x,y=coin,~coin
        else:
            # Ten accessible strengths with no overlap even at .024 shift.
            a,b=rng.integers(10,size=(2,n))
            x=(5*a%5==0)^coin
            y=((5*b+9)%5==0)^coin
        freq=np.bincount(2*x+y,minlength=4)
        lo,hi=binom.interval(1-.01/(4*len(models)),n,prob)
        assert np.all((freq>=lo)&(freq<=hi))
        for j,key in enumerate(("zero","right","left","both")):
            counts.append(dict(model=name,record=key,truth=prob[j],n=n,count=freq[j],
                               low=int(lo[j]),high=int(hi[j]),score=(freq[1]+freq[2])/n,
                               reject=int((freq[1]+freq[2])/n>.70) if name=="source" else ""))
        for i,j in permutations(range(4),2):
            sel=(left==i)&(right==j)
            r=np.bincount((2*x+y)[sel],minlength=4)
            local.append(dict(model=name,left=i,right=j,total=sel.sum(),
                              neither=r[0],left_only=r[2],right_only=r[1],both=r[3]))
    save("blur-test",counts)
    save("blur-routes",local)
    s=release[1]+release[2]
    size=exp(-2*n*(.70-.010-ceiling(4,.2))**2)
    miss=exp(-2*n*(s-.010-.70)**2)
    assert ceiling(4,.2)+.01<.70<s-.01 and size<.01 and miss<.05
    save("blur-design",[dict(n=n,seed=3202001,width=w,mean_transmission=-expm1(-w)/w,
                             predicted=s,ceiling=ceiling(4,.2),size=size,miss=miss)])


if __name__=="__main__":
    check()
    scan()
    trials()
