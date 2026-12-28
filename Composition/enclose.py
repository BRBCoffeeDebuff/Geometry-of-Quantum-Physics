"""Bound the T=8 row means. Exact rational inputs and truncation bounds, binary64 integration."""
from fractions import Fraction as F
from math import factorial, fsum
from ctypes import CDLL,c_double,c_int
from tempfile import TemporaryDirectory
from pathlib import Path
import subprocess
import numpy as np
from numpy.ctypeslib import ndpointer
from remote import ROOT, write, SETTINGS

ORDER=64
STEPS=512


def legendre(t,n):
    # j! times denominator**j times P_j(t), computed with integers.
    a,b=t.numerator,t.denominator
    q,r=1,a
    for j in range(2,n+1):
        q,r=r,(2*j-1)*a*r-(j-1)**2*b*b*q
    return F(r,factorial(n)*b**n)


def nodes(n):
    centers=np.polynomial.legendre.leggauss(n)[0]
    points,weights=[],[]
    previous=F(-1)
    eps=F(1,2**44)
    for center in centers:
        z=F(float(center))
        a,b=z-eps,z+eps
        assert previous<a<b<1
        sign=legendre(a,n)>0
        assert sign!=(legendre(b,n)>0)
        for _ in range(32):
            m=(a+b)/2
            if (legendre(m,n)>0)==sign:
                a=m
            else:
                b=m
        previous=b
        m=(a+b)/2
        x=float((m+1)/2)
        assert max(abs(F(x)-(a+1)/2),abs(F(x)-(b+1)/2))<F(1,10**15)
        assert min(x,1.-x)>.0003
        # Half weight on [0,1]. Bound P_{n-1} by its value at m plus a derivative bound.
        d=abs(legendre(m,n-1))
        e=n*n*(b-a)
        assert d>e and a*b>0
        lo=(1-max(a*a,b*b))/(n*(d+e))**2
        hi=(1-min(a*a,b*b))/(n*(d-e))**2
        wt=float((lo+hi)/2)
        assert lo>0 and max(abs(F(wt)/lo-1),abs(F(wt)/hi-1))<F(1,10**11)
        points.append(x)
        weights.append(wt)
    return np.array(points),np.array(weights)


def controls():
    # Machin identity and a rational alternating sum enclosure for pi.
    def atan_bounds(n):
        lower=sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(20))
        return lower,lower+F(1,41*n**41)
    a,b=atan_bounds(5)
    c,d=atan_bounds(239)
    pi=16*a-4*d
    assert (16*b-4*c)-pi<F(1,10**26)
    assert F(22,7)**38/factorial(38)<F(1,10**23)
    data=[]
    for k in range(2*STEPS+1):
        s=F(k,2*STEPS)
        h=F(-7,10)+F(7,5)*s*s*(3-2*s)
        y=pi*(2*s-1)
        term=total=F(1)
        for j in range(1,19):
            term*=(-y*y)/((2*j-1)*2*j)
            total+=term
        g=(1+total)/10
        assert max(abs(F(float(v))-v) for v in (h,g))<F(1,10**15)
        data.append((float(h),float(g)))
    return np.array(data)


def errors():
    rho=F(133,100)
    eta=(rho+1/rho-2)/4
    # Imaginary detuning <= p/[2(p-eta)] for p >= 1/20. The product of two
    # analytic evolution amplitudes is bounded by exp(16*imaginary_detuning).
    assert 16*F(1,20)/(2*(F(1,20)-eta))<14
    assert sum(F(1,factorial(j)) for j in range(10))+F(2,factorial(10))<F(11,4)
    cub=12*F(11,4)**14/(rho-1)/rho**(2*ORDER-3)
    # On time disks of radius 1/12: norm T*H <=11. Both propagators are bounded by 3.
    u=F(12,STEPS)
    local=6*u**5/(1-u)
    # Includes the arithmetic allowance per step.
    a=STEPS*(local+F(1,10**10))
    assert a<F(1,10000)
    state=a/(1-a)
    time=(2+state)*state
    # Grid coordinates, all weights, final squaring and summation.
    numeric=F(1,10**7)
    err=cub+time+numeric
    assert err<F(1,10000)
    print('Mean error budgets',float(cub),float(time),float(numeric),float(err),flush=True)
    return float(cub),float(time),float(numeric)


def run():
    e=errors()
    g,w=nodes(ORDER)
    a,b,c=[v.ravel() for v in np.meshgrid(g,g,g,indexing='ij')]
    wt=np.einsum('i,j,k->ijk',w,w,w).ravel()*6*a*(1-a)
    assert abs(fsum(wt)-1)<1e-13 and np.all(wt>0)
    x=np.column_stack([a*b,a*(1-b),(1-a)*c,(1-a)*(1-c)])
    pulse=controls()
    print('Checked pulse, nodes and weights',len(x),flush=True)
    rows=[]
    with TemporaryDirectory() as td:
        file=Path(td)/'checked.so'
        subprocess.run(['g++','-O3','-std=c++17','-fopenmp','-ffp-contract=off',
                        '-fno-fast-math','-shared','-fPIC',str(ROOT/'forward.cpp'),
                        '-o',str(file)],check=True)
        fun=CDLL(str(file)).checked
        arr=ndpointer(dtype='float64',flags='C_CONTIGUOUS')
        fun.argtypes=[c_int,c_int,c_double,arr,arr,arr,arr]
        fun.restype=None
        for name in ['balanced','biased']:
            out=np.empty((len(x),5))
            fun(len(x),STEPS,8.,x,SETTINGS[name],out,pulse)
            mean=fsum(wt*(out[:,1]+out[:,2]))
            assert np.max(abs(out.sum(axis=1)-1))<1e-8
            assert abs(mean-round(mean,6))<.0000006
            low,high=round(mean,6)-.0001,round(mean,6)+.0001
            assert sum(e)+1e-6<.0001
            rows.append([name,ORDER,STEPS,mean,*e,low,high])
            print(name,mean,low,high,flush=True)
    assert rows[1][-1]<rows[0][-2]
    write('enclosure.csv','setting order steps estimate cubature_budget time_budget other_budget '
          'lower upper',rows)


if __name__=='__main__':
    run()
