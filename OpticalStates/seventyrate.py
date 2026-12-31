"""43Z. Three shapes for a target contrast. All counts are design calculations."""
from fractions import Fraction as F
from itertools import combinations
from math import ceil,log,sqrt,pi
import numpy as np
from scipy.optimize import linprog
from scipy.special import roots_legendre
from scipy.stats import binom
from common import save
from threepoints import triad


A = np.array([[1,2,0],[1,0,1],[0,1,2]])
edge = np.array([0,1,0])
shapes = np.array([[.4,-.2,-.2],[.4,.1,-.5],[.1,.1,-.2]])


def realize(h):
    planar = 2*h@triad/3
    t = planar+np.array([0.,0.,sqrt(max(0.,1-planar@planar))])
    assert abs(t@t-1)<1e-12 and abs(triad@t-h).max()<1e-12
    return t


def bump(x):
    return x+.2*np.sign(x)*np.maximum(0.,1-abs(abs(x)-.4)/.08)


def finite():
    assert list(np.array([1,4,-2])@A)==[5,0,0]
    assert [5*F(2,5)+4*F(-1,2),5*F(3,5)+4*F(-1,2)]==[0,1]
    shape_rows = []
    for i,h in enumerate(shapes):
        t = realize(h)
        G = np.vstack((triad,t))@np.vstack((triad,t)).T
        fake = bump(G)
        shape_rows.append(dict(i=i+1,x=h[0],y=h[1],z=h[2],tx=t[0],ty=t[1],tz=t[2],
                               gram=np.linalg.eigvalsh(G).min(),excess=G[:3,3].sum(),
                               fake=fake[:3,3].sum(),fake_eig=np.linalg.eigvalsh(fake).min()))
    save("seventyrate-shapes",shape_rows)
    laws = []
    for d in [0,1e-8,1e-7,1e-6,1e-5,1e-4,.001,.005,.01,.05]:
        b = -.5+2*d
        rho = sqrt(12*d)
        for k in (1,2,3):
            for ids in combinations(range(3),k):
                r = np.array(ids)
                constraints = np.vstack([A[r],-A[r]])
                limits = np.r_[rho-edge[r]*b,rho+edge[r]*b]
                endpoints = []
                for sign in [1,-1]:
                    sol = linprog([sign,0,0],A_ub=constraints,b_ub=limits,bounds=(-1.,1.),method="highs")
                    assert sol.success
                    endpoints.append((1+sol.x[0])/2)
                center = .7-.8*d
                half = .7*rho
                laws.append(dict(delta=d,subset="".join(str(i+1) for i in ids),
                                 low=endpoints[0],high=endpoints[1],center=center,half=half))
                if k==3 and d<=.001:
                    assert np.max(abs(np.array(endpoints)-center-[-half,half]))<1e-10
    save("seventyrate-data",laws)
    print(laws[6],laws[34])


def recursion():
    rows = []
    for target in [.4,sqrt(2)/5,-1/pi,.89]:
        for m in [1,2,3,4,6,8,12,16,24,32]:
            x = target
            mul,base = 1.,0.
            if abs(x)>.5:
                realize(np.array([x,-x/2,-x/2]))
                mul,x = -2.,-x/2
            for i in range(m):
                sign = .5 if x>=0 else -.5
                realize(np.array([x,x,-2*x]))
                realize(np.array([sign,2*x-sign,-2*x]))
                base += mul*sign/2
                x,mul = 2*x-sign,mul/2
            assert abs(base+mul*x-target)<1e-13
            rows.append(dict(target=target,m=m,terminal=x,estimate=base,remainder=mul*x,
                             diameter=2*abs(mul),probability_error_bound=abs(mul)*.75))
    save("seventyrate-depth",rows)


def twist(x,t,beta):
    # Axis of the twist expressed in the frame fixed by the pair.
    a,b,c = t
    d = a*x+b*sqrt(1-x*x)
    angle = beta*(d-a)
    return a*d+(x-a*d)*np.cos(angle)-c*sqrt(1-x*x)*np.sin(angle)


def orientation():
    rows = []
    for beta in [0.,.1,1.,pi]:
        for n,m in [(2,4),(4,8),(8,16),(16,32),(32,64),(64,128)]:
            u,w = roots_legendre(n)
            xy = np.sqrt(1-u[:,None]**2)*np.exp(2j*pi*np.arange(m)/m)
            axis = u[:,None],xy.real,xy.imag
            def averaged(x):
                return w@twist(x,axis,beta).mean(axis=1)/2
            moments = np.array([averaged(x) for x in [.4,-.2,.1,-.5]])
            D = A@moments[:3]+edge*moments[3]
            delta = (moments[3]+.5)/2
            rows.append(dict(beta=beta,n=n,m=m,delta=delta,match=(1+moments[0])/2,
                        fixedA=(1+twist(.4,[0,0,1],beta))/2,
                        fixedB=(1+twist(.4,[0,1,0],beta))/2,
                        maxsum=max(abs(D)),budget=sqrt(max(0.,12*delta))))
            if n>=32:
                assert rows[-1]["maxsum"]<rows[-1]["budget"]+1e-10
    save("seventyrate-orientation",rows)


def precision():
    rows=[]
    for d in [1e-3,1e-4,1e-5,1e-6]:
        for e in [0.,1e-6,1e-5]:
            bound = .7*sqrt(12*d+e)+.8*d
            rows.append(dict(delta=d,e=e,bound=bound,threshold=.25+d/2,
                        systematic=d/10,statistical=.4*d,calibrations=ceil(log(500)/(2*(.4*d)**2))))
    save("seventyrate-precision",rows)
    print(rows[6])
    cases = []
    for bias in [0,.005,.01,.02,.03]:
        for n in range(1,20000):
            k = int(binom.ppf(.992,n,.7+bias))+1
            size = binom.sf(k-1,n,.7+bias)
            miss = binom.cdf(k-1,n,.8-bias)
            if size<=.008 and miss<=.01:
                cases.append(dict(bias=bias,n=n,k=k,size=size,miss=miss))
                break
    save("seventyrate-sampling",cases)
    print(cases[2])


if __name__=="__main__":
    finite()
    recursion()
    orientation()
    precision()
