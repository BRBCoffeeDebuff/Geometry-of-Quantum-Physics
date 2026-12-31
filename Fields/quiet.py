"""A compact interval mode in two coordinates. No sampling noise."""
import numpy as np
from math import factorial
from scipy.special import spherical_jn
from scipy.integrate import simpson
from scipy.optimize import brentq
from regions import save,grid
from fixed import inputs,spectrum


def thermal(k):
    # k/(1-exp(-2 pi k)) with the value at zero and no large exponential.
    x = abs(np.asarray(k))
    w = np.divide(x,-np.expm1(-2*np.pi*x),out=np.full_like(x,1/(2*np.pi),dtype=float),
                  where=x!=0)
    return w*np.exp(2*np.pi*np.minimum(k,0.))


def reduce_mode(A,B,M):
    # Real anomalous covariance here, phase chosen by symmetry.
    c = A-B
    assert c > 0 and A*B >= M**2-1e-13
    off = 2*M/(A+B+np.sqrt((A+B)**2-4*M*M))
    return off,(B-2*off*M+off**2*A)/(A-2*off*M+off**2*B)


def transformed(c,sigma):
    # Frequencies dual to s. Exact Gaussian transforms and analytic derivative cost.
    u,w = grid(64)
    k = (np.arange(0,np.ceil(c+12*sigma))[:,None]+u).ravel()
    weights = np.tile(w,len(k)//len(w))
    plus = np.sqrt(2*np.pi)/sigma*np.exp(-.5*((k-c)/sigma)**2)
    neg = np.sqrt(2*np.pi)/sigma*np.exp(-.5*((k+c)/sigma)**2)
    wp,wm = thermal(k),thermal(-k)
    A = weights@(wp*plus**2+wm*neg**2)
    B = weights@(wm*plus**2+wp*neg**2)
    M = weights@((wp+wm)*plus*neg)
    e = np.exp(1/(4*sigma**2))
    total = 2*np.pi**1.5/sigma*((c*c+sigma*sigma/2)*(1+e)+e/4)
    return np.array([A,B,M,total])


def physical(c,sigma,R,n,pad,cut,squeeze=0.):
    # Physical-time sampling. Padding refines the frequency spacing.
    t = (2*np.arange(n)/n-1)*R
    f = np.zeros(n,complex)
    s = np.log((R+t[1:])/(R-t[1:]))
    f[1:] = np.exp(-.5*(sigma*s)**2-1j*c*s)
    f = f-squeeze*f.conj()
    N = n*pad
    F = np.fft.ifft(f,n=N)*(2*R*pad)
    ix = np.arange(int(round(cut*pad/np.pi))+1)
    assert ix[-1] < N/2
    freq = ix*np.pi/(R*pad)
    # Time origin factors cancel, including in F(w) F(-w).
    x,y = F[ix], F[-ix]
    vals = np.array([abs(x)**2,abs(y)**2,(x*y).real,freq*abs(x)**2,freq*abs(y)**2])
    return simpson(vals*freq,x=freq,axis=1)


def bound(E):
    # Solve x/(1-exp(-x)) = pi E. If E is too small no ratio <=1 can work.
    if np.pi*E <= 1:
        return 1.
    x = brentq(lambda z: z/(-np.expm1(-z))-np.pi*E,1.e-14,np.pi*E+1)
    return np.exp(-x)


def check_gaussians():
    checks,rows = [], []
    for c,sigma,R in [(2.,1.,1.),(2.,1.,.4),(2.,1.,3.),(3.,.85,1.),(1.,1.25,1.)]:
        ref = transformed(c,sigma)
        z,ratio = reduce_mode(*ref[:3])
        for n,pad,cut in [(256,32,256),(1024,32,256),(4096,4,256),
                          (4096,16,256),(4096,64,32),(4096,64,128),
                          (4096,64,512),(8192,128,1024)]:
            A,B,M,P,Q = physical(c,sigma,R,n,pad,cut)
            err = abs(np.array([A,B,M,R*(P+Q)])-ref)
            rz,raw = reduce_mode(A,B,M)
            checks.append(dict(carrier=c,sigma=sigma,radius=R,points=n,padding=pad,
                               cutoff=cut,abs_plus=err[0],abs_minus=err[1],abs_cross=err[2],
                               abs_total=err[3],ratio_error=abs(raw/ratio-1),
                               radius_mean_plus=R*P/A))
        assert max(err) < 1.e-6 and abs(raw/ratio-1) < 1.e-5
        a,b,m,p,q = physical(c,sigma,R,n,pad,cut,z)
        assert abs(m/a) < 1.e-6 and abs(b/a/ratio-1) < 1.e-5
        mean = R*p/a
        assert ratio >= bound(mean)
        rows.append(dict(carrier=c,sigma=sigma,radius=R,raw_ratio=ref[1]/ref[0],
                         squeeze=z,normal_ratio=ratio,anomalous=m/a,
                         mean_plus=p/a,mean_minus=q/b,scaled_mean=mean,
                         scaled_total=R*(p+q)/a,floor=bound(mean)))
    save("quiet-profiles",rows)
    save("quiet-refinement",checks)
    print("Primary",rows[0])
    print("Final profile errors",max(max(row[key] for key in row if key.startswith("abs_"))
                                     for row in checks[7::8]),
          max(row["ratio_error"] for row in checks[7::8]))


def polynomial():
    # Independent data from 26F. Add a deliberately squeezed input.
    rows = []
    for m in (3,2,5):
        r = inputs(m)[0]
        p,q = spectrum(m,2048,24)[1]
        for z in (0.,.3,-.8):
            # A real two-direction squeeze. Compute the physical cross energy directly.
            u,w = grid(24)
            k = ((np.arange(512)[:,None]+u)*4).ravel()
            w = np.tile(4*w,512)*k
            h = (2**(m+1)*factorial(m))*k**(-m)
            F,G = h*spherical_jn(m,k),h*spherical_jn(m+1,k)
            t = (w@(G**2)/(w@(F**2)))**.25
            x,y = t*F+G/t,t*F-G/t
            a,b = x+z*y,y+z*x
            A,B,M = w@(a*a),w@(b*b),w@(a*b)
            E = w@(k*a*a)/A
            restore,ratio = reduce_mode(A,B,M)
            assert abs(ratio-r) < 1e-9 and abs(z-restore)<1e-9
            assert B/A >= bound(E)
            rows.append(dict(power=m,squeeze=z,raw_ratio=B/A,raw_mean=E,raw_floor=bound(E),
                             normal_ratio=ratio,normal_mean=p,normal_floor=bound(p),minus_mean=q))
    save("quiet-polynomial",rows)


def proposal():
    E,eta,error = 2.,.8,.0001
    r = bound(E)
    p = eta*r/(1-(1-eta)*r)-error
    count = int(np.ceil(np.log(.05)/np.log1p(-p)))
    assert (1-p)**count <= .05 < (1-p)**(count-1)
    save("quiet-gates",[dict(moment_cap=E,ratio_floor=r,eta=eta,absolute_bias=error,
                             observed_floor=p,gates=count,prob_zero_at_floor=(1-p)**count)])
    print("Gate design",r,p,count)


if __name__ == "__main__":
    check_gaussians()
    polynomial()
    proposal()
