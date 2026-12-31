"""48E. Restore three coherent alternatives with one classical phase message."""
from math import exp,sqrt,pi,gcd
import numpy as np
from scipy.stats import binom
from common import save


def cell(p,q,ph=None):
    if ph is None:ph=0 if q%2 else pi/(3*q)
    X=np.roll(np.eye(q),1,axis=0)*np.exp(1j*ph)
    Z=np.diag(np.exp(1j*(2*pi*p*np.arange(q)/q-ph)))
    A=np.eye(q)+X+Z
    eig,v=np.linalg.eigh(A.conj().T@A)
    return eig[-1]/9, v[:,-1],ph


def wave(p,q,J,w,N,shape=1.,n=100.):
    # Evaluate the shifted waves on a real line. Dimensionless position in units of a.
    a=sqrt(2*pi*p/q)*shape
    b=2*pi*p/(q*a)
    cap,v,ph=cell(p,q)
    start=int(np.ceil(8*J))
    m=np.arange(-start,start+1)
    z=m[:,None]+np.arange(-N//2,N//2)[None,:]/N
    A=(v[m%q]*np.exp(-1j*m*ph-m*m/(4*J**2)))[:,None]
    f=A*np.exp(-(z-m[:,None])**2/(4*w*w))
    f/=np.linalg.norm(f)
    u=np.zeros_like(f)
    u[1:]=f[:-1]
    v=np.exp(1j*(a*b*z-ph))*f
    g=np.array([x.ravel() for x in (f,u,v)])
    G=g.conj()@g.T
    direct=np.linalg.norm(f+u+v)**2/9
    nu=1/(sqrt(1+n/2)+sqrt(n/2))**2
    noise=np.exp(-nu*np.array([[0.,a*a,b*b],[a*a,0.,a*a+b*b],[b*b,a*a+b*b,0.]])/2)
    final=(G*noise).sum().real/9
    # Each narrow peak lies wholly in its cell to numerical tolerance.
    amp=A.ravel()/np.linalg.norm(A)
    moved=np.r_[0.,amp[:-1]]
    B=np.exp(1j*(m*a*b-ph))
    damp=exp(-.5*(a*b*w)**2)
    cross=np.vdot(amp,moved)+damp*np.vdot(amp+moved,B*amp)
    semi=(3+2*cross.real)/9
    assert abs(direct-semi)<1.e-6 and max(direct,final)<cap+1.e-7
    return dict(p=p,q=q,shape=shape,J=J,width=w,steps=N,n=n,cap=cap,direct=direct,
                predicted=semi,finite=final,uv=G[1,2].real)


def scan():
    rng=np.random.default_rng(4805)
    rows=[]
    for q in range(1,32):
        for p in range(1,q+1):
            if gcd(p,q)!=1:continue
            best=cell(p,q)[0]
            # Direct spectral checks at arbitrary independent boundary phases.
            check=[]
            for A,B in rng.uniform(-pi,pi,size=(17,2)):
                S=np.eye(q)+np.roll(np.eye(q),1,axis=0)*np.exp(1j*A)
                S+=np.diag(np.exp(1j*(B+2*pi*p*np.arange(q)/q)))
                check.append(np.linalg.svd(S,compute_uv=False)[0]**2/9)
            assert max(check)<best+1.e-8
            rows.append(dict(p=p,q=q,area=p/q,best=best,sampled=max(check)))
    save("turnerase-spectrum",sorted(rows,key=lambda r:r['area']))


def controls():
    rows=[]
    for r in (1.,.5,1/3):
        a=b=sqrt(2*pi*r)
        f=(3+2*(exp(-a*a/4)+exp(-b*b/4)+exp(-(a*a+b*b)/4)*np.cos(a*b/2)))/9
        rows.append(dict(area=r,vacuum=f,separate_pairs=1.,common=cell(1,round(1/r))[0]))
    save("turnerase-control",rows)
    # Half turn with a calibrated maximum phase error of .01 rad.
    a=(3+2*sqrt(9/4+3.5*.01))/9+.005
    b=.9-.005
    for n in range(1,3000):
        k=int(binom.ppf(.99,n,a))+1
        alpha=binom.sf(k-1,n,a)
        beta=binom.cdf(k-1,n,b)
        if max(alpha,beta)<.01:break
    assert max(alpha,beta)<.01
    save("turnerase-test",[dict(n=n,cut=k,alpha=alpha,beta=beta,small=a,large=b)])


if __name__=="__main__":
    scan()
    controls()
    rows=[]
    for q in [1,2,3]:
        for j in (2,4,8,16,32):
            rows.append(wave(1,q,j,.02,256))
        for w in (.08,.04,.02,.01):
            rows.append(wave(1,q,16,w,512))
        for steps in (64,128,256,512):
            rows.append(wave(1,q,16,.02,steps))
        for n in (0,1,10,100,1000,1.e6):
            rows.append(wave(1,q,32,.01,512,1.,n))
        rows.append(wave(1,q,32,.01,512,2.,1.e6))
    save("turnerase-data",rows)
