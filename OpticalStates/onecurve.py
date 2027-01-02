"""Joint test of a source and a transfer using fixed unknown number effects."""
from functools import lru_cache
from math import comb, sqrt, log
import numpy as np
from scipy.linalg import expm
from scipy.stats import beta, binom
from common import save

rng=np.random.default_rng(55612)
rows=[]
g=1-sqrt(3)/2


def close(x,y):
    assert np.max(np.abs(np.asarray(x)-y))<1e-8,(x,y)


def put(case,n,e="",p="",b="",d="",f="",a="",z=""):
    rows.append(dict(case=case,setting=n,source_error=e,p_one=p,bright=b,dark=d,
                     fidelity=f,difference_bound=a,penalty_bound=z))


def count(f,n):
    # Integrate independent local bit records over all ordered occupations.
    vals=[(f[i],f[j],f[n-i-j]) for i in range(n+1) for j in range(n-i+1)]
    x,y,z=np.array(vals).T
    return ((1-x)*(1-y)*(1-z)+x*y*(1-z)+y*z*(1-x)+x*z*(1-y)+4*x*y*z).mean()


def fast(f):
    n=len(f)-1
    w=np.arange(n+1,0,-1)
    return 1+(f@(6*f.cumsum()[::-1]-3*w))/comb(n+2,2)


@lru_cache(None)
def mix(k):
    # Columns indexed by input bypass population. Rows count dark photons.
    # Direct creation in each mode with normalization after every creation.
    M=np.zeros((k+1,k+1))
    for j in range(k+1):
        u=np.ones(1)
        for sign,num in [(1,k-j),(-1,j)]:
            for t in range(1,num+1):
                w=np.sqrt(np.arange(1,len(u)+1)/(2*t))
                u=np.r_[w[::-1]*u,0]+np.r_[0,sign*w*u]
        M[:,j]=u
    h=np.sqrt(np.arange(1,k+1)*np.arange(k,0,-1))
    U=expm((np.diag(h,-1)-np.diag(h,1))*np.pi/4)*(-1.)**np.arange(k+1)
    close(M,U)
    return M


def propagate(src,V,f):
    # Pure source amplitudes, signal isometry and one common detector curve.
    close(np.vdot(src,src),1.)
    close(V.conj().T@V,np.eye(len(src)))
    state=np.zeros((len(src),len(src)),complex)
    for n,c in enumerate(src):
        i=np.arange(n+1)
        state[n-i,i]+=c*mix(n)[:,0]
    out=V@state
    b=d=mass=0.
    for k in range(sum(out.shape)-1):
        v=np.zeros(k+1,complex)
        j=np.arange(max(0,k+1-len(V)),min(k+1,len(src)))
        v[j]=out[k-j,j]
        weights=np.abs(mix(k)@v)**2
        b+=weights@f[:k+1][::-1]
        d+=weights@f[:k+1]
        mass+=weights.sum()
    close(mass,1.)
    return np.array([b,d])


def lower(e,b,d):
    assert e<.1
    return np.maximum(0,[1-(1-b+d)/(g*(1-7*e)),1-2*(1-b+256*d)/(1-7*e)])


def joint(tag,index,p,V,f):
    e=sum(c*count(f,j) for j,c in enumerate(p))
    b,d=sum(c*propagate(s,V,f) for c,s in zip(p,np.eye(len(p))) if c)
    F=abs(V[0,0]+V[1,1])**2/4
    a,z=lower(e,b,d)
    assert max(a,z)<F+1e-8 and p[1]>=1-7*e-1e-8
    assert f[1]>=1-e-1e-8 and 2*f[0]+2*f[0]**2<=e+1e-8
    put(tag,index,e,p[1],b,d,F,a,z)
    return e,b,d


