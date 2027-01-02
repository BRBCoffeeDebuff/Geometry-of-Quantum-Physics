"""53C. One bounded bit for a random relative turn."""
from math import sqrt,pi,cos
import numpy as np
from scipy.stats import binom
from scipy.integrate import quad
from common import save
from phaseguard import codes


def charge(q):
    m=len(q)
    return sum(min(2,abs(x-y)) for j,x in enumerate(q) for y in q[:j])/(m-1)


def rotation(m,t,rng):
    # Direct interference on a Haar column. Also the adjoint plus scalar mark.
    M=80000
    z=rng.normal(size=(M,m))+1j*rng.normal(size=(M,m))
    p=abs(z)**2
    p/=p.sum(axis=1)[:,None]
    if t=="fourier":
        p[:]=1/m
    theta=rng.uniform(-pi,pi,M)
    u=np.exp(1j*theta)
    A=1+(u-1)*p[:,0]+(u.conj()-1)*p[:,1]
    out=[]
    for name,amp,theory in [("mark",A,1.),("opposite",abs(A)**2,
                                       2*(1-(2/(m+1) if t=="haar" else 1/m)))]:
        X=m*(1+np.cos(theta))*(1-amp.real)
        se=X.std(ddof=1)/sqrt(M)
        out.append(dict(m=m,setting=t,wave=name,draws=M,score=theory,
                        mean=float(X.mean()),se=float(se),z=float((X.mean()-theory)/se)))
    return out


def compare(m):
    k=codes(m)
    L=2*m+1
    u=np.arange(L)
    # Mean of the calibration amplitudes in a defining and in an adjoint block.
    # A center turn isolated as its own finite average leaves every adjoint coordinate.
    D=np.exp(2j*pi*np.outer(u,k)/L)
    H=D.T@D.conj()/L
    assert np.max(abs(H-np.eye(m)))<1e-9
    # The mask by itself can leave a higher unwanted type carrying center charge.
    a=np.exp(2j*pi*u*k[0])
    y=a.mean()*np.mean(np.exp(2j*pi*L*np.arange(m)/m))
    assert abs(y)<1e-9 and abs(a.mean()-1)<1e-9
    return dict(m=m,order=L,mask_only=float(abs(a.mean())),with_center=float(abs(y)),
                adjoint_error=float(np.max(abs(H-np.eye(m)))))


def main():
    freq=[]
    u=2*pi*np.arange(12)/12
    for k in [-131,-36,-2,-1,0,1,2,3,11,12,13,36,131,10003]:
        v=quad(lambda x:1+cos(x),0,2*pi,weight="cos",wvar=k,epsabs=1e-12)[0]/(2*pi)
        c=2*(1-v)
        grid=2*np.mean((1+np.cos(u))*(1-np.cos(k*u)))
        assert abs(c-min(abs(k),2))<1e-9
        freq.append(dict(order=k,value=c,grid=grid,error=abs(c-min(abs(k),2))))
    save("pairprobe-frequencies",freq)
    rng=np.random.default_rng(5303)
    checks=[r for m in [3,4,5,7,16] for mode in ["haar","fourier"] for r in rotation(m,mode,rng)]
    save("pairprobe-rotations",checks)
    out=[]
    for m in [3,4,5,7,16,32]:
        for label,q in [("ordinary",[1]+[0]*(m-1)),("shift",[1.25]+[.25]*(m-1)),
                        ("root",[1,-1]+[0]*(m-2)),("high",[131]+[0]*(m-1)),
                        ("split",[1,1]+[0]*(m-2)),("common",[.3]*m)]:
            score=charge(q)
            out.append(dict(m=m,case=label,score=score,dark=score/(2*m)))
    save("pairprobe-data",out)
    save("pairprobe-center",[compare(m) for m in [3,4,5,7,16]])
    m=7
    D=2*m/(m+1)
    e=.0001
    delta=.1
    target=1+.5*delta-2*D*sqrt(e*delta/m)-D*e
    cal,ret=100000,200000
    upper=int(binom.ppf(.025,cal,e))-1
    null=target/(2*m)-.0002
    alt=1/(2*m)+.0002
    q=int(binom.ppf(.025,ret,null))-1
    row=dict(path=cal,errors=upper,gate_size=binom.cdf(upper,cal,e),return_trials=ret,dark=q,
             null=null,alt=alt,return_size=binom.cdf(q,ret,null),power=binom.cdf(q,ret,alt)*
             binom.cdf(upper,cal,.000005))
    save("pairprobe-power",[row])
    print(row,max(abs(r["z"]) for r in checks),max(i["error"] for i in freq))


if __name__=="__main__":
    main()
