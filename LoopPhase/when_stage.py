"""29T. Spectral stages of an ideal continuous recorder, with precision diagnostics."""
from decimal import Decimal as R,localcontext
import numpy as np
from scipy.linalg import expm
from common import save
from when import rates,kernel,NS,TOL

PI=R("3.141592653589793238462643383279502884197169399375105820974944592307816")


def sine(x):
    term=x
    s=x
    for k in range(1,44):
        term=-term*x*x/((2*k)*(2*k+1))
        s+=term
    return s


def precise(n,precision):
    with localcontext() as ctx:
        ctx.prec=precision
        p=[R(1)]+[R(0)]*(n-1)
        m=[p]
        for k in range(n//2,0,-1):
            v=4*sine(PI*k/n)**2
            p=[p[i]+(p[i-1]+p[(i+1)%n]-2*p[i])/v for i in range(n)]
            m.append(p)
    return np.array(m,dtype=float)


def check(n):
    h=n//2
    r=rates(n)[::-1]
    m=precise(n,68)
    second=precise(n,44)
    p=np.eye(n)[0]
    j=np.arange(n)
    a=np.sin(np.pi*np.minimum(j,n-j)/n)**2
    g=np.ones(n)
    marks=[]
    rows=[]
    for k in range(h+1):
        if k:
            v=r[k-1]
            g*=1-a/v
            p=p+(.25/v)*(np.roll(p,1)+np.roll(p,-1)-2*p)
        # G_k is the overlap of the explicit n candidate memory states.
        V=np.sqrt(np.maximum(0.,m[k]))[:,None]*np.exp(2j*np.pi*np.outer(j,j)/n)
        K=V.conj().T@V
        marks.append(K)
        eps=max(abs(m[k]-second[k]))
        err=np.max(abs(K-g[(j[:,None]-j)%n]))
        assert eps<TOL and err<TOL and m[k].min()>-TOL and abs(m[k].sum()-1)<TOL
        if k<h:
            assert abs(m[k,h])<TOL
        else:
            assert np.max(abs(K-np.eye(n)))<TOL
        rows.append(dict(n=n,stage=k,rate=r[k] if k<h else 0.,rank=np.sum(m[k]>TOL),
                         min_mass=min(m[k]),opposite=m[k,h],gram_error=err,
                         double_error=max(abs(m[k]-p)),precision_check=eps))
    G=np.diag(-np.r_[r,0.])+np.diag(r,1)
    channels=[]
    for t in (0.,.25,1.,4.,sum(1/r),5*sum(1/r)):
        w=expm(t*G)[0]
        K=sum(prob*H for prob,H in zip(w,marks))
        err=np.max(abs(K-kernel(n,t)))
        assert err<TOL and abs(sum(w)-1)<TOL
        channels.append(dict(n=n,duration=t,done=w[-1],mean_jumps=w@np.arange(h+1),
                             full_channel_error=err))
    return rows,channels


if __name__=="__main__":
    cases=[check(n) for n in NS]
    save("when-stages",sum((x for x,y in cases),[]))
    save("when-stagecheck",sum((y for x,y in cases),[]))
