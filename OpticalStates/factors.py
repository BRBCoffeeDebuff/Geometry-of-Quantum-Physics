"""One unknown input. Explicit paths, independent threshold sum, signed extension."""
from itertools import product
from math import ceil, exp, factorial, log, prod, sqrt
import numpy as np
from common import save
from rays import amplitudes, extend, general, propagate


def rows(a):
    # match 1 + a xy in a total-degree-two subspace
    u = np.sqrt(complex(a))/2
    return np.array([[1j*u,1j*u,1],[-1j*u,-1j*u,1],[u,-u,1],[-u,u,1]])/2


def paths():
    data = []
    for a in (1., -1., .35+.62j):
        B = rows(a)
        U = extend(B)
        assert len(U)==6
        for i in range(5):
            for j in range(5-i):
                k = 4-i-j
                amp = propagate(U,(i,j,k),4)*exp(-.5)/sqrt(factorial(k))
                expected = {(0,0):1,(1,1):a,(4,0):-a*a/16,
                            (0,4):-a*a/16,(2,2):a*a/8}.get((i,j),0)
                expected *= exp(-.5)*sqrt(factorial(i)*factorial(j))/16
                assert abs(amp-expected)<1e-13
                data.append(dict(a_re=a.real,a_im=a.imag,nx=i,ny=j,degree=i+j,
                                 path_re=amp.real,path_im=amp.imag,weight=abs(amp)**2,
                                 difference=abs(amp-expected)))
    save("factors-data",data)


def taps():
    B = rows(1.)
    x,y,b = B.T
    ratio = np.outer(x/b,y/b)
    plus = minus = 0
    hist = np.zeros((21,2))
    for n in product(range(1,18), repeat=4):
        k = sum(n)
        if k>20:
            continue
        z = np.array(n)
        a = np.sum(ratio*(np.outer(z,z)-np.diag(z)))
        w = exp(-1)*.25**k/(2*prod(factorial(j) for j in n))
        hist[k] += w*np.abs([1+a,1-a])**2
    assert np.max(abs(hist[4]-[2*exp(-1)/256,0]))<1e-13
    tab = []
    for r in (1.,.5,.25,.125,.0625,.03125,.015625):
        for cap in (8,12,16,20):
            plus,minus = sum(hist[j]*r**(j-4) for j in range(4,cap+1))
            tab.append(dict(tap=r,cut=cap,raw_plus=plus*r**4,raw_minus=minus*r**4,
                            scaled_plus=plus,scaled_minus=minus,
                            error_plus=plus-hist[4,0],error_minus=minus))
    save("factors-taps",tab)
    gap = hist[4,0]
    margin = .49*gap
    save("factors-test",[dict(plus=gap,minus=0.,threshold=.5*gap,bias=.01*gap,
                              directional_risk=.01,launches=ceil(log(100)/(2*margin**2)))])


def obstruction():
    # local analytic gap, thermal damping and the witness with an extra auxiliary
    delta,r,c = .16,.5,1.02
    Z = 1/(1-r*r)**2-c*(r*r+r**4)/2
    a,b = 1/(sqrt(2)*r),1/(2*r**2)
    f = sqrt(a)/2
    forms = np.array([[f,0,f],[1j*f,0,-1j*f],[0,sqrt(b),0]],complex)
    B,scale = general(forms,2)
    A = amplitudes(B,4,2)
    damped = {n:v*r**sum(n) for n,v in A.items()}
    def test(t):
        return (sum(abs(v)**2 for v in t.values())
                -c*abs(t[(1,0)]+t[(0,2)])**2/2)/Z
    value = test(damped)
    expect = exp(-1)*factorial(4)*scale**12*(1-c)/Z
    assert value<0 and abs(value/expect-1)<1e-11
    margin0 = .25/sqrt(2)-delta*exp(.25**2/2)
    margin1 = (sqrt(3)-1)/2-delta*exp(1.25**2/2)
    slack = 1-c*(1-delta**2)
    assert min(margin0,margin1,slack)>0
    save("factors-gap",[dict(d=delta,margin0=margin0,margin1=margin1,c=c,r=r,Z=Z,
                             slack=slack,signed_direction=(1-c)/Z/((r**-2+r**-4)/2),
                             scale=scale,six_rows=value,formula=expect)])
    data = []
    for eps in np.geomspace(.01,1.,101):
        # actual optical path amplitudes including the higher term
        raw = np.array([[a,0,eps],[0,1j*sqrt(b/eps),1],[0,-1j*sqrt(b/eps),1]])
        scale = .95/np.linalg.norm(raw,2)
        U = extend(scale*raw)
        t = {}
        for i in range(4):
            for j in range(4-i):
                k = 3-i-j
                t[i,j] = (propagate(U,(i,j,k),3)*r**(i+j)
                          /sqrt(factorial(k))/scale**3)
        cut = test({n:v for n,v in t.items() if sum(n)<=2})
        full = test(t)
        assert abs(cut-(eps**2+1-c)/Z)<1e-10
        assert abs(full-cut-1/(4*eps**2*Z))<1e-9 and full>0
        data.append(dict(eps=eps,scale=scale,cut_numerator=cut*Z,
                         full_numerator=full*Z,actual=exp(-1)*scale**6*full))
    save("factors-tail",data)


if __name__=="__main__":
    paths()
    taps()
    obstruction()
