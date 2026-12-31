"""History reflection vs ordinary wave comparisons. Mesh lengths are in tent half widths."""
from math import pi, log, exp, sqrt, sinh, tanh, ceil
import numpy as np
from scipy.integrate import quad
from scipy.fft import dst
from scipy.sparse import diags, kron, eye
from scipy.sparse.linalg import spsolve
from common import save

A=4*log(2)/pi


def cost(d):
    # Real Fourier polarization for two unit tents at separation d.
    return sum(w*z*z*log(abs(z)) for w,z in zip([1,-4,6,-4,1],np.arange(-2,3)+d) if z)/(2*pi)


def cross(d):
    # Laplace transform squared, evaluated without exponentially large factors.
    return quad(lambda u:exp(-(d-2)*u)*np.expm1(-u)**4/u**3,
                0,np.inf,epsabs=1e-13,epsrel=1e-13)[0]/pi


def spectral(d):
    def w(u):
        return u*np.sinc(u/(2*pi))**4/pi
    low=quad(lambda u:w(u)*np.cos(d*u),0,1,epsabs=1e-13)[0]
    # Exact oscillatory decomposition, no artificial high-frequency cutoff.
    high=sum(h*(.5 if d+j==0 else quad(lambda u:u**-3,1,np.inf,weight="cos",wvar=abs(d+j),
                    limlst=400,epsabs=2e-13)[0])
             for h,j in zip([1,-4,6,-4,1],range(-2,3)))
    return low+high/pi


def line():
    rows=[]
    for c in [1.125,1.25,1.5,2.,2.5,3.,4.,6.,10.,20.]:
        C=cross(2*c)
        B=cost(2*c)
        f=spectral(2*c)
        assert abs(C+B)<1e-9 and abs(f+C)<1e-9
        for mult in [.5,1.,2.]:
            a=A*mult
            p=exp(-2*(A-C)/a)
            n=exp(-2*(A+C)/a)
            rows.append(dict(center=c,gap=2*(c-1),scale=mult,cross=C,log_formula=-B,
                             cosine=-f,relative=C/A,isolated=exp(-A/a),
                             together=p,opposite=n,bins=exp(-2*A/a),difference=p-n,
                             minor_plus=p-exp(-2*A/a),minor_minus=n-exp(-2*A/a),
                             glued_match=exp(-C/a)))
    assert abs(spectral(0)-A)<1e-9 and abs(cost(0)-A)<1e-12
    save('seam-data',rows)
    one=next(z for z in rows if z['center']==2 and z['scale']==1)
    d=one['difference']
    assert d>4*.001
    save('seam-test',[dict(difference=d,bins=0,cut=d/2,bias_each=.001,risk=.01,
                            per_sign=ceil(log(100)/(d/2-.002)**2))])
    rows=[]
    for cutoff in [1,2,4,8,16,32,64,128,256,512,1024]:
        def part(d):
            return quad(lambda u:u*np.sinc(u/(2*pi))**4*np.cos(d*u)/pi,
                        0,cutoff,epsabs=1e-11,epsrel=1e-11,limit=2000)[0]
        a,b=part(0),part(4)
        rows.append(dict(cutoff=cutoff,action=a,inner=b,relative=-b/a,
                         recalibrated_difference=exp(-2-2*b/a)-exp(-2+2*b/a)))
    save('seam-band',rows)


def lattice(data,height):
    # Dirichlet on sides and top. Bottom horizontal bonds have half weight.
    b=dst(data,type=1,norm='ortho')
    x=pi*np.arange(1,len(data)+1)/(2*(len(data)+1))
    q=2*np.arcsinh(np.sin(x))
    return np.dot(b*b,np.sinh(q)/np.tanh(height*q))


def direct(data,height):
    m=len(data)
    K=diags([-1.,2.,-1.],[-1,0,1],shape=(m,m))
    h=height-1
    L=diags([-1.,2.,-1.],[-1,0,1],shape=(h,h))
    B=kron(eye(h),K)+kron(L,eye(m))
    u=np.zeros((h,m))
    u[0]=data
    v=spsolve(B.tocsc(),u.ravel()).reshape(h,m)
    # Sum the edge costs on the actual minimizing field.
    z=np.vstack((data,v,np.zeros_like(data)))
    dx=np.diff(np.pad(z,((0,0),(1,1))),axis=1)
    return (np.diff(z,axis=0)**2).sum()+(dx[1:]**2).sum()+.5*dx[0]@dx[0]


