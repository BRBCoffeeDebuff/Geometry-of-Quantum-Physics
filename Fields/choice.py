"""Reversible resonant storage and the best contrast with a classical label."""
from math import sqrt, log, sin, pi, asin
import numpy as np
from scipy.linalg import expm, block_diag
from regions import save

I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])
PLUS,MINUS = (I+X)/2,(I-X)/2
TOL = 1.e-11
S, R, DET, DARK = .9, .96, .8, .01
SEED, N, ALPHA, BIAS = 261400, 100000, .01, .002


def trace(f):
    return np.trace(f).real


def root(f,rank_one=False):
    if rank_one and trace(f)>0:
        assert np.max(abs(f@f-trace(f)*f))<TOL
        return f/sqrt(trace(f))
    d,v = np.linalg.eigh(f)
    assert min(d) > -TOL
    return (v*np.sqrt(np.maximum(d,0)))@v.conj().T


def receiver(m,r,unequal=False):
    theta = 2*pi*np.arange(m)/m
    weights = np.ones(m)/m
    if unequal:
        assert m==3
        theta = np.array([.14,2.6,4.28])
        weights = np.linalg.solve([np.ones(3),np.cos(theta),np.sin(theta)],[1.,0.,0.])
        assert min(weights)>0
    e = [np.cos(t)*Z+np.sin(t)*Y for t in theta]
    effects = [w*(I+r*u) for w,u in zip(weights,e)]
    assert np.max(abs(sum(effects)-I))<TOL
    return e, effects


def transfer(effects,s,rank_one=False):
    # Two input modes and two degenerate modes for each receiver.
    v = np.vstack([root(f,rank_one) for f in effects])
    d = v.shape[0]+2
    h = np.zeros((d,d),complex)
    h[2:,:2] = v
    h[:2,2:] = v.conj().T
    u = expm(-1j*asin(sqrt(s))*h)
    w = u[:,:2]
    check = np.vstack((sqrt(1-s)*I,-1j*sqrt(s)*v))
    err = max(np.max(abs(u.conj().T@u-np.eye(d))),np.max(abs(w-check)))
    assert err < TOL
    blocks = [w[k:k+2] for k in range(0,d,2)]
    f = [b.conj().T@b for b in blocks]
    assert np.max(abs(sum(f)-I))<TOL
    return u,w,f,blocks,err


def optimal(f,blocks,rank_one):
    # Direct physical implementation on separate memory blocks.
    joint = []
    for b in blocks:
        eig,vec = np.linalg.eigh(b@X@b.conj().T)
        accept = vec[:,eig>0]
        g = b.conj().T@accept@accept.conj().T@b
        joint.append(g)
    for g,h in zip(joint,f):
        assert min(np.linalg.eigvalsh(g))>-TOL
        assert min(np.linalg.eigvalsh(h-g))>-TOL
    score = trace(sum(joint)@X)
    roots = [root(h,rank_one and k>0) for k,h in enumerate(f)]
    norm = .5*sum(sum(abs(np.linalg.eigvalsh(t@X@t))) for t in roots)
    bound = 0.
    for h,b in zip(f,blocks):
        a,z,y,x = (trace(h@axis)/2 for axis in (I,Z,Y,X))
        # Evaluate the same radicand through det(B*B) without subtractive cancellation.
        radicand = abs(np.linalg.det(b))**2+x*x
        assert abs(a*a-y*y-z*z-radicand)<TOL
        bound += sqrt(radicand)
    assert abs(score-norm)<TOL and abs(score-bound)<TOL
    return score,norm,bound


def coarse(s,error):
    if s<=0 or error>=s:
        return 1.
    return 1-s+sqrt(max(0.,error*(2*s-error)))


def reverse(u,w,f,coherence):
    # Dephasing from an inaccessible flag with overlaps equal to coherence.
    q = []
    for rho in (PLUS,MINUS):
        store = w@rho@w.conj().T
        masks = np.repeat(np.arange(len(f)),2)
        gram = coherence+(1-coherence)*(masks[:,None]==masks[None,:])
        assert min(np.linalg.eigvalsh(gram))>-TOL
        back = u.conj().T@(store*gram)@u
        p = trace(PLUS@back[:2,:2])
        expected = coherence*trace(PLUS@rho)+(1-coherence)*sum(
            trace(PLUS@h@rho@h) for h in f)
        assert max(abs(trace(back)-1),abs(p-expected))<TOL
        q.append(p)
    return np.array(q)


