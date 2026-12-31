"""51O. Sharp logarithmic cost of reading a moving phase alphabet."""
from functools import lru_cache
from math import pi,sin,cos,tan,log,exp
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq
from common import save


def limit(m):
    return 1/(2*pi*tan(pi/(2*m)))


def converse(m,e):
    c=4*limit(m)
    a=c*(1-e)
    b=e/(m*sin(pi/(2*m))**2)
    return 0. if b>=a else (a-b)*log(a/b)/4


@lru_cache(None)
def disk(m,r,n):
    a=pi/m
    u,w=roots_legendre(n)
    s=a*u
    w=w/(2*m)
    v=(np.cos(s)-cos(a))/(1-cos(a))
    norm=w@(v**r)
    h=v**r/norm
    # Combine the inside-inside coefficient of each log h in the pair sum.
    diff=s[:,None]-s[None,:]
    np.fill_diagonal(diff,pi)
    pair=(h[:,None]-h[None,:])/np.sin(diff/2)**2
    inside=w*(pair@w)/4
    outside=w*h*sin(a)/(2*pi*(np.cos(s)-cos(a)))
    hp=-r*v**(r-1)*np.sin(s)/((1-cos(a))*norm)
    diag=(w*hp)**2/2
    return h,inside,outside,diag


def direct(m,r,R,n):
    h,ins,out,diag=disk(m,r,n)
    delta=exp(-R)
    p=(1-delta)*h+delta
    C=(1-delta)*((ins+out)@(np.log(p)+R))+(1-delta)**2*np.sum(diag/p)
    return C,out.sum()


def coeff(m,r,R,n):
    a=pi/m
    v=np.maximum(np.cos(2*pi*np.arange(n)/n)-cos(a),0.)/(1-cos(a))
    h=v**r/np.mean(v**r)
    p=exp(-R)+(1-exp(-R))*h
    b=np.fft.fft(np.log(p))/n
    b[0]/=2
    b[n//2:]=0.
    f=np.exp(np.fft.ifft(b)*n)
    mass=abs(np.fft.fft(f)/n)**2
    return np.arange(n)@mass,max(abs(abs(f)**2-p))


def masks(m,n):
    # Pick just one of m endpoints for each of n disclosed offsets.
    a=pi/m
    x=2*a*((np.arange(n)+.5)/n-.5)
    chosen=np.where(np.sin(5*m*x+.3)>0,0,m-1)
    t=x[:,None]+np.arange(m)*2*a
    wrong=np.arange(m)!=chosen[:,None]
    K=np.minimum(1/np.sin(t/2)**2,1/sin(a/2)**2)
    base=np.sum(K[:,1:])/(m*n)
    broken=np.sum(K[wrong])/(m*n)
    assert broken>=base-1.e-10 and abs(base-4*limit(m))<2.e-6
    # The known-alphabet measurement rotates with this list.
    U=np.exp(2j*pi*np.outer(np.arange(m),np.arange(m))/m)/np.sqrt(m)
    assert abs(U.conj().T@U-np.eye(m)).max()<1.e-12
    return dict(m=m,analytic=4*limit(m),arc=base,disconnected=broken,
                early_budget=(m-1)/2,early_error=0.)


def main():
    runs=[]
    curves=[]
    for m in [2,3,5,7]:
        for r in [4,12,48,192]:
            for R in [2,6,14,32,80,200,500]:
                e=exp(-R)*(1-1/m)
                C,slope=direct(m,r,R,384)
                low=converse(m,e)
                assert C>=low-1.e-8 and slope>limit(m)
                runs.append(dict(m=m,r=r,R=R,error=e,mean=C,required=low,
                    ratio=C/(-log(e)),slope=slope,optimal_slope=limit(m)))
        for r,R in [(4,6),(12,14)]:
            for n in [32,64,128,256,512]:
                C,_=direct(m,r,R,n)
                alt,bias=coeff(m,r,R,n*64)
                if n==512:
                    assert max(abs(C-alt),bias)<1.e-5
                curves.append(dict(m=m,r=r,R=R,n_gauss=n,n_fft=n*64,boundary=C,
                    coefficient=alt,difference=C-alt,intensity_error=bias))
    save("clockrate-data",runs)
    save("clockrate-mesh",curves)
    save("clockrate-mask",[masks(m,4096) for m in [2,3,5,7]])
    print(max(abs(a["difference"]) for a in curves if a["n_gauss"]==512))
    for m in [2,3,5,7]:
        print(m,1/limit(m),brentq(lambda e:converse(m,e)-(m-1)/2,1.e-12,.9))


if __name__=="__main__":
    main()
