"""Balanced preparation tests for two fair-looking bits and a final label."""
from math import sqrt,cos,sin,log,ceil,pi
import numpy as np
from regions import save

Z,X = np.array([0.,0.,1.]),np.array([1.,0.,0.])
CASES = ((.5,0.),(.17,.37),(.7,1.1),(.99,-.6))
ERRORS = (1.e-6,1.e-5,1.e-4,1.e-3,.0025,.01)
TOL,ERR = 1.e-10,.0025
SEED,N = 261800,100000


def point(p,phi):
    return (2*p-1)*Z+2*sqrt(p*(1-p))*np.array([cos(phi),sin(phi),0.])


def outcomes(v,kind,e):
    """Vectorized joint probabilities, label A or B, bit pair 00,01,10,11."""
    x,y,z = np.moveaxis(np.asarray(v),-1,0)
    p = np.clip((1+z)*.5,0,1)
    weights = np.stack((p,1-p),axis=-1)
    if kind=="tilt":
        # Two equiprobable rotations of the analyzer followed by a basis readout.
        # Evaluate the quadratic form in Cartesian coordinates at all poles.
        weights = (1-e)*weights+e*weights[...,::-1]
        bias = np.stack([x,x],axis=-1)*sqrt(e*(1-e))
    elif kind=="clip":
        k = sqrt(e*(1+e))
        bias = np.clip(k*x[...,None],-weights,weights)
    elif kind=="ideal":
        bias = np.zeros_like(weights)
    else:
        raise ValueError(kind)
    pair = np.stack([weights+bias,weights-bias,weights-bias,weights+bias],axis=-1)/4
    ans = pair.reshape(pair.shape[:-2]+(8,))
    assert ans.min()>-TOL and abs(ans.sum(axis=-1)-1).max()<TOL
    assert np.max(abs(ans.reshape(ans.shape[:-1]+(2,2,2)).sum(axis=(-3,-1))-.5))<TOL
    assert np.max(abs(ans.reshape(ans.shape[:-1]+(2,2,2)).sum(axis=(-3,-2))-.5))<TOL
    return ans


def independent_tilt(v,e):
    x,y,z=v
    p=(1+z)/2
    if p>.5:
        state=np.array([sqrt(p),(x+1j*y)/(2*sqrt(p))])
    else:
        state=np.array([(x-1j*y)/(2*sqrt(1-p)),sqrt(1-p)])
    out=np.zeros((2,4))
    for sign in (1,-1):
        u=np.array([[sqrt(1-e),sign*sqrt(e)],[-sign*sqrt(e),sqrt(1-e)]])
        rate=abs(u@state)**2/2
        for label in range(2):
            same = (label==0)==(sign==1)
            out[label,[0,3] if same else [1,2]]+=rate[label]/2
    return out.ravel()


def tv(p,q):
    return .5*np.abs(p-q).sum(axis=-1)


def contrast(v,model,e):
    p=(1+v[2])/2
    actual=outcomes(v,model,e)
    base=p*outcomes(Z,model,e)+(1-p)*outcomes(-Z,model,e)
    return tv(actual,base)


def check_pairs(rows):
    pairs=np.array(rows)
    assert np.max(abs(np.linalg.norm(pairs,axis=-1)-1))<TOL
    assert np.max(abs(pairs[:,:2].sum(axis=1)-pairs[:,2:].sum(axis=1)))<TOL
    return pairs


def variation(rows,model,e):
    a=outcomes(rows,model,e)
    return tv(a[:,:2].mean(axis=1),a[:,2:].mean(axis=1))


def random_chords(n):
    rng=np.random.default_rng(SEED)
    basis=np.linalg.qr(rng.normal(size=(n,3,3)))[0]
    radius=rng.uniform(0,1,(n,1))
    t=rng.uniform(0,2*pi,(n,1))
    middle=basis[:,:,0]*radius
    u=basis[:,:,1]*np.sqrt(1-radius**2)
    v=u*np.cos(t)+basis[:,:,2]*np.sqrt(1-radius**2)*np.sin(t)
    return check_pairs(np.stack((middle+u,middle-u,middle+v,middle-v),axis=1))


def horizontal(axis,t,u,depth):
    # A target horizontal diameter at height t is one side of a pair of
    # reflected comparisons against a chord ending on a pole.
    out=[]
    for _ in range(depth):
        if abs(t)>=1:
            break
        pole=1. if t>=0 else -1.
        nxt=2*t-pole
        w=sqrt(1-t*t)*u
        b=sqrt(max(0.,1-nxt*nxt))
        cosine=sqrt(abs(t)/(1+abs(t)))
        direction=cosine*u+sqrt(1-cosine*cosine)*np.cross(axis,u)
        v=b*direction-w
        base=t*axis
        out.extend([[base+w,base+v,pole*axis,nxt*axis+b*direction],
                    [base-w,base-v,pole*axis,nxt*axis-b*direction],
                    [base+w,base-w,base+v,base-v]])
        t=nxt
        u=direction/np.linalg.norm(direction)
    return out


