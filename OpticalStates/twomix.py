"""43S. Spin rotations, exact harmonic tests, and direct controlled paths."""
from math import pi,sqrt,comb,sin
from fractions import Fraction as Q
import numpy as np
from scipy.linalg import expm
from scipy.stats import binom
from scipy.special import eval_chebyu
from common import save
from oneport import H,device,readout


def spin(q):
    n = 2*q+1
    indices = np.arange(1,n+1)
    a = np.diag(np.sqrt(indices*(n+1-indices)),1)
    return a-a.T


def overlap(q,t):
    u = expm(t*spin(q))
    return np.linalg.svd(u[q:q+2,q:q+2],compute_uv=False)


def central(q):
    return comb(q,q//2)/2**q


def feature(g,kind,strength):
    x,y = g[...,0],g[...,1]
    if kind=="alias":
        b = 2*x.conj()*y
        invariant = b.real**4+b.imag**4+(abs(x)**2-abs(y)**2)**4
        return np.concatenate([g*np.cos(strength*invariant[...,None]),
                               g*np.sin(strength*invariant[...,None])],-1)
    if kind=="sharp":
        def h(x):
            return x*(3*abs(x)**2-2)
        r = h(x)-(h((x+y)/sqrt(2))+h((x-y)/sqrt(2)))/sqrt(2)
        v = np.concatenate([g,strength*r[...,None]],-1)
        return v/np.linalg.norm(v,axis=-1,keepdims=True)
    if kind=="high":
        # Multiply the mixing angle by 13, with coordinate phases unchanged.
        u = 2*abs(x)**2-1
        c,d = eval_chebyu(6,u),eval_chebyu(5,u)
        return np.stack([x*(c-d),y*(c+d)],axis=-1)
    return device(g,kind)


def path(kind,nx,nphase,strength=1.,arm=0):
    # Haar intensity and relative phase. The common phase is known for these maps.
    t,w = np.polynomial.legendre.leggauss(nx)
    x = (1+t[:,None])/2
    a = np.stack(np.broadcast_arrays(np.sqrt(x),np.sqrt(1-x)*
                 np.exp(-2j*pi*np.arange(nphase)/nphase)),axis=-1)
    v = feature(a if arm==0 else a@H,kind,strength)
    assert np.max(abs(np.linalg.norm(v,axis=2)-1.))<1e-11
    amps = np.fft.ifft(v,axis=1)
    energy = .5*w@np.sum(abs(amps)**2,axis=-1)
    k = np.rint(np.fft.fftfreq(nphase)*nphase).astype(int)
    L = np.einsum("x,xfi,xfk->ik",w,v,a.conj())/nphase
    return k,energy,1.-np.linalg.norm(L)**2/2


def cases(kind,nx=24,nphase=64,strength=1.):
    k,p,eta = path(kind,nx,nphase,strength)
    _,r,eta2 = path(kind,nx,nphase,strength,1)
    sel = (k!=0)&(k!=1)
    a,b = p[sel].sum(),r[sel].sum()
    mean = (a+b)/2
    return dict(model=kind,nx=nx,angles=nphase,strength=strength,ordinary=a,
                mixed=b,average=mean,eta=eta,eta_change=abs(eta-eta2),
                ratio=mean/eta if eta>1e-12 else np.nan)


def analytic(q):
    # cos((2q+1)w)/cos(w) as a polynomial of x=cos(w)^2.
    # The second coordinate is its reflection up to a sign.
    f = [Q(0)]*(q+1)
    for i in range(q+1):
        for j in range(i+1):
            f[q-i+j] += (-1)**(i+j)*comb(2*q+1,2*i)*comb(i,j)
    def dot(a,b):
        return sum(x*y*Q(2,i+j+2) for i,x in enumerate(a) for j,y in enumerate(b))
    terms,loss = [],Q(0)
    for j in range(q+1):
        v = [Q(int(i==j)) for i in range(q+1)]
        for u in terms:
            a = dot(u,v)/dot(u,u)
            v = [p-a*r for p,r in zip(v,u)]
        terms.append(v)
        loss += dot(v,f)**2/dot(v,v)*(1-Q(comb(j,j//2),2**j)**2)
    return loss/2


def main():
    spinrows = []
    for q in range(61):
        v = overlap(q,pi/4)
        ref = central(q)
        spinrows.append(dict(q=q,spin=q+.5,exact=ref,top=v[0],bottom=v[1],
                             error=max(abs(v-ref)),min_loss=(1-ref)/2))
    assert max(row["error"] for row in spinrows)<1e-10
    save("twomix-data",spinrows)
    angles = []
    for t in np.linspace(0,pi/2,65):
        for q in [1,2,3,7,11,22]:
            c = overlap(q,t)
            angles.append(dict(theta=t,q=q,power=sin(t)**2,top=c[0],bottom=c[1]))
    save("twomix-angle",angles)
    resolved = [cases(k,48,192) for k in ["linear","cube","fifth","high","alias","sharp"]]
    assert abs(resolved[1]["average"]-1/3)<1e-10
    for i,q in enumerate([0,1,2,6]):
        assert abs(float(analytic(q))-resolved[i]["average"])<1e-8
        print("Exact",q,analytic(q))
    for row in resolved[1:]:
        print(row)
        assert row["ratio"]>=.25-1e-10
    save("twomix-path",resolved)
    resolution = []
    for k in ["cube","fifth","high","sharp","alias"]:
        for nx in [2,4,8,12,24,48,96]:
            resolution.append(cases(k,nx,192))
        for m in [4,5,6,8,16,32,64,128,256]:
            resolution.append(cases(k,48,m))
    save("twomix-resolution",resolution)
    sharp = [cases("sharp",48,128,2.**(-j)) for j in range(11)]
    save("twomix-sharp",sharp)
    # Independent full two-angle analyzer. Cubic and fifth-order averaged with quadrature.
    trial = []
    for k in ["cube","fifth"]:
        for d in [2,3,4,5,7,11,19]:
            x,w = np.polynomial.legendre.leggauss(16)
            a = np.sqrt(np.stack([(1+x)/2,(1-x)/2],-1))
            u = np.tile(H,(len(x),1,1))
            b = readout(u,a,d,k)[0]
            trial.append(dict(kind=k,grid=d,mixed=.5*w@b))
            if d>=7:
                assert abs(.5*w@b-next(v["mixed"] for v in resolved if v["model"]==k))<1e-8
    save("twomix-grid",trial)
    # Average over the phase origin of a coarse grid. Different aliases add in power.
    aliases = []
    for kind in ["alias","cube","high"]:
        k,p,_ = path(kind,72,384)
        _,r,_ = path(kind,72,384,1.,1)
        for d in [2,3,4,5,6,7,8,12,16,24,32,64]:
            sel = (k%d>=2)
            aliases.append(dict(model=kind,d=d,ordinary=p[sel].sum(),mixed=r[sel].sum(),
                                average=(p[sel]+r[sel]).sum()/2))
    save("twomix-alias",aliases)
    stats = []
    for bias in [0,.05/3,.1/3,.2/3]:
        for n in range(1,1000):
            k = int(binom.ppf(.99,n,bias))+1
            size,miss = binom.sf(k-1,n,bias),binom.cdf(k-1,n,1/3-bias)
            if max(size,miss)<=.01:
                stats.append(dict(bias=bias,n=n,k=k,size=size,miss=miss))
                break
    print(stats[2])
    save("twomix-sampling",stats)


if __name__=="__main__":
    main()