def record(m,s,r,unequal=False):
    axes,effects = receiver(m,r,unequal)
    u,w,f,blocks,err = transfer(effects,s,r==1.)
    score,norm,bound = optimal(f,blocks,r==1.)
    errors = [np.linalg.norm(b@((I-e)/2))**2 for b,e in zip(blocks[1:],axes)]
    budget = sum(errors)
    q = reverse(u,w,f,1.)
    q0 = reverse(u,w,f,0.)
    q1 = reverse(u,w,f,.5)
    limit = coarse(s,budget)
    assert abs(score-limit)<TOL
    assert q0[0]-q0[1] <= limit+TOL
    assert max(abs(q-[1.,0.])) < TOL
    return dict(receivers=m,geometry="unequal" if unequal else "regular",s=s,r=r,
                expm_error=err,total_antipodal=budget,active_weight=1-trace(f[0])/2,
                full_calibration=bound,trace_norm=norm,attained=score,coarse=limit,
                coherent=q[0]-q[1],copied=q0[0]-q0[1],half_overlap=q1[0]-q1[1],
                coherent_with_counter=(q[0]-q[1])*DET*(1-DARK))


def axis_test():
    out = []
    for r in (R,1.):
        _,effects = receiver(3,r)
        for n in (31,251,2017,16129):
            t = pi*(np.arange(n)+.5)/n
            affinity = np.ones(n)*(1-S)
            for h in effects:
                dot = np.cos(t)*trace(h@Z)/2+np.sin(t)*trace(h@Y)/2
                affinity += S*np.sqrt(np.maximum(0.,(trace(h)/2)**2-dot**2))
            analytic = 1-S+S/3*(sqrt(1-r*r)+2*sqrt(1-r*r/4))
            estimate = affinity.min()
            assert estimate>=analytic-TOL
            out.append(dict(r=r,n=n,grid_min=estimate,exact_min=analytic,
                            excess=estimate-analytic,combined=1-S+S*sqrt(1-r*r)))
    return out


def calibrations():
    axes,eff = receiver(3,R)
    u,w,f,_,_ = transfer(eff,S)
    rev = DARK+(1-DARK)*DET*reverse(u,w,f,1.)
    rates = [trace((I-f[0])/2)] + [trace(h@(I-e)/2) for h,e in zip(f[1:],axes)] + list(rev)
    labels = ["active","opposite_A","opposite_B","opposite_C","recovery_plus","recovery_minus"]
    size = lambda n:sqrt(log(12/ALPHA)/(2*n))+BIAS
    rng = np.random.default_rng(SEED)
    counts = rng.binomial(N,rates)
    table = [dict(setting=tag,expected=target,successes=k,launches=N,estimate=k/N,
                  sampling_radius=size(N)-BIAS,bias=BIAS,seed=SEED)
             for tag,k,target in zip(labels,counts,rates)]

    def margins(data,rad):
        s = max(data[0]-rad,0.)
        e = sum(data[1:4])+3*rad
        lower = data[4]-data[5]-2*rad
        return dict(active_lower=s,error_upper=e,ceiling=coarse(s,e),
                    contrast_lower=lower,margin=lower-coarse(s,e))

    # Design includes fluctuation around the truth and the confidence band.
    hi,lo = N,0
    assert margins(rates,2*size(hi))["margin"]>0
    while hi>lo+1:
        mid = (lo+hi)//2
        if margins(rates,2*size(mid))["margin"]>0:
            hi = mid
        else:
            lo = mid
    return table,[dict(source=tag,n=n,**margins(values,rad)) for tag,n,values,rad in
                  [("ideal",0,rates,0.),("simulated",N,counts/N,size(N)),
                   ("sufficient",hi,rates,2*size(hi))]]


def failures():
    axes,eff = receiver(3,R)
    u,w,f,_,_ = transfer(eff,S)
    # A miswired calibration penalizes the witness. Swapping only two labels.
    perm = [1,0,2]
    mis = sum(trace(f[1+j]@(I-e)/2) for j,e in zip(perm,axes))
    copy = reverse(u,w,f,0.)
    raw = copy[0]-copy[1]
    limit = coarse(S,S*(1-R))
    # A separate copy of the preparation bit invalidates the common-input premise.
    # A receiver measuring that bit sees the ordinary efficiency contrast.
    return [dict(model=name,ceiling=c,contrast=t,apparent_excess=t-c)
            for name,c,t in (("permuted",coarse(S,mis),DET*(1-DARK)),
                             ("preparation_bit_side_channel",limit,DET*(1-DARK)),
                             ("unread_label_copy",limit,raw),
                             ("bypass_only",coarse(0,0),1.))]


if __name__=="__main__":
    data = [record(m,s,r) for m in (2,3,5) for s in (S,0.,.5,1.) for r in (R,0.,.6,1.)]
    data.append(record(3,S,R,True))
    save("choice-data",data)
    save("choice-axes",axis_test())
    save("choice-failures",failures())
    rates,decision = calibrations()
    save("choice-rates",rates)
    save("choice-decision",decision)
    print(decision)
