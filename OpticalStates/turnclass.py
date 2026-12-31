"""43U. Independent phase winding, projective triangles and harmonic meters."""
from math import pi,sqrt,comb
import numpy as np
from scipy.stats import binom
from scipy.special import j0
from common import save
from oneport import H,device

cases = ("linear","scalar","antilinear","zero","distort","cube","fold","tensor2","tensor3")


def normalized(g):
    return g/np.linalg.norm(g,axis=-1,keepdims=True)


def prepare(g,key,eps=.6):
    z,w = g[...,0],g[...,1]
    if key=="linear": return g
    if key=="scalar": return g*np.exp(1j*eps*z.real)[...,None]
    if key=="zero": return normalized(np.stack([np.ones_like(z),abs(z)**2],axis=-1))
    if key=="antilinear": return g.conj()
    if key=="distort": return normalized(g*np.array([1.5,1.]))
    if key=="cube": return device(g,"cube")
    if key=="fold": return normalized(g**2)
    d = int(key[-1])
    return np.stack([sqrt(comb(d,k))*z**(d-k)*w**k for k in range(d+1)],axis=-1)


def winding(key,n):
    g = np.sqrt([.37,.63])*np.exp(-2j*pi*np.arange(n)[:,None]/n)
    v = prepare(g,key)
    r = np.sum(v.conj()*np.roll(v,-1,axis=0),axis=-1)
    return -np.angle(r).sum()/(2*pi),np.max(abs(abs(r)-1))


def chern(key,n):
    u = (np.arange(n+1)*pi/(2*n))[:,None]
    v = np.arange(2*n)*pi/n
    g = np.stack(np.broadcast_arrays(np.cos(u),np.sin(u)*np.exp(1j*v)),-1)
    a = prepare(g,key)
    def ip(x,y): return np.sum(x.conj()*y,axis=-1)
    def tri(x,y,z):
        q = ip(x,y)*ip(y,z)*ip(z,x)
        return np.angle(q).sum(),np.min(abs(q)),np.max(abs(np.angle(q)))
    b = np.roll(a,-1,axis=1)
    x = tri(a[:-1],a[1:],b[1:])
    y = tri(a[:-1],b[1:],b[:-1])
    return (x[0]+y[0])/(2*pi),min(x[1],y[1]),max(x[2],y[2])


def meter(key,nx=20,n=32,eps=.6):
    t,w = np.polynomial.legendre.leggauss(nx)
    if nx==1: assert abs(t[0])<1.e-12
    z = np.exp(-2j*pi*np.arange(n)/n)
    a = np.stack(np.broadcast_arrays(np.sqrt((1+t[:,None,None])/2)*z[:,None],
                  np.sqrt((1-t[:,None,None])/2)*z[None,:]),-1)
    k = np.rint(np.fft.fftfreq(n)*n)
    abs_sum = abs(k[:,None])+abs(k[None,:])
    total = k[:,None]+k[None,:]
    rows = []
    for u in (np.eye(2),H):
        g = a@u
        v = prepare(g,key,eps)
        assert np.max(abs(np.linalg.norm(v,axis=-1)-1))<1e-11
        f = np.fft.ifft2(v,axes=(1,2))
        p = np.einsum('x,xij->ij',w/2,np.sum(abs(f)**2,axis=-1))
        L = np.einsum('x,xijk,xijl->kl',w,v,g.conj(),optimize=True)/n**2
        rho = np.einsum('x,xijk,xijl->kl',w/2,v,v.conj(),optimize=True)/n**2
        rows.append(dict(cost=np.sum(p*abs_sum),mean=np.sum(p*total),
                      zero=p[0,0],exterior=1.-p[1,0]-p[0,1],
                      wrong_total=1.-p[total==1].sum(),
                      eta=1.-np.linalg.norm(L)**2/2,
                      spread=1.-np.linalg.eigvalsh(rho)[-1]))
    x,y = rows
    return dict(model=key,intensities=nx,grid=n,eps=eps,ordinary=x["cost"],mixed=y["cost"],
              ordinary_out=x["exterior"],mixed_out=y["exterior"],
              **{k:(x[k]+y[k])/2 for k in x})


def main():
    data = []
    for name in cases:
        r = meter(name,32,48)
        deg,e = winding(name,64)
        ray,mod,arg = chern(name,40)
        data.append(dict(**r,fiber=deg,ray=ray,ray_error=e,triangle_min=mod,triangle_arg=arg))
        print(name,round(deg,6),round(ray,6),r["ordinary"],r["mixed"],r["eta"])
        assert abs(deg-ray)<1e-8 and e<1e-10
        if name in ("linear","antilinear","tensor2","tensor3"):
            assert abs(r["cost"]-abs(deg))<1e-8
    save("turnclass-data",data)
    triangles = []
    for n in [3,4,5,6,8,12,24,48,96]:
        for name in cases:
            d,e = winding(name,n)
            a,b,c = chern(name,n)
            triangles.append(dict(model=name,n=n,fiber=d,ray=a,
                                  error=e,triangle_min=b,triangle_arg=c))
    save("turnclass-loops",triangles)
    detail = []
    for name in ("scalar","fold","distort","tensor3"):
        for x in [2,4,8,16,32,48]:
            detail.append(meter(name,x,48))
        for n in [3,4,6,8,12,16,24,32,48,64]:
            detail.append(meter(name,24,n))
    save("turnclass-resolution",detail)
    near = []
    for e in [.6,.3,.15,.075,.0375,.01875,.009375]:
        r = meter("scalar",24,32,e)
        gap = r["cost"]-1
        cap = 2*gap*(3+8/r["spread"])
        assert r["eta"]<=cap+1e-10
        near.append(dict(**r,eta_bound=cap))
    save("turnclass-near",near)
    decisions = []
    for n in [2,3,4,5,6,8,10,14,24,48]:
        r = meter("scalar",1,n)
        target = 1-j0(.6/sqrt(2))**2
        decisions.append(dict(grid=n,measured=r["ordinary_out"],continuum=target,
                              error=abs(r["ordinary_out"]-target)))
    save("turnclass-primary",decisions)
    gap = decisions[5]["measured"]
    print(decisions[5])
    trials = []
    for frac in (0.,.05,.1,.2):
        b = frac*gap
        for n in range(1,3000):
            k = int(binom.ppf(.99,n,b))+1
            size,miss = binom.sf(k-1,n,b),binom.cdf(k-1,n,gap-b)
            if max(size,miss)<=.01:
                trials.append(dict(bias=b,n=n,k=k,size=size,miss=miss))
                break
    print(trials[2])
    save("turnclass-sampling",trials)


if __name__=="__main__":
    main()
