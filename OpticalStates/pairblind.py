"""42A. Compare a one-photon mixture with vacuum or an invisible pair."""
from math import pi,sqrt,ceil,log,exp
import numpy as np
from scipy.linalg import null_space
from scipy.special import roots_legendre,eval_legendre,spherical_jn
from numpy.polynomial.legendre import legvander
from scipy.integrate import quad_vec
from common import save

IND=np.arange(5)


def modes(t):
    return legvander(t,4)*np.sqrt(IND+.5)


def envelope(t,broken):
    return eval_legendre(2,t)+(.1 if broken else 0.)


def source(broken=False):
    x,w=roots_legendre(16)
    V=modes(x)
    M=(w*envelope(x,broken))[:,None]*V
    K=M.T@((x[:,None]-x)**2)@M
    return K/np.linalg.norm(K),np.linalg.norm(K)


def arm(a,b,t=0.,n=128):
    x,w=roots_legendre(n)
    return sqrt(b/pi)*(w*np.exp(-1j*t*(x+2))/(x+2-a+1j*b))@modes(x)


def fock(K,row):
    # Unitary dilation with one vacuum mode. Propagate creation operators,
    # including the square-root factors in normalized two-photon occupations.
    u=np.r_[row,sqrt(1-np.linalg.norm(row)**2)]
    U=np.vstack((u,null_space(u[None,:]).conj().T))
    assert np.linalg.norm(U@U.conj().T-np.eye(6))<1.e-10
    S=U[:,:5]
    p=np.diag(S@(K@K.conj().T)@S.conj().T).real
    first=np.array([p[1:].sum(),p[0],0.])
    out=np.zeros(3)
    out[0]=.5
    for i in range(6):
        for j in range(i+1):
            amp=np.sum(K*np.outer(S[i],S[j]))*sqrt(2/(1+(i==j)))
            out[int(i==0)+int(j==0)]+=.5*abs(amp)**2
    assert max(abs(out.sum()-1),abs(first.sum()-1))<1.e-10
    return first,out


def grid():
    K,norm=source()
    R=K@K.conj().T
    eig=np.linalg.eigvalsh(R)[::-1]
    assert (eig>1.e-10*eig[0]).sum()==3
    save("pairblind-rank",[dict(j=j+1,value=x,norm=norm) for j,x in enumerate(eig)])
    rows=[]
    for b in [.2,.6,1.]:
        for a in np.linspace(.5,3.5,151):
            row=arm(a,b)
            p,q=fock(K,row)
            assert max(abs(p-q))<1.e-8
            rows.append(dict(a=a,b=b,A0=p[0],A1=p[1],A2=p[2],B0=q[0],B1=q[1],B2=q[2]))
    save("pairblind-data",rows)
    rows=[]
    for label,broken,deadline in [("fixed",False,0.),("moved",False,2.),("missing_moment",True,0.)]:
        H,C=source(broken)
        for n in [16,32,64,128,256]:
            x,w=roots_legendre(n)
            band=(x[:,None]-x)**2/C
            def one(a):
                return sqrt(.2/pi)*w*envelope(x,broken)*np.exp(-1j*deadline*(x+2))/(x+2-a+.2j)
            u,v=one(1.5),one(2.5)
            same=.5*abs(u@band@u)**2
            apart=.25*abs(u@band@v)**2
            p,q=fock(H,arm(1.5,.2,deadline,288))
            amp=arm(1.5,.2,deadline,288)@H@arm(2.5,.2,deadline,288)
            err=max(abs(apart-.25*abs(amp)**2),abs(same-q[2]))
            if n==256:
                assert err<1.e-8
            rows.append(dict(case=label,n=n,same=same,different=apart,error=err,
                             A1=p[1],B1=q[1],B2=q[2]))
    save("pairblind-checks",rows)
    rows=[]
    for n in [17,65,257,1025]:
        pitch=np.linspace(.5,3.5,n)
        x,w=roots_legendre(192)
        v=(sqrt(.2/pi)*w/(2+x-pitch[:,None]+.2j))@modes(x)
        c=abs(np.sum((v@K)*v,axis=1))
        ref=abs(v@K@arm(1.5,.2))
        rows.append(dict(points=n,same=max(c)**2/2,maximum=max(ref)**2/4,
                         at=pitch[ref.argmax()]))
    save("pairblind-pitch",rows)
    rows=[]
    for t in np.linspace(0,12,121):
        p,q=fock(K,arm(1.5,.2,t))
        rows.append(dict(t=t,single=p[1],one=q[1],two=q[2],zero=q[0]))
    save("pairblind-time",rows)


def window(T):
    if np.isinf(T):
        return np.eye(5)
    def integrand(s):
        v=np.sqrt((2*IND+1)/pi)*(-1j)**IND*spherical_jn(IND,s)
        return 2*np.outer(v.conj(),v).real
    return quad_vec(integrand,0.,T,epsabs=2.e-12,epsrel=2.e-12)[0]


def clicks(G,K,weights,eta=(.7,.6),dark=(.001,.001)):
    R=K@K.T
    one=np.trace(G@R)
    both=np.trace(K.T@G@K@G.T)
    vac,sing,pair=weights
    def no(alpha):
        return vac+sing*(1-alpha*one)+pair*(1-2*alpha*one+alpha**2*both)
    a,b=np.array(eta)/2
    u,v=1-np.array(dark)
    empty=u*v*no(a+b)
    first=u*no(a)
    second=v*no(b)
    return np.array([empty,second-empty,first-empty,1-first-second+empty])


def instrument():
    K,_=source()
    cases=[("single",(0,1,0)),("vacuum_pair",(.5,0,.5)),("contaminated",(0,.99,.01))]
    rows=[]
    for T in [1,4,16,64,256,1024,np.inf]:
        G=window(T)
        for name,mix in cases:
            p=clicks(G,K,mix)
            assert min(p)>-1.e-10 and abs(sum(p)-1)<1.e-10
            rows.append(dict(case=name,T=T,p00=p[0],p10=p[1],p01=p[2],p11=p[3]))
    save("pairblind-clicks",rows)
    a,b=[clicks(np.eye(5),K,mix) for name,mix in cases[:2]]
    bias=.005
    midpoint=(a[3]+b[3])/2
    margin=(b[3]-a[3])/2-bias
    n=ceil(log(100)/(2*margin**2))
    cut=int(n*midpoint)+1
    save("pairblind-test",[dict(low=a[3],high=b[3],mid=midpoint,n=n,cut=cut,
                                bias=bias,bound=exp(-2*n*margin**2))])
    # Simulate individual photon routes and detector firings, with dark events.
    rng=np.random.default_rng(4201)
    rows=[]
    for name,mix in cases:
        theory=clicks(np.eye(5),K,mix)
        N=rng.choice(3,size=250000,p=mix)
        z=rng.random((len(N),2))
        seen=np.arange(2)<N[:,None]
        dark=rng.random((len(N),2))<.001
        A=np.any((z<.35)&seen,axis=1)|dark[:,0]
        B=np.any((z>=.35)&(z<.65)&seen,axis=1)|dark[:,1]
        for k in [n,10000,len(N)]:
            count=np.bincount(A[:k].astype(int)+2*B[:k],minlength=4)
            rows.append(dict(case=name,n=k,p00=count[0]/k,p10=count[1]/k,
                       p01=count[2]/k,p11=count[3]/k,error=max(abs(count/k-theory))))
    save("pairblind-sampling",rows)


if __name__=="__main__":
    grid()
    instrument()
