"""Randomized calibration checks in measured displacement coordinates."""
from math import ceil,log
import numpy as np
from scipy.linalg import expm
from scipy.special import roots_hermitenorm
from common import save


def predicted(g,a,beta):
    # beta is the fraction of the commanded random displacement left on output.
    C=np.array([g*g,g**(-2)])
    A=2-a+(a+2*beta**2)*C
    return 2/np.sqrt(np.prod(A))*(1-a*np.sum(C/A))


def number(g,a,L):
    # Direct squeeze of a single number vector, then ordinary detection loss.
    b=np.diag(np.sqrt(np.arange(1,L)),1)
    M=(b.T@b.T-b@b)*(np.log(g)/2)
    psi=expm(M)[:,1]
    return np.dot(psi**2,(1-a)**np.arange(L)),np.linalg.norm(psi[-4:])**2


def incident(g,a,beta,n):
    # Integrate the signed one-excitation Wigner function against the quiet
    # effect, averaged over the Gaussian loss bath and residual reference.
    x,w=roots_hermitenorm(n)
    w=w/np.sqrt(2*np.pi)
    q,p=np.meshgrid(x,x)
    y,z=g*q,p/g
    vx=1-a+2*(beta*g)**2
    vp=1-a+2*(beta/g)**2
    quiet=2*np.exp(-a/2*(y*y/(1+vx)+z*z/(1+vp)))/np.sqrt((1+vx)*(1+vp))
    return np.sum(np.outer(w,w)*(q*q+p*p-1)*quiet)


def displaced(g,a,beta,n):
    # Average the recovered quiet scan directly over random reference values.
    s=np.array([g,1/g])
    A=2-a+a*s**2
    x,w=roots_hermitenorm(n)
    u=beta*s[:,None]*x/np.sqrt(2)
    weight=np.exp(-2*u**2/A[:,None])*w/np.sqrt(2*np.pi)
    base=np.sum(weight,axis=1)
    second=np.sum(weight*u**2,axis=1)
    out=1-a*np.sum(s**2/A)+4*a*np.sum((s/A)**2*second/base)
    return out*np.prod(base)*2/np.sqrt(np.prod(A))


def readout():
    rows=[]
    cut=[]
    for g in [1.,1.3,2.,3.]:
        for a in [.5,1.]:
            for beta in [0.,.1,.5,1.]:
                p=predicted(g,a,beta)
                for n in [16,64,256,1024]:
                    y=incident(g,a,beta,min(n,256))
                    z=displaced(g,a,beta,n)
                    rows.append(dict(gain=g,transmission=a,residual=beta,exact=p,
                                     input_nodes=min(n,256),jitter_nodes=n,
                                     input_wigner=y,average=z,input_error=abs(y-p),
                                     jitter_error=abs(z-p)))
                assert max(abs(y-p),abs(z-p))<1e-8
            p=predicted(g,a,0)
            for L in [8,16,32,64,128,256]:
                u,b=number(g,a,L)
                cut.append(dict(gain=g,transmission=a,cutoff=L,exact=p,
                                fock=u,error=abs(p-u),last_four=b))
            assert abs(p-u)<1e-8
    save("calibrate-data",rows)
    save("calibrate-cut",cut)
    p,q=predicted(2.,.5,0.),predicted(2.,.5,1.)
    gap=abs(p-q)
    beta=.003
    assert gap/2>beta
    n=ceil(log(100)/(2*(gap/2-beta)**2))
    save("calibrate-test",[dict(compensated=p,uncompensated=q,gap=gap,midpoint=(p+q)/2,
                                bias=beta,alpha=.01,launches=n)])


def exceptions():
    rows=[]
    # Swap two distinct one-excitation labels 0 and 2. Draws supported in
    # [-.5,.5]^2 can hit the first, never the second.
    for n in [1,2,3,4,5,8,9,16,17,32,33,64,65,128,129]:
        u=(np.arange(n)+.5)/n-.5
        x,y=np.meshgrid(u,u)
        hit=(x==0)&(y==0)
        w=4*np.exp(-4)
        rows.append(dict(nodes=n,hit=hit.sum(),compensated=np.mean(hit*w),
                         continuous=0.,atom_01=.01*w,fixed_zero=w))
    save("calibrate-null",rows)


def stability():
    rows=[]
    for freq in [0.,1.,2.,4.,6.,8.,10.,12.,16.,20.,24.]:
        truth=.4*np.exp(-freq**2/4)
        for n in [16,64,256,512]:
            x,w=roots_hermitenorm(n)
            y=.4*np.dot(w,np.cos(freq*x/np.sqrt(2)))/np.sqrt(2*np.pi)
            rows.append(dict(frequency=freq,n=n,raw=.4,blurred=truth,numeric=y,
                             absolute_error=abs(y-truth)))
        assert abs(y-truth)<1e-11
    save("calibrate-blur",rows)


if __name__=="__main__":
    readout()
    exceptions()
    stability()