def checks(p,phi,depth):
    w=np.array([cos(phi),sin(phi),0.])
    z,r=2*p-1,2*sqrt(p*(1-p))
    v,vbar=z*Z+r*w,z*Z-r*w
    return (horizontal(Z,z,w,depth)+horizontal(w,r,Z,depth)+
            horizontal(w,-r,Z,depth)+[[v,-v,vbar,-vbar]])


def design(p,phi,depth,eta,delta):
    # Same plan works for any selected history event.
    slack=6.5*delta+2.**(1-depth)
    beta=(eta+2*slack)/(1+4*slack)
    rows=checks(p,phi,depth)
    for q in (beta,1-beta):
        rows+=checks(q,phi,depth)+checks(q,phi+pi,depth)
    a=check_pairs(rows)
    bound=slack+2*sqrt(p*(1-p))*sqrt((eta+2*slack)*(1-eta+2*slack))
    return a,min(1.,bound)


def grids():
    random=random_chords(4096)
    data=[]
    for e in ERRORS:
        k=sqrt(e*(1+e))
        z=-1/sqrt(1+4*k*k)
        # Random chords can be insensitive to a polar cap. An inclined comparison
        # with one endpoint at the peak clipping overshoot finds it directly.
        x=sqrt(1-z*z)
        u=np.array([x,0.,z])
        mid=(u+Z)/2
        v=np.array([0.,sqrt(1-mid@mid),0.])
        witness=check_pairs([[u,Z,mid+v,mid-v]])
        for model in ("ideal","tilt","clip"):
            test=variation(random,model,e)
            w=variation(witness,model,e)[0]
            allowed=e if model=="clip" else 0.
            assert max(max(test),w)<allowed+TOL
            if model=="clip":
                assert abs(w-e/4)<TOL
            for p,phi in CASES:
                v=point(p,phi)
                q=outcomes(v,model,e)
                if model=="tilt":
                    assert max(abs(q-independent_tilt(v,e)))<TOL
                gap=contrast(v,model,e)
                if p==.5:
                    pred={"ideal":0.,"tilt":sqrt(e*(1-e)),"clip":k}[model]
                    assert abs(gap-pred)<TOL
                data.append(dict(model=model,error=e,p=p,phase=phi,
                                 agreement=sum(q[[0,3,4,7]]),joint_tv=gap,
                                 max_random_chord=max(test),target_chord=w,
                                 random_pairs=len(random),seed=SEED))
    return data


def plans():
    data=[]
    for p,phi in CASES:
        for m in (4,8,16,32):
            target,ideal_limit=design(p,phi,m,0.,0.)
            observed=max(variation(target,"clip",ERR))
            alt=contrast(point(p,phi),"clip",ERR)
            if observed<TOL:
                assert alt<ideal_limit+TOL
            data.append(dict(p=p,phi=phi,model="clip_tested_as_ideal",depth=m,
                comparisons=len(target),max_discrepancy=observed,
                limit=ideal_limit,joint_tv=alt))
            for kind,eta,delta in (("tilt",ERR,0.),("clip",0.,ERR)):
                trials,limit=design(p,phi,m,eta,delta)
                measures=variation(trials,kind,ERR)
                gap=contrast(point(p,phi),kind,ERR)
                assert max(measures)<delta+TOL and gap<limit+TOL
                data.append(dict(p=p,phi=phi,model=kind,depth=m,comparisons=len(trials),
                                 max_discrepancy=max(measures),limit=limit,joint_tv=gap))
                if (p,kind,m)==(.5,"clip",8):
                    save("chords-settings",[dict(index=i,**{f"{c}{x}":r[j,k]
                        for j,c in enumerate("abcd") for k,x in enumerate("xyz")})
                        for i,r in enumerate(trials)])
    return data


def sampling():
    rng=np.random.default_rng(SEED+1)
    rates=[]
    for tag,v in (("equator",X),("A",Z),("B",-Z)):
        state=outcomes(v,"clip",ERR)
        counts=rng.multinomial(N,state)
        rates.append(dict(input=tag,seed=SEED+1,n=N,
            **{f"{letter}{bits}":counts[4*i+j] for i,letter in enumerate("AB")
               for j,bits in enumerate(("00","01","10","11"))},
            agreement=sum(counts[[0,3,4,7]])/N,truth=sum(state[[0,3,4,7]])))
    save("chords-counts",rates)
    t=sqrt(log(600)/(2*N))+.002
    gap=rates[0]["agreement"]-(rates[1]["agreement"]+rates[2]["agreement"])/2
    return dict(gap=gap,radius=2*t,lower=gap-2*t,upper=gap+2*t,
                n_sufficient=ceil(log(600)/(2*(.05/4-.002)**2)))


if __name__=="__main__":
    save("chords-errors",grids())
    save("chords-depth",plans())
    res=sampling()
    save("chords-test",[res])
    print(res)