def source():
    for n in [2,3,4,5,6,7,11,23,50,100,251,1000,10000,100000]:
        f=(np.arange(n+1)>3*n/7)*1.
        f[1]=1
        s=fast(f)
        if n<=251:
            close(s,count(f,n))
        assert s>=1/7-1e-8
        put("sharp_limit",n,s,0)
        for _ in range(30):
            h=rng.random(n+1)
            h[0]*=.045
            h[1]=1-.09*h[1]
            y=fast(h)
            if n<=50:
                close(y,count(h,n))
            assert y>=1/7-1e-8
    close(count([0.,0.,1.,1.],3),.1)
    put("endpoint",3,.1,0)


def tail():
    for k in [2,3,4,5,9,11,20,50,99,100,127,256,512,1001]:
        j=np.arange(k+1)
        x=(k-2*j)/sqrt(k)
        p=binom.pmf(j,k,.5)
        close(p.sum(),1.)
        A=np.sqrt(p[:,None])*np.stack([np.ones_like(x),x],axis=1)
        close(A.T@A,np.eye(2))
        if k<=11:
            close(A,mix(k)[:,:2])
        v=p@abs(x)
        assert v<=1-g+1e-8
        peak=-1.
        for _ in range(100):
            f=rng.random(k+1)
            f[0]*=.05
            f[1]=1-.1*f[1]
            def eig(L):
                return np.linalg.eigvalsh(A.T@((f[::-1]-L*f)[:,None]*A))[-1]
            peak=max(peak,eig(1))
            assert eig(256)<=.5+f[0]+1e-8
        assert peak<=v+1e-8
        put("sign_envelope",k,a=v,z=peak)


def main():
    source()
    tail()
    I=np.eye(9,6)
    clean=np.eye(6)[1]
    single=np.eye(18)[1]
    for j in range(61):
        angle=j*np.pi/60
        V=I.astype(complex)
        V[1,1]=np.exp(1j*angle)
        e,b,d=joint("phase",j,clean,V,single)
        close([e,b,d],[0,np.cos(angle/2)**2,np.sin(angle/2)**2])
    W=np.eye(9,6,-3)
    W[4,1]=-1
    close(joint("wrong_pair",4,clean,W,single),[0,.5,0])
    for j in range(180):
        p=rng.dirichlet(np.ones(6))*rng.uniform(0,.04)
        p[1]+=1-p.sum()
        f=rng.random(18)
        f[0]*=.002
        f[1]=.996+.004*f[1]
        V=I
        if j%3:
            m=rng.normal(size=(9,9))+1j*rng.normal(size=(9,9))
            V=expm((m-m.conj().T)*(.005 if j%3==1 else .3))@I
        else:
            f=1-(1-f[0])*(1-.995)**np.arange(18)
        joint("joint",j,p,V,f)
    # Phase-sensitive channel. Randomizing the input phase removes cross terms.
    angle=.33
    V=I.copy()
    V[:2,:2]=[[np.cos(angle),-np.sin(angle)],[np.sin(angle),np.cos(angle)]]
    p=clean*.96+.04*np.eye(6)[0]
    x=joint("averaged",0,p,V,single)
    hits=[]
    for sign in [1,-1]:
        src=np.sqrt(p)
        src[0]*=sign
        b,d=propagate(src,V,single)
        put("coherent",sign,x[0],.96,b,d)
        hits.append([b,d])
    close(np.mean(hits,axis=0),x[1:])
    assert abs(hits[0][0]-hits[1][0])>.1
    V=I.copy()
    V[1,1]=-1
    close(propagate(clean,V,1-single),[1,0])
    put("switched_reader",1,0,1,1,0,0)
    for k in range(51):
        e=.01
        d=k*.00001
        b=.99
        put("sensitivity",k,e,"",b,d,"",*lower(e,b,d))
    m=100000
    r=sqrt(log(400)/(2*m))
    e=.01+4*r+.001
    b=.99-r-.001
    d=beta.ppf(.9975,1,m)+.00001
    put("design",m,e,"",b,d,"",*lower(e,b,d))
    save("onecurve-data",rows)
    print(len(rows),rows[-1])


if __name__=="__main__":
    main()
