"""Two independent input sources, shuttered on/off detectors. All times in ns."""
from math import factorial, sqrt
from itertools import permutations, product
from collections import defaultdict
import numpy as np
from free import save

TOL = 1e-10
WIDTH = 4.5
SEED = 250006
TIMES = np.arange(4)*3.
PULSE = np.sqrt(np.array([1.,2.,2.,1.])/6)
ALT = PULSE*np.array([1.,-1.,1.,-1.])
SHAPES = {"alternating":(PULSE,ALT),"identical":(PULSE,PULSE),
          "separate":(np.eye(4)[0],np.eye(4)[1])}
SETTINGS = {
    "ideal": ((0.,1.,0.),(1.,1.),0.,False,0.),
    "nominal": ((.02,.97,.01),(.82,.78),1e-4,True,0.),
    "offset": ((.02,.97,.01),(.82,.78),1e-4,True,3.),
    "extra_pairs": ((.02,.88,.10),(.82,.78),1e-4,True,0.),
}


def kernel(times):
    sep=np.abs(times[:,None]-times)
    return (sep<=WIDTH).astype(float),np.maximum(0.,1-sep/WIDTH)


def energy(x,y):
    return (y.conj()@kernel(x)[0]@y).real


def reduce_real(x,y):
    """Constructive proof steps. Coalesce and then shorten paths, keeping absolute mass."""
    keep=abs(y)>1e-14
    x,y=x[keep],y[keep]
    while len(y)>1:
        old=energy(x,y)
        edges=np.triu((abs(x[:,None]-x)<=WIDTH)&(y[:,None]*y>0),1)
        if edges.any():
            a,b=np.argwhere(edges)[0]
            z=y.copy()
            z[[a,b]]=0
            field=kernel(x)[0]@z
            if y[a]*(field[a]-field[b])>0:
                a,b=b,a
            y[a]+=y[b]
            y[b]=0.
        else:
            cut=np.flatnonzero(np.diff(x)>WIDTH)+1
            chains=np.split(np.arange(len(y)),cut)
            indices=next((c[:5] for c in chains if len(c)>=5),None)
            if indices is None:
                break
            dy=np.zeros(len(y))
            dy[indices]=np.sign(y[indices])*[1.,1.,0.,-1.,-1.]
            if y@kernel(x)[0]@dy>0:
                dy=-dy
            assert abs(energy(x,dy))<TOL
            y+=dy*np.min(abs(y[y*dy<0]))
        keep=abs(y)>1e-14
        x,y=x[keep],y[keep]
        assert energy(x,y)<=old+TOL
    return len(x),energy(x,y)


def search():
    rng=np.random.default_rng(SEED)
    logs=[]
    for j in range(2048):
        n=rng.integers(2,25)
        x=np.sort(rng.uniform(0,WIDTH*rng.uniform(.5,10),n))
        y=rng.normal(size=n)
        if j%2:
            y=y+1j*rng.normal(size=n)
        y/=abs(y).sum()
        box=energy(x,y)
        tri=(y.conj()@kernel(x)[1]@y).real
        assert box>=-1/6-TOL and tri>=-TOL
        out=dict(trial=j,bins=n,complex=j%2,box=box,triangle=tri,remaining="",reduced="")
        if not j%2:
            count,reduced=reduce_real(x,y.copy())
            assert reduced>=-1/6-TOL and reduced<=box+TOL
            out.update(remaining=count,reduced=reduced)
        logs.append(out)
    save("timing-random",logs)
    print("Random minimum box and triangle",min(r["box"] for r in logs),min(r["triangle"] for r in logs))


def inputs(a,b,parallel):
    """Two occupied single-particle columns after a real balanced splitter."""
    cols=np.zeros((2,4,2,2),complex)  # port, slot, polarization, input
    cols[:,:,0,0]=a
    cols[:,:,0 if parallel else 1,1]=np.array([1.,-1.])[:,None]*b
    return cols.reshape(-1,2)/sqrt(2)


def fock(cols,n,m):
    """Add the n and m photons successively, preserving repeated-mode factors."""
    state={(0,)*len(cols):1.+0j}
    for k,count in enumerate((n,m)):
        for i in range(count):
            out=defaultdict(complex)
            for occ,amp in state.items():
                for j in np.flatnonzero(cols[:,k]):
                    new=occ[:j]+(occ[j]+1,)+occ[j+1:]
                    out[new]+=amp*cols[j,k]*sqrt((occ[j]+1)/(i+1))
            state=out
    assert abs(sum(abs(a)**2 for a in state.values())-1)<TOL
    return state


def first(count,eta,dark):
    survive=np.r_[1.,np.cumprod((1-eta)**count*(1-dark))]
    return np.r_[-np.diff(survive),survive[-1]]


