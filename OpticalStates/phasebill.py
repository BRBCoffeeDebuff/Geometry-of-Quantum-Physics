"""43P. Explicit angle and conjugate-momentum meter calculations."""
from math import pi,cos,sin,sqrt,ceil,log,exp,comb
import numpy as np
from scipy.linalg import expm
from common import save
from signedcurve import pulse
from phasepair import spins


def direct(r,mirror,n,kick=0.,winding=0):
    t = np.arange(n)*2*pi/n
    p,q = spins(mirror)
    return np.array([np.exp(1j*kick*sin(2*x)-1j*winding*x)*
                     pulse(p,q,r*cos(x),r*sin(x)) for x in t])


def prob(v):
    return np.sum(abs(np.fft.ifft(v,axis=0))**2,axis=1)


def joint(r,mirror,n,cyclic=True,kick=0.,winding=0):
    # Fourier basis ordered by label k, physical momentum -k.
    p,q = spins(mirror)
    lo = 0 if cyclic else n//2
    s = np.diag(np.ones(n-1),-1)
    if cyclic:
        s[0,-1] = 1.
    h = np.kron(s,(p+1j*q)/2)
    h = h+h.conj().T
    v = expm(1j*r*h)[:,5*lo].reshape(n,5)
    if kick:
        # i sin(2t) advances physical momentum in the first term.
        v = expm(.5*kick*((s.T@s.T)-(s@s)))@v
    if winding:
        v = np.linalg.matrix_power(s,winding)@v
    return np.roll(np.sum(abs(v)**2,axis=1),-lo)


def theory(r,mirror,n):
    a = sin(r/2)**2
    p = np.zeros(n)
    for k,x in [(2,a*a/3),(1,2*a*(1-a)/3),(-1,2*a/3),(0,1-(4*a-a*a)/3)]:
        p[(-k if mirror else k)%n] += x
    return p


def finite(r,n):
    a,b = [prob(direct(r,f,n)) for f in (False,True)]
    old = [joint(r,f,n) for f in (False,True)]
    ref = [theory(r,f,n) for f in (False,True)]
    return dict(strength=r,angles=n,A_port=a[-1],B_port=b[-1],
                tv=sum(abs(a-b))/2,limit=sin(r/2)**4,
                dynamics=max(np.max(abs(u-v)) for u,v in zip([a,b],old)),
                theory_error=max(np.max(abs(u-v)) for u,v in zip([a,b],ref)))


def two(r,t):
    x = []
    for f in [False,True]:
        p,q = spins(f)
        v = np.array([pulse(p,q,r,0.),pulse(p,q,r*cos(t),r*sin(t))])/sqrt(2)
        x.append(v@v.conj().T)
    return .5*np.sum(abs(np.linalg.eigvalsh(x[0]-x[1])))


def charges(n):
    return np.rint(np.fft.fftfreq(n,1/n)).astype(int)


def difference(v,grad):
    # Trapezoid rule for the normalized circle double integral with diagonal filled.
    t = np.arange(len(v))*2*pi/len(v)
    dist = np.sum(abs(v[:,None,:]-v[None,:,:])**2,axis=2)
    gap = 4*np.sin((t[:,None]-t[None,:])/2)**2
    np.fill_diagonal(gap,1.)
    out = dist/gap
    np.fill_diagonal(out,np.sum(abs(grad)**2,axis=1))
    return np.mean(out)


def cost(v):
    n = len(v)
    f = np.fft.ifft(v,axis=0)
    k = charges(n)
    p = np.sum(abs(f)**2,axis=1)
    d = np.fft.fft((-1j*k[:,None])*f,axis=0)
    proj = np.einsum("ni,nj->nij",v,v.conj())
    dp = np.einsum("ni,nj->nij",d,v.conj())
    dp = dp+dp.conj().transpose(0,2,1)
    return dict(mean=k@p,absolute=abs(k)@p,fill=difference(v,d),
                projector=difference(proj.reshape(n,-1),dp.reshape(n,-1)),
                from_ports=p@abs(k[:,None]-k[None,:])@p)


def orbit(tag,labels,p,n=96):
    t = np.arange(n)*2*pi/n
    v = np.sqrt(p)*np.exp(-1j*np.outer(t,labels))
    rows = []
    for m in range(-4,6):
        u = v*np.exp(1j*m*t[:,None])
        rows.append(dict(orbit=tag,offset=m,**cost(u)))
    return rows,v


def main():
    rows = [finite(r,n) for r in [1.,2.3,pi] for n in [2,3,4,5,9,16]]
    assert max(max(x["dynamics"],x["theory_error"]) for x in rows)<1e-12
    save("phasebill-data",rows)
    scan = []
    for r in np.linspace(0,pi,81):
        row = dict(strength=r,ideal=sin(r/2)**4,pair=two(r,2*pi/3))
        for n in [2,3,4,5]:
            row["tv"+str(n)] = finite(r,n)["tv"]
        assert abs(row["pair"]-sqrt(3)/2*row["ideal"])<1e-12
        assert abs(row["tv3"]-row["ideal"])<1e-12
        scan.append(row)
    save("phasebill-pulse",scan)
    pairs = [dict(angle=t,tv=two(pi,t)) for t in np.arange(241)*pi/120]
    save("phasebill-two",pairs)
    controls = []
    for r in [1.,pi]:
        for w,c in [(0,0.),(1,0.),(0,.7)]:
            for vis in [1.,.8,0.]:
                a,b = [vis*prob(direct(r,f,3,c,w))+(1-vis)/3 for f in (False,True)]
                controls.append(dict(strength=r,winding=w,phase=c,visibility=vis,
                                     A_port=a[-1],B_port=b[-1],tv=sum(abs(a-b))/2))
    save("phasebill-control",controls)
    fill = []
    for tag,k,p in [("sum",[-2,1,4],[4/9,4/9,1/9]),("difference",[-3,0,3],[2/9,5/9,2/9]),
                    ("tie",[-1,2],[.5,.5])]:
        record,v = orbit(tag,k,p)
        if tag=="sum":
            gram = abs(v.conj()@v.T)**2
        if tag=="difference":
            assert np.max(abs(gram-abs(v.conj()@v.T)**2))<1e-12
        fill.extend(record)
    save("phasebill-median",fill)
    res = []
    ref = prob(direct(2.3,False,1024,.7))
    for n in [5,7,9,13,19,25,33,49,65,97]:
        v = direct(2.3,False,n,.7)
        k = charges(n)
        d = prob(v)
        j = joint(2.3,False,n,False,.7)
        d0 = joint(2.3,False,n,False)
        want = ref[k]
        ans = cost(v)
        res.append(dict(n=n,grid_error=max(abs(d-want)),cut_error=max(abs(j-want)),
                        no_kick=max(abs(d0-theory(2.3,False,n))),**ans))
    assert max(res[-1][s] for s in ("cut_error","grid_error","no_kick"))<1e-8
    assert max(abs(x["absolute"]-x["fill"]) for x in fill)<1e-10
    save("phasebill-resolution",res)
    trials = []
    for b in [.01,.05,.1,.15,.2]:
        for n in range(1,1000,2):
            err = sum(comb(n,k)*b**k*(1-b)**(n-k) for k in range(n//2+1,n+1))
            if err <=.01:
                trials.append(dict(bias=b,trials=n,select_A_at=n//2+1,tail=err))
                break
    save("phasebill-sampling",trials)
    print(trials[2])


if __name__=="__main__":
    main()
