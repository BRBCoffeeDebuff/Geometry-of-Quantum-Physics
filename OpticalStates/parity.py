"""Two physical histograms and their parity limit. One optical mode in each input."""
from math import sqrt,pi,factorial,comb,exp,log,ceil,cosh,sinh
import numpy as np
from scipy.special import roots_hermite, gammaln, erfc
from scipy.integrate import quad
from common import save


def split(x,y):
    # Expand both input creation polynomials into bright and dark output powers.
    size=len(x)+len(y)-1
    t=np.zeros((size,size),complex)
    for n,a in enumerate(x):
        for m,b in enumerate(y):
            if abs(a*b)==0:
                continue
            for k in range(n+m+1):
                c=sum((-1)**(k-j)*comb(n,j)*comb(m,k-j)
                      for j in range(max(0,k-m),min(k,n)+1))
                t[n+m-k,k]+=a*b*c*sqrt(factorial(k)*factorial(n+m-k)/
                                        (factorial(n)*factorial(m)*2**(n+m)))
    return (abs(t)**2).sum(axis=0)


def weight(x,z):
    return abs(sum(c*z.conj()**j/sqrt(factorial(j)) for j,c in enumerate(x)))**2


def radial(x,y,r,d,broken=False):
    # Integrate two independent Gaussian-reference densities after changing coordinates
    # to remove the Gaussian radial test weight. No count expansion enters this calculation.
    t,u=roots_hermite(d)
    z=(t[:,None]+1j*t[None,:]).ravel()
    w=(u[:,None]*u[None,:]).ravel()/pi
    v=z[:,None]/sqrt(2)
    h=sqrt(r/2)*z[None,:]
    if broken:
        h*=sqrt(2)
    return w@(weight(x,v+h)*weight(y,v-h))@w


def controls():
    cases=[("blank",[1],[1]),("one_one",[0,1],[0,1]),("two_one",[0,0,1],[0,1]),
           ("same",[1,0,1],[1,0,1]),("opposite",[1,0,1],[1,0,-1]),
           ("phase",[1,0,1],[1,0,np.exp(.73j)]),("complex",[1,2j,-.4],[.5j,1,-1,1j])]
    data,mesh=[],[]
    for name,x,y in cases:
        x=np.array(x)/np.linalg.norm(x)
        y=np.array(y)/np.linalg.norm(y)
        count=split(x,y)
        overlap=abs(np.vdot(x[:min(len(x),len(y))],y[:min(len(x),len(y))]))**2
        parity=count@(-1.)**np.arange(len(count))
        assert abs(count.sum()-1)+abs(parity-overlap)<1e-10
        for r in [.25,.6,.87]:
            target=count@r**np.arange(len(count))
            for d in [1,2,3,4,6,9]:
                v=radial(x,y,r,d)
                mesh.append(dict(case=name,r=r,grid=d,integral=v,error=abs(v-target)))
            assert abs(v-target)<1e-9
            data.append(dict(case=name,r=r,integral=v,generating=target,
                             broken=radial(x,y,r,d,True),overlap=overlap,parity=parity))
    save("parity-data",data)
    save("parity-mesh",mesh)


def signed():
    # A real, normalized radius density with one negative expansion coefficient.
    h=np.array([12,-1,10,9])/30
    h=h/h.sum()
    one=np.array([0,1,0,0])
    f=np.eye(4)
    out=[]
    for label,x,y in [('H,H',h,h),('H,one',h,one),('one,one',one,one),('H,blank',h,f[0])]:
        p=sum(x[n]*y[m]*split(f[n],f[m]) for n in range(4) for m in range(4))
        assert min(p)>-1e-12 and abs(p.sum()-1)<1e-12
        out.append(dict(pair=label,parity=p@(-1.)**np.arange(len(p)),
                        **{'p'+str(j):v for j,v in enumerate(p)}))
    save("parity-signed",out)


def cat(a,sign,cut):
    j=np.arange(cut+1)
    v=(1+sign*(-1.)**j)*np.exp(j*log(a)-.5*gammaln(j+1))
    return v/np.linalg.norm(v)


def odd(a,sign,eta):
    w=2*a*a
    u=exp(-w)
    op=cosh if sign==1 else sinh
    return u*(op(w)-op((1-2*eta)*w))/(2*(1+u)*(1+sign*u))


def cat_tests():
    counts=[]
    for sign in [1,-1]:
        for cut in [4,8,12,16,24,32,40]:
            v=split(cat(2,1,cut),cat(2,sign,cut))
            for eta in [1,.95,.8,.5]:
                # Independent binomial loss of the counted photons
                j=np.arange(len(v))
                p=sum(v[n]*sum(comb(n,k)*eta**k*(1-eta)**(n-k)
                               for k in range(1,n+1,2)) for n in j.tolist())
                counts.append(dict(sign=sign,cut=cut,efficiency=eta,odd=p,
                                   exact=odd(2,sign,eta),error=abs(p-odd(2,sign,eta))))
                if cut==40:
                    assert abs(p-odd(2,sign,eta))<1e-8
    save("parity-counts",counts)
    rows,refine=[],[]
    for a in [.5,1,1.5,2,2.5,3,3.5,4]:
        u=exp(-2*a*a)
        upper=(exp(-a*a)+u)/(1-u*u)
        # Integrate absolute density difference. Integrate the real coordinate first.
        def f(y):
            c=np.cos(2*a*y)
            z=np.arccosh(c/u)/(2*a) if c>u else 0.
            pos=c*exp(-a*a)*(1-erfc(z))-u*(1-(erfc(z-a)+erfc(z+a))/2)
            return 2*exp(-y*y)/sqrt(pi)*(2*pos-c*exp(-a*a)+u)/(1-u*u)
        for end,step,tol in [(3,.5,1e-6),(5,.25,1e-9),(8,.2,1e-12),(10,.1,1e-14)]:
            tv,err=quad(f,0,end,points=np.arange(0,end,step),limit=600,epsabs=tol,epsrel=tol)
            refine.append(dict(a=a,end=end,step=step,tol=tol,tv=tv,estimate=err))
        assert abs(tv-refine[-2]["tv"])<1e-8
        assert 0<tv<=upper+1e-10
        rows.append(dict(a=a,tv=tv,upper=upper,ideal_gap=odd(a,-1,1)-odd(a,1,1),
                         gap95=odd(a,-1,.95)-odd(a,1,.95),
                         gap80=odd(a,-1,.8)-odd(a,1,.8),gap50=odd(a,-1,.5)-odd(a,1,.5)))
    save("parity-cats",rows)
    save("parity-refine",refine)
    lo,hi=odd(2,1,.95),odd(2,-1,.95)
    margin=(hi-lo)/2-.002
    n=ceil(log(100)/(2*margin**2))
    save("parity-test",[dict(same=lo,opposite=hi,threshold=(lo+hi)/2,launches=n,
                             bias=.002,risk=exp(-2*n*margin**2))])


if __name__=="__main__":
    controls()
    signed()
    cat_tests()
