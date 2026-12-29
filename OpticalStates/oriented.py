"""Area, sign, and a quiet-rate comparison for a local phase reversal."""
from math import log,ceil
import numpy as np
from scipy.linalg import block_diag
from scipy.special import roots_hermitenorm
from scipy.integrate import quad
from common import save


I=np.eye(2)
J=np.array([[0.,-1.],[1.,0.]])
Z=np.diag([1.,-1.])
B=np.kron(np.array([[1.,1.],[1.,-1.]])/np.sqrt(2),I)


def rot(t):
    return I*np.cos(t)+J*np.sin(t)


def matrix_trials():
    rows=[]
    for u,v,t in [(2.,.5,0.),(1.,-1.,0.),(1.4,1.4,.4),(2.,-.5,.6),
                  (1.3,.8,.32),(3.,-1.2,.11),(.85,.68,.7)]:
        M=rot(t)@np.diag([u,v])@rot(-.35*t)
        U,d,V=np.linalg.svd(M)
        L=np.diag([1,np.linalg.det(U)])@U.T
        R=V.T@np.diag([1,np.linalg.det(V)])
        D=L@M@R
        det=np.linalg.det(M)
        K=D@J@D@J.T
        ideal=np.diag([d[0],np.sign(det)*d[1]])
        assert abs(np.linalg.det(L)-1)+abs(np.linalg.det(R)-1)<1e-10
        assert np.max(abs(D-ideal))<1e-10
        err=np.max(abs(K-det*I))
        # Ordinary two-point wave labels with Gaussian blank readout.
        labels=np.array([[.72,-.25],[-.47,.38]])
        prob=np.array([.3,.7])
        p=lambda x: np.exp(-np.sum(x*x,axis=1))@prob
        output=labels.copy()
        for A in [J.T,R,M,L,J,R,M,L]:
            output=output@A.T
        assert max(err,abs(p(det*labels)-p(output)))<1e-10
        rows.append(dict(u=u,v=v,angle=t,det=det,s1=d[0],s2=d[1],error=err,
                         quiet_in=p(labels),quiet_after=p(output),
                         quiet_return=p(output/det)))
    save("oriented-area",rows)


def dilation():
    rows=[]
    # The inverse Fourier transform of the amplified normal characteristic
    # at the origin uses x=|k|^2/4, leaving the unit exponential weight.
    for eta in [0.,.25,.5,1.]:
        for g in [1.,1.3,2.,3.]:
            exact=1-eta*g*g
            numeric=quad(lambda x: np.exp(-x)*(1-eta*g*g*x),
                         0,np.inf,epsabs=1e-13,epsrel=1e-13)[0]
            assert abs(exact-numeric)<1e-10
            rows.append(dict(one_weight=eta,magnification=g,quiet=exact,
                             integral=numeric,negative=int(exact<0)))
    save("oriented-scale",rows)


def propagate(gain,a,mode):
    S=np.diag([1/gain,gain])
    X=block_diag(S,I)
    V=X@X.T
    V=B@V@B.T
    if mode!="bypass":
        C=block_diag(I,Z)
        V=C@V@C.T
        if mode=="noisy":
            V+=block_diag(0*I,2*I)
    V=B@V@B.T
    # Read out the first arm only, including loss.
    V=a*V[:2,:2]+(1-a)*I
    A=I+V
    return 2/np.sqrt(np.linalg.det(A)),A


def integral(gain,a,mode,n):
    # From the independent incident quadratures: recombination retains one
    # input quadrature and replaces its partner by the reference for reversal.
    x,w=roots_hermitenorm(n)
    w=w/np.sqrt(2*np.pi)
    v=np.array([1/gain**2,gain**2 if mode=="bypass" else 1.])
    if mode=="noisy":
        v+=1.
    v=a*v+(1-a)
    return 2*np.prod(np.exp(-v[:,None]*x**2/2)@w)


def comparison():
    rows=[]
    for gain in [1.,1.3,2.,3.]:
        for a in [0.,.5,1.]:
            for mode in ["bypass","perfect","noisy"]:
                q,A=propagate(gain,a,mode)
                est=[integral(gain,a,mode,n) for n in [16,64,256]]
                assert abs(q-est[-1])<1e-9
                if mode=="perfect" and a>0 and gain>1:
                    assert q>1
                rows.append(dict(gain=gain,transmission=a,mode=mode,Axx=A[0,0],
                                 App=A[1,1],quiet=q,gh16=est[0],gh64=est[1],
                                 gh256=est[2],error=abs(q-est[-1])))
    save("oriented-data",rows)
    q1=propagate(2,.5,"bypass")[0]
    q2=propagate(2,.5,"noisy")[0]
    bias=.003
    margin=abs(q1-q2)/2-bias
    assert margin>0
    n=ceil(log(100)/(2*margin**2))
    save("oriented-test",[dict(bypass=q1,noisy=q2,gap=abs(q1-q2),
                               midpoint=(q1+q2)/2,bias=bias,
                               directional_risk=.01,launches=n)])


if __name__=="__main__":
    matrix_trials()
    dilation()
    comparison()
