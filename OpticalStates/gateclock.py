"""53P. A clock for a measured time gate. Dimensionless energies in steps."""
from math import cos,pi,sqrt
from fractions import Fraction as F
import numpy as np
from common import read,save
from onehump_search import wave


def target():
    z=np.array([2*int(r["integer"])/1e9 for r in read("onehump-trial") if r["variable"]=="angle"])
    f=wave(z,65536)
    rot=np.fft.ifft(np.array([np.cos(f),np.sin(f)]))
    raw=rot[:,np.arange(-4,5)].real
    rounded=np.rint(1e6*raw).astype(int)
    assert np.array_equal(rounded,rounded[:,::-1])
    save("gateclock-target",[dict(order=j-4,straight=int(a),side=int(b),unrounded_straight=u,
                                  unrounded_side=v,excluded=1-np.sum(raw**2))
                             for j,((a,b),(u,v)) in enumerate(zip(rounded.T,raw.T))])
    return rounded


def moments(x):
    s=x[1]
    return np.array([s@s,s[1:]@s[:-1],s[2:]@s[:-2]])


def spectra(A):
    # A[path, optical order, final driving level, orthogonal flag].
    u=A[1].reshape(A.shape[1],-1)
    rho=u@u.T.conj()
    prob=np.sum(abs(A)**2,axis=(2,3))
    c=np.array([np.trace(rho,offset=j).real for j in range(3)])
    # Independent time measurement by direct superposition and tracing flags.
    theta=np.arange(64)*2*pi/64
    y=np.exp(-1j*np.outer(theta,np.arange(len(u))))@u
    f=np.sum(abs(y)**2,axis=1)
    v=np.array([np.mean(f*np.cos(j*theta)) for j in range(3)])
    assert max(abs(v-c))<1e-10 and abs(prob.sum()-1)<1e-10
    return c,prob


def shifted(x,d):
    b=sqrt(2/(d+1))*np.sin(pi*np.arange(1,d+1)/(d+1))
    m=x.shape[1]
    A=np.zeros((2,m,m+d+1,1))
    for j in range(m):
        for t in range(d):
            A[:,j,m+t-j,0]=x[:,j]*b[t]
    c,p=spectra(A)
    assert np.max(abs(p-x*x))<1e-10
    s=moments(x)
    for r in range(3):
        assert abs(c[r]-s[r]*np.dot(b[:max(d-r,0)],b[r:]))<1e-10
    assert abs(c[1]-s[1]*cos(pi/(d+1)))<1e-10
    return c


def assemble(x,d,parts):
    """Each part is (index of first tone, 2 x length matrix). Build an energy
    conserving isometry, with one normalized column per occupied energy."""
    m=x.shape[1]
    B=np.zeros((d,2,m,m+1,len(parts)))
    for flag,(start,w) in enumerate(parts):
        assert w.shape[1]<=d
        for t,row in enumerate(w.T):
            j=start+t
            B[t,:,j,m-start,flag]=row
    beta=np.linalg.norm(B.reshape(d,-1),axis=1)
    assert abs(beta@beta-1)<1e-10 and np.all(beta>0)
    W=B/beta[:,None,None,None,None]
    for t,a in enumerate(W):
        _,j,h,_=np.nonzero(a)
        assert np.all(j+h==m+t)
    u=W.reshape(d,-1)
    assert np.max(abs(u@u.T-np.eye(d)))<1e-10
    c,p=spectra(np.tensordot(beta,W,axes=1))
    assert np.max(abs(p-x*x))<1e-10
    return c


def pair_parts(x):
    p=x[1]**2
    parts=[]
    for i in (1,4,7):
        for k in (i-1,i+1):
            share=p[k]/(p[i-1]+p[i+1])
            a=min(i,k)
            w=np.zeros((2,2))
            w[1,k-a]=sqrt(p[k])
            w[1,i-a]=-sqrt(share*p[i])
            parts.append((a,w))
    parts.extend((i,x[:,i:i+1]*np.array([[1.],[0.]])) for i in range(9))
    return parts


def triple_parts(x):
    p=x[1]**2
    # Opposite signs have equal power and interpolate the desired first cosine.
    r=-moments(x)[1]/(2*sqrt(p[3]*p[4]))
    assert 0<r<1
    parts=[]
    for sign in (1,-1):
        w=np.zeros((2,3))
        w[1]=[sqrt(p[3]),-sign*sqrt(p[4]),sqrt(p[5])]
        parts.append((3,w*sqrt((1+sign*r)/2)))
    for i in range(9):
        w=x[:,i:i+1].copy()
        if 3<=i<=5:
            w[1]=0
        parts.append((i,w))
    return parts


def exact(a):
    # Squared local dual weights are rational. All rounded target amplitudes
    # are integers before one common normalization.
    z=[int(k) for k in a[1]]
    p=[i*i for i in z]
    w=[None]*9
    bound=0
    scale=10**12
    from math import isqrt
    for i in (1,4,7):
        b=p[i-1]+p[i+1]
        w[i]=F(b,p[i])
        w[i-1]=w[i+1]=1/w[i]
        bound+=1+isqrt(scale**2*b*p[i])
    assert min(x*y for x,y in zip(w,w[1:]))>=1
    C=-sum(x*y for x,y in zip(z,z[1:]))
    assert bound<C*scale and 0<C**2<4*p[3]*p[4] and p[3]==p[5]
    return sum(sqrt(p[i]*(p[i-1]+p[i+1])) for i in (1,4,7))/sum(int(k)**2 for k in a.flat)


def run():
    rows=[]
    def record(name,model,d,c):
        rows.append(dict(name=name,model=model,levels=d,P=c[0],C1=c[1],C2=c[2],
                         middle=(c[0]-c[1])/2,second=(c[0]-c[2])/2))
    a=target()
    maximum=exact(a)
    for name,u in [("two tones",np.array([[1,1],[1,-1]])),("nine tones",a)]:
        x=u/np.linalg.norm(u)
        c=moments(x)
        record(name,"coherent","",c)
        for d in (1,2,3,4,5,6,8,16,32,64):
            record(name,"uniform coupling",d,shifted(x,d))
        if name=="two tones":
            assert np.max(abs(assemble(x,2,[(0,x)])-c))<1e-10
            record(name,"variable coupling",2,c)
        else:
            r=assemble(x,2,pair_parts(x))
            assert abs(r[1]+maximum)<1e-10
            record(name,"variable coupling",2,r)
            s=assemble(x,3,triple_parts(x))
            assert max(abs(s[:2]-c[:2]))<1e-10 and abs(s[2]-c[2])>.01
            record(name,"variable coupling",3,s)
            print(c,r,s)
    save("gateclock-data",rows)


if __name__=="__main__":
    run()
