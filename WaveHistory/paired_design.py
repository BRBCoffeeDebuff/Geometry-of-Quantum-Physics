"""Design using only a nominal coherent probe response, no target outcomes."""
import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from four import score,S,END
from join import save

A=.28
DA=.0002
BIAS=.00001
CLIP=3.25
N=2_000_000
LIMIT=.71861615


def geometry(a):
    return math.exp(-2*a*a),a*a/math.sinh(a*a)


def witness(y,l):
    h=score(y)
    return -np.expm1(-2*A*np.clip(y,-CLIP,CLIP))*h/(h+l)


def moments(l,xi=1.,a=A):
    def weight(x):
        return math.exp(-.5*(x-2*a*math.sqrt(xi))**2)/math.sqrt(2*math.pi)
    def power(i):
        return quad(lambda x:weight(x)*float(witness(x,l))**i,-END,END,
          points=[-CLIP,-S,0,S,CLIP],epsabs=1.e-13,epsrel=1.e-13)[0]
    return power(1),power(2)


def infer(m,l,da=DA):
    c,t2=geometry(A+da)
    L=max(0.,m)/(1-c)
    if L>=1:
        raise ValueError('Check consistency with the calibration premises.')
    return max(0.,l*(t2/(1-L)-1))


def target(l):
    c,t2=geometry(A+DA)
    return (1-c)*(1-t2*l/(LIMIT+l))


def design():
    opt=minimize_scalar(lambda l:-infer(moments(l)[0]-BIAS,l),
         bounds=(.1,50),method='bounded',options={'xatol':1.e-7})
    l=round(opt.x,2)
    m,v=moments(l)
    # Safe range and absolute bound from the two factors separately.
    lo=-math.expm1(2*A*CLIP)/(l+1)
    hi=-math.expm1(-2*A*CLIP)/(l+1)
    return l,m,v,lo,hi


def reproduce():
    l,m,v,lo,hi=design()
    save("paired-design",[dict(lam=l,first=m,second=v,lo=lo,hi=hi,
         nominal=infer(m,l,0.),guarded=infer(m-BIAS,l),required=target(l))])


if __name__=='__main__':
    reproduce()