def mesh():
    rows=[]
    for ell,depth in [(8,8),(16,8),(16,16),(32,16),(32,32),(64,64),(128,128)]:
        for res in [1,2,4,8,16,32,64,128]:
            m=ell*res
            y=depth*res
            x=np.arange(1-m,m)/res
            f=np.maximum(0.,1-abs(x-2))
            a=lattice(f,y)
            p=lattice(f+f[::-1],y)
            n=lattice(f-f[::-1],y)
            C=(n-p)/4
            assert abs(a-(n+p)/4)<1e-9
            rows.append(dict(half_box=ell,depth=depth,resolution=res,action=a,
                         cross=C,action_error=abs(a-A),cross_error=abs(C-cross(4)),
                         plus=p,minus=n))
    save('seam-mesh',rows)
    rows=[]
    for res in [1,2,3,4,6,8]:
        m=6*res
        base=np.arange(1-m,m)/res
        f=np.maximum(0.,1-abs(base-2))
        for sign in [-1,0,1]:
            u=f+sign*f[::-1]
            a=direct(u,m)
            b=lattice(u,m)
            assert abs(a-b)<1e-9
            rows.append(dict(resolution=res,other=sign,edges=a,spectral=b,error=abs(a-b),
                 doubled_bottom=a+.5*np.sum(np.diff(u)**2)))
    save('seam-edges',rows)


def bare_strip(k,l,x,y):
    if k==0:
        return (x-y)**2/l
    return k*((x*x+y*y)/tanh(k*l)-2*x*y/sinh(k*l))


def join():
    rows=[]
    for k in [0.,.1,1.,3.,5.]:
        for a in [.5,1.,2.]:
            for l,r in [(.4,.6),(.2,1.4),(1.,1.)]:
                x,y=.9,-.4
                def val(u):
                    return bare_strip(k,l,x,u)+bare_strip(k,r,u,y)
                # Infer the quadratic from three independent evaluations.
                M=(val(1)+val(-1))/2-val(0)
                b=(val(-1)-val(1))/4
                v=val(b/M)
                pref=sqrt(pi*a/M)
                integral=quad(lambda q:exp(-val(q)/a),-np.inf,np.inf,
                              epsabs=1e-13,epsrel=1e-13)[0]
                exact=bare_strip(k,l+r,x,y)
                assert max(abs(v-exact),abs(integral-pref*exp(-exact/a)))<1e-9
                rows.append(dict(k=k,left=l,right=r,scale=a,minimum=v,direct=exact,
                      seam=b/M,prefactor=pref,integrated=integral,weight=exp(-v/a),
                      error=abs(integral/pref-exp(-v/a))))
    save('seam-strip',rows)


def periodic():
    # Independent quadrature of periodized off-diagonal kernel against tent profiles.
    ga,w=np.polynomial.legendre.leggauss(60)
    nodes=np.r_[.5*(ga-1),.5*(ga+1)]
    w=np.tile(w/2,2)*(1-abs(nodes))
    c=np.array([1.3,2.,2.8,4.])
    rows=[]
    for period in [12.,20.,40.]:
        S=c[:,None]+c[None,:]
        R=np.array([[w@(pi/period**2/np.sin(pi*(a+b+nodes[:,None]+nodes[None,:])/period)**2)@w
                     for b in c] for a in c])
        for n in [1,4,16,64,256,1024,4096,16384]:
            k=2*pi*np.arange(1,n+1)/period
            m=2*k*np.sinc(k/(2*pi))**4/period
            B=np.cos(S[:,:,None]*k)@m
            e=np.max(abs(B+R))
            if n==16384:
                assert e<1e-9
            rows.append(dict(period=period,modes=n,absolute_error=e,
                             min_cross=np.linalg.eigvalsh(-B)[0],
                             true_min=np.linalg.eigvalsh(R)[0],
                             centered=R[1,1],finite=-B[1,1]))
    save('seam-period',rows)


if __name__=='__main__':
    line()
    mesh()
    join()
    periodic()
