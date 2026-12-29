"""Finite echo, closure tests and a deliberately noisy alternative."""
import numpy as np
from scipy.linalg import block_diag
from scipy.stats import binom
from common import save


def rotate(t):
    c,s=np.cos(t),np.sin(t)
    return np.array([[c,-s],[s,c]])


def stretch(g):
    return np.diag([g,1/g])


def passives(m,t):
    a=block_diag(*(rotate(t*(j+1)) for j in range(m)))
    for j in range(m-1):
        b=np.eye(2*m)
        b[2*j:2*j+4,2*j:2*j+4]=np.kron(rotate(t*(j+2)),np.eye(2))
        a=b@a
    return a


def measured(M,A,alpha):
    # A is four times the covariance of the normalized quiet scan.
    X=(2-alpha)*np.eye(len(A))
    return M@(A-X)@M.T+X


def quiet(A):
    return np.exp(-np.linalg.slogdet(A/2)[1]/2)


def circuits():
    rows=[]
    for gs in [(2,1.4),(2,1.4,1),(1.6,1.6)]:
        m=len(gs)
        I=np.eye(2*m)
        J=np.kron(np.eye(m),rotate(np.pi/2))
        D=block_diag(*map(stretch,gs))
        B,C=passives(m,.32),passives(m,-.42)
        F=B@D@C
        W=B.T@F@C.T
        assert np.max(abs(F.T@J@F-J))<1e-12
        assert np.max(abs(W-D))<1e-12
        isolated=block_diag(rotate(0),*(rotate(np.pi/2) for _ in gs[1:]))
        restore=isolated.T
        target=I.copy()
        target[:2,:2]=stretch(gs[0]**2)
        for a in (0.,.5,1.):
            for tag,chain in [("echo",[W,J,W]),("two uses",[W,isolated,W,restore]),
                              ("mixed",[F,passives(m,.16),F,passives(m,-.57),F]),
                              ("drop others",[W])]:
                V=I.copy()
                A=2*I
                M=I.copy()
                for L in chain:
                    # Standard ideal covariance update before readout loss.
                    V=L@V@L.T
                    A=measured(L,A,a)
                    M=L@M
                prediction=(2-a)*I+a*V
                scan=measured(M,2*I,a)
                err=max(np.max(abs(prediction-A)),np.max(abs(A-scan)))
                if tag=="echo":
                    err=max(err,np.max(abs(M-J)),abs(1-quiet(A)))
                if tag=="two uses":
                    err=max(err,np.max(abs(M-target)))
                if tag=="drop others":
                    marginal=measured(stretch(gs[0]),2*np.eye(2),a)
                    err=max(err,np.max(abs(A[:2,:2]-marginal)))
                assert err<1e-9
                rows.append(dict(gains="/".join(map(str,gs)),test=tag,transmission=a,
                                 all_quiet=quiet(A),first_quiet=quiet(A[:2,:2]),
                                 error=err))
    save("multi-data",rows)


def match(g,h):
    # Pick an angle and remove the outer rotations using the two-by-two SVD.
    theta=np.arccos((h-1/h)/(g*g-1/g**2))
    M=stretch(g)@rotate(theta)@stretch(g)
    U,s,V=np.linalg.svd(M)
    if np.linalg.det(U)<0:
        U[:,0]*=-1
        V[0,:]*=-1
    assert np.max(abs(U.T@M@V.T-stretch(h)))<1e-12
    return [V.T,stretch(g),rotate(theta),stretch(g),U.T],theta


def loops():
    # Construct a closed amplitude loop mixing the two candidate calibrations.
    data=[]
    for g,h in [((2.,1.4),1.5),((1.6,1.6),1.8)]:
        forward,t=match(g[0],h)
        backward,v=match(g[1],h)
        J=rotate(np.pi/2)
        for a,b in [(.5,.5),(.25,.75),(.75,.25)]:
            A=2*np.eye(2)
            M=np.eye(2)
            for i in range(1,13):
                for chain,alpha in [(forward,a),([J]+backward+[J.T],b)]:
                    for L in chain:
                        A=measured(L,A,alpha)
                        M=L@M
                assert np.max(abs(M-np.eye(2)))<1e-11
                eig=np.linalg.eigvalsh(A)
                ok=eig[0]>0
                data.append(dict(first=g[0],second=g[1],target=h,angle1=t,angle2=v,
                                 a=a,b=b,repeats=i,low=eig[0],high=eig[-1],
                                 peak=quiet(A) if ok else "undefined",
                                 positive_scan_covariance=int(ok)))
                if not ok:
                    break
            if a==b:
                assert np.max(abs(A-2*np.eye(2)))<1e-10
            else:
                assert not ok
    save("multi-loop",data)


def jitter():
    D=block_diag(stretch(2),stretch(1.4))
    J=block_diag(rotate(np.pi/2),rotate(np.pi/2))
    I=np.eye(4)
    sigma=.2
    A=2*I+4*sigma**2*(I+D@D.T)
    q=quiet(A)
    rng=np.random.default_rng(360626)
    rows=[]
    for n in [1000,20000,400000]:
        # Conditional quiet response for a displaced blank at the end.
        z=sigma*(rng.normal(size=(n,4))@(D@J).T+rng.normal(size=(n,4)))
        p=np.exp(-np.sum(z*z,axis=1))
        se=p.std(ddof=1)/np.sqrt(n)
        rows.append(dict(n=n,seed=360626,exact=q,mean=p.mean(),se=se,
                         standardized=(p.mean()-q)/se))
        assert abs(p.mean()-q)<6*se
    save("multi-noise",rows)
    alt=1-q-.005
    for n in range(1,10000):
        k=int(binom.isf(.01,n,.005))+1
        size=binom.sf(k-1,n,.005)
        power=binom.sf(k-1,n,alt)
        if power>=.95 and size<=.01:
            save("multi-test",[dict(ideal=1.,jitter=sigma,quiet=q,base=.005,
                                    min_nonquiet=alt,n=n,threshold=k,
                                    size=size,power=power)])
            break
    else:
        raise ArithmeticError("No admissible test")
    # Rare centered noise can defeat moment and long-word bounds.
    out=[]
    for delta in [.1,.01,.001,.0001,.00001]:
        scale=1/delta
        allq=0.
        for i in [0,1]:
            for j in [0,1]:
                prob=delta**(i+j)*(1-delta)**(2-i-j)
                allq+=prob*quiet(2*I+4*scale**2*(i*D@D.T+j*I))
        out.append(dict(prob=delta,conditional_sd=scale,one_echo=allq,
                        displacement_power=delta*scale**2*np.trace(I+D@D.T),
                        cycles=round(1/delta),clean=(1-delta)**(2*round(1/delta))))
    save("multi-rare",out)


if __name__=="__main__":
    circuits()
    loops()
    jitter()