def clicks(state,eff,dark):
    joint=np.zeros((5,5))
    for occ,amp in state.items():
        count=np.array(occ).reshape(2,4,2).sum(axis=2)
        joint+=abs(amp)**2*np.outer(first(count[0],eff[0],dark),first(count[1],eff[1],dark))
    return joint


def perm(M):
    return sum(np.prod([M[i,j] for i,j in enumerate(p)]) for p in permutations(range(len(M))))


def independent(a,b,parallel,n,m,eff,dark):
    """Calculate both no-click prefixes from a two-input Gram matrix, then difference."""
    # Different phase convention for the mixer. Only the magnitude of the off diagonal matters.
    on=np.zeros((5,5))
    aa=np.r_[0,np.cumsum(abs(a)**2)]
    bb=np.r_[0,np.cumsum(abs(b)**2)]
    ab=np.r_[0,np.cumsum(a.conj()*b)]*parallel
    e,f=eff
    idx=[0]*n+[1]*m
    for i,j in product(range(5),repeat=2):
        v=1-(e*aa[i]+f*aa[j])/2
        w=1-(e*bb[i]+f*bb[j])/2
        z=1j*(f*ab[j]-e*ab[i])/2
        gram=np.array([[v,z],[np.conj(z),w]])
        val=perm(gram[np.ix_(idx,idx)])/(factorial(n)*factorial(m))
        assert abs(val.imag)<TOL
        on[i,j]=val.real*(1-dark)**(i+j)
    return np.diff(np.diff(np.pad(on,((0,1),(0,1))),axis=0),axis=1)


def readout(timing,offset):
    if timing:
        noise=np.array([-.25,0.,.25])
        w=[.1,.8,.1]
    else:
        noise=np.array([0.])
        w=[1.]
    tags=(TIMES[:,None]+noise).ravel()
    P=np.zeros((5,len(tags)+1))
    P[:4,:-1]=np.kron(np.eye(4),[w])
    P[-1,-1]=1.
    return P,tags,tags+offset


def observe():
    rows,tags,verify,diffs=[],[],[],[]
    for name,(a,b) in SHAPES.items():
        for par in (False,True):
            states={(n,m):fock(inputs(a,b,par),n,m) for n,m in product(range(3),repeat=2)}
            for device,(source,eff,dark,jitter,offset) in SETTINGS.items():
                joint=np.zeros((5,5))
                meta=dict(shape=name,device=device,polarization="parallel" if par else "labeled")
                for (n,m),state in states.items():
                    direct=clicks(state,eff,dark)
                    alt=independent(a,b,par,n,m,eff,dark)
                    error=np.max(abs(alt-direct))
                    assert error<TOL and abs(direct.sum()-1)<TOL
                    verify.append(dict(**meta,n=n,m=m,max_error=error,power=direct.sum()))
                    joint+=source[n]*source[m]*direct
                P,left,right=readout(jitter,offset)
                obs=P.T@joint@P
                assert abs(obs.sum()-1)<TOL
                singles=obs[:-1,-1].sum()+obs[-1,:-1].sum()
                delta=abs(left[:,None]-right[None,:])
                full=obs[:-1,:-1]
                hard=full[delta<=WIDTH].sum()
                tri=np.sum(full*np.maximum(0,1-delta/WIDTH))
                rows.append(dict(**meta,no_click=obs[-1,-1],left_only=obs[:-1,-1].sum(),
                                 right_only=obs[-1,:-1].sum(),one_click=singles,
                                 two_clicks=full.sum(),hard=hard,outside=full.sum()-hard,triangle=tri))
                for i,j in np.ndindex(obs.shape):
                    tags.append(dict(**meta,left_ns=left[i] if i<len(left) else "none",
                                     right_ns=right[j] if j<len(right) else "none",prob=obs[i,j]))
    for shape,device in product(SHAPES,SETTINGS):
        lab,par=[r for r in rows if r["shape"]==shape and r["device"]==device]
        diff={k:par[k]-lab[k] for k in ("no_click","one_click","two_clicks","hard","triangle")}
        diffs.append(dict(shape=shape,device=device,**diff))
        if device=="ideal":
            a,b=SHAPES[shape]
            z=a.conj()*b
            for k,W in zip(("two_clicks","hard","triangle"),(np.ones((4,4)),*kernel(TIMES))):
                assert abs(diff[k]+(z.conj()@W@z).real/2)<TOL
            if shape=="alternating":
                assert abs(diff["hard"]-1/12)<TOL and abs(diff["triangle"]+7/108)<TOL
        if shape=="alternating" and device=="offset":
            assert diff["triangle"]>0
    for name,data in [("timing-counts",rows),("timing-tags",tags),
                      ("timing-checks",verify),("timing-contrast",diffs)]:
        save(name,data)
    print("Max permanent vs output probability disagreement",max(r["max_error"] for r in verify))


if __name__=="__main__":
    search()
    observe()
