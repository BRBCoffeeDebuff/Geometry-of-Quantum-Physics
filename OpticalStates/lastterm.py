"""41S. A finite Laguerre pulse with a repeated tail of singular values."""
from math import sqrt,sin,cos,acos,pi,atan
import numpy as np
from scipy.special import eval_genlaguerre,roots_legendre
from common import save


def wave(r,x):
    m,b=cos(x),sin(x)/sqrt(r-1)
    a=min(1.,(b/m)**(1/r))
    c=m*(1-a*a)*a**np.arange(r)
    c[-1]=m*a**(r-1)
    return m,b,a,c


def hmatrix(c):
    i,j=np.indices((len(c),len(c)))
    return np.r_[c,np.zeros(len(c))][i+j]


def shape(y,c,tau,t0):
    # Evaluate the scalar g(y)/sqrt(y) directly.
    return 2*tau*np.exp((-tau+1j*t0)*y)*sum(b*eval_genlaguerre(j,1,2*tau*y)
                                            for j,b in enumerate(c))


def algebra():
    data=[]
    coeff=[]
    bad=[]
    for r in [2,3,4,5,6,8,16]:
        for x in [0.,1.e-5,.02,.20,.5,atan(sqrt(r-1))]:
            m,b,a,c=wave(r,x)
            H=hmatrix(c)
            spec=np.linalg.svd(H,compute_uv=False)
            v=a**np.arange(r)
            gram=b*b*np.eye(r)+m*m*(1-a*a)*np.outer(v,v)
            expected=np.r_[m,np.full(r-1,b)]
            err=max(abs(np.dot(np.arange(1,r+1),c*c)-1),
                    np.linalg.norm(gram-H@H.T),max(abs(spec-expected)))
            # Polynomial form avoids inverting near a=0.
            S=np.eye(r,k=1)
            A=a*np.eye(r)-S
            B=np.eye(r)-a*S
            residual=np.linalg.norm(A@H[:,::-1]-b*B)
            assert max(err,residual)<1.e-9
            data.append(dict(r=r,theta=x,a=a,main=m,other=b,largest=spec[0],smallest=spec[-1],
                         err=err,shift=residual))
            for j,vj in enumerate(c):
                coeff.append(dict(r=r,theta=x,n=j+1,h=vj,wave=sqrt(j+1)*vj,
                                  weight=(j+1)*vj**2))
            raw=a**np.arange(r)
            crude=hmatrix(raw)
            crude/=np.linalg.norm(crude)
            f=np.linalg.svd(crude,compute_uv=False)
            bad.append(dict(r=r,theta=x,a=a,leading=f[0],largest_tail=f[1],last_tail=f[-1],
                  mismatch=max(abs(f-expected)),overlap=np.sum(crude*H)**2))
    save("lastterm-data",data)
    save("lastterm-coeff",coeff)
    save("lastterm-plain",bad)


def direct():
    rows=[]
    for r,x,tau,t0 in [(4,.2,1.,0.),(4,.2,.65,.3),(5,.14,1.7,-.8),(6,.3,.45,.67)]:
        m,b,a,c=wave(r,x)
        for limit,n in [(6,96),(12,96),(24,96),(40,12),(40,24),(40,48),(40,96),(40,144)]:
            z,q=roots_legendre(n)
            y=(1+z)*limit/(2*tau)
            w=q*limit/(2*tau)
            norm=np.dot(w,y*abs(shape(y,c,tau,t0))**2)
            # No coefficient matrix or orbital basis appears in this quadrature.
            K=shape(y[:,None]+y[None,:],c,tau,t0)*np.sqrt(w[:,None]*w[None,:])
            vals=np.linalg.svd(K,compute_uv=False)
            err=max(abs(vals-np.r_[m,np.full(r-1,b),np.zeros(n-r)]))
            if n==144:
                assert max(err,abs(norm-1))<1.e-7
            rows.append(dict(r=r,theta=x,tau=tau,t0=t0,limit=limit,n=n,pulse_norm=norm,
                    kernel_norm=np.linalg.norm(K)**2,leading=vals[0],second=vals[1],last=vals[r-1],
                    next_value=vals[r],error=err))
    save("lastterm-grid",rows)
    m,b,a,c=wave(4,.2)
    y=np.linspace(0.,12,601)
    raw=a**np.arange(4)
    raw/=np.linalg.norm(hmatrix(raw))
    f=np.sqrt(y)*shape(y,c,1.,0.).real
    g=np.sqrt(y)*shape(y,raw,1.,0.).real
    save("lastterm-profile",[dict(frequency=x,designed=u,naive=v) for x,u,v in zip(y,f,g)])
    # m and b predicted in advance. Compute the values actually seen.
    save("lastterm-modes",[dict(orbital=i+1,design=x,plain=z) for i,(x,z) in enumerate(zip(
        np.linalg.svd(hmatrix(c),compute_uv=False),np.linalg.svd(hmatrix(raw),compute_uv=False)))])


if __name__=="__main__":
    algebra()
    direct()
