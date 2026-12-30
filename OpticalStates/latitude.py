"""48H. Read the projected phase of two equal-frequency exchanges."""
from math import pi,sqrt,sin,cos
import numpy as np
from scipy.special import gammaln
from scipy.stats import binom
from scipy.sparse.linalg import expm_multiply
from finitering import gates,spin
from turnerase import cell
from common import save


def seed(N,z):
    if abs(z)==1:
        w=np.zeros(N+1)
        w[0 if z>0 else -1]=1
        return w
    k=np.arange(N+1)
    g=(k*np.log((1-z)/2)+(N-k)*np.log((1+z)/2)-gammaln(1+k)-gammaln(1+N-k))/2
    w=np.exp(g-max(g))
    return w/np.linalg.norm(w)


def two_mode(N,z,a,b):
    h=a/sqrt(2*N)
    k=b/sqrt(2*N)
    U=np.array([[cos(h),-sin(h)],[sin(h),cos(h)]])
    V=np.array([[cos(k),1j*sin(k)],[1j*sin(k),cos(k)]])
    w=np.sqrt([(1+z)/2,(1-z)/2])
    return np.vdot(V@U@w,U@V@w)**N


def probe(N,z,a,b):
    f=seed(N,z)
    X,Y,Z=spin(N)
    U,V=gates(N,a,b)
    x,y=expm_multiply(U,f),expm_multiply(V,f)
    c=np.vdot(expm_multiply(V,x),expm_multiply(U,y))
    control=two_mode(N,z,a,b)
    assert abs(c-control)<1.e-7
    j=N/2
    center=b*sqrt(j)*sqrt(1-z**2)
    phases=np.array([f,x,y*np.exp(-1j*center)])
    score=np.linalg.norm(phases.sum(axis=0))**2/9
    d1,d2=np.exp(-a**2/4),np.exp(-(b*z)**2/4)
    limit=(3+2*(d1+d2+d1*d2*cos(a*b*z/2)))/9
    area=np.exp(-1j*a*b*z)
    assert abs(np.sum(f*f*Z)/j-z)<1.e-8
    assert abs(np.sum(f*f*(Z/j-z)**2)-(1-z*z)/N)<1.e-8
    return dict(N=N,z=z,turn=a*b/(2*pi),cre=c.real,cim=c.imag,pred_re=area.real,
                pred_im=area.imag,error=abs(c-area),bright=(1+c.real)/2,
                direct=score,limit=limit,check=abs(c-control))


def masks():
    rows=[]
    for p,q in [(0,1),(1,2),(-1,2),(1,3),(1,1),(-1,1)]:
        r=p/q/2
        den=next(k for k in range(1,20) if k*p%(2*q)==0)
        num=int(round(den*r))
        # Adjoint Laplacian of the rational magnetic cell.
        M=np.roll(np.eye(den),1,axis=0)
        Z=np.diag(np.exp(2j*pi*r*np.arange(den)))
        A=np.kron(M.conj(),M)+np.kron(Z.conj(),Z)
        eig=np.linalg.eigvalsh(4*np.eye(den*den)-A-A.conj().T)
        gap=eig[1] if den>1 else 0.
        assert abs(gap-(4*sin(pi/den)**2 if den>1 else 0.))<1.e-8
        rows.append(dict(z=p/q,turn=r,order=den,classical=cell(num,den)[0],
                        qubit_miss=max(0,1-2/den)*gap/18))
    save("latitude-gap",rows)


def trial():
    a=(1+two_mode(256,1,sqrt(pi),sqrt(pi)).real)/2+.005
    b=(1+two_mode(256,.5,sqrt(pi),sqrt(pi)).real)/2-.005
    for n in range(1,1000):
        k=int(binom.ppf(.99,n,a))+1
        x=binom.sf(k-1,n,a)
        y=binom.cdf(k-1,n,b)
        if max(x,y)<.01:break
    assert max(x,y)<.01
    save("latitude-test",[dict(n=n,cut=k,alpha=x,beta=y,full=a,half=b)])


if __name__=="__main__":
    save("latitude-data",[probe(n,z,a,b) for n in (16,64,256,1024,4096)
                          for a,b in [(sqrt(pi),sqrt(pi)),(1.4,2.7)]
                          for z in (1.,.5,1/3,0.,-.5,-1.,sqrt(.5))])
    masks()
    trial()
    save("latitude-scan",[dict(N=n,z=z,bright=(1+two_mode(n,z,sqrt(pi),sqrt(pi)).real)/2,
                               local=(1+cos(pi*z))/2)
                          for n in (16,256,4096) for z in np.linspace(-1,1,151)])
