"""30B. Whole-record tests. Compare constrained paths and explicit meter evolutions."""
import itertools as it
from math import cos,pi,comb
import numpy as np
from scipy.linalg import hadamard
from common import save,trial_plan
from deposit import rotation,energies,H

TOL=1.e-9
SEED=3000201
SIZES=(1,2,3,5,0,4,7)


def paths(N,r):
    k=len(r)
    rates=np.zeros((2,N+1,N+1))
    for word in it.product((0,1),repeat=k):
        shifts=np.cumsum(np.array(word)-r)
        for start in range(N+1):
            trail=start+shifts
            if 0<=trail[-1]<=N:
                rates[1,trail[-1],start]+=2.**(-k)
                if np.all((trail>=0)&(trail<=N)):
                    rates[0,trail[-1],start]+=2.**(-k)
    return rates


def matrix(N,r):
    A=(np.eye(N+1)+np.eye(N+1,k=-1))/2
    P=np.eye(N+1)
    for bit in r:
        P=(A.T if bit else A)@P
    return P


def optimum(P):
    _,s,v=np.linalg.svd(P)
    z=abs(v[0])
    assert abs(np.linalg.norm(P@z)-s[0])<TOL
    return s[0]**2,z


def perfect(p,k):
    return sum(min(p[i:i+k+1]) for i in range(len(p)-k))


def record_matrix(N,r):
    # Construct the complete collective output on report states for all signal strings.
    # Each supported frequency column maps to its Walsh basis vector on the meter.
    n=N+1
    D=2**len(r)
    F=hadamard(D)/np.sqrt(D)
    out=np.zeros((n,D,D,n))
    valid=np.zeros((D,n),bool)
    for b in range(D):
        for i in range(n):
            y=i+b.bit_count()-sum(r)
            if 0<=y<n:
                out[y,:,b,i]=F[:,b]
                valid[b,i]=True
    U=out.reshape(n*D,n*D)
    assert np.max(abs(U.T@U-np.diag(valid.ravel().astype(float))))<TOL
    def run(z):
        signal=(F[:,:,None]*z).reshape(D,D*n)
        accepted=(U@signal.T).reshape(n,D,D)
        blank=np.sum((signal*~valid.ravel())**2,axis=1)
        assert np.max(abs(blank+np.sum(accepted**2,axis=(0,1))-1))<TOL
        p=(np.diagonal(accepted,axis1=1,axis2=2)**2).sum(axis=0)
        assert np.ptp(p)<TOL
        return p.mean()
    return run


def instrument(N,bit,p,exact):
    # Calibrate absorption on the current all-success branch. No sign key.
    x=np.zeros((2,N+1))
    for y in range(N+1):
        pair=[y+bit,y+bit-1]
        v=[p[i] if 0<=i<=N else 0. for i in pair]
        for j,i in enumerate(pair):
            if 0<=i<=N:
                x[j,i]=min(v) if exact else v[j]
    levels=np.arange(N+1)
    U=rotation(levels,bit,p,x)
    e=energies(levels,5,bit)
    assert np.max(abs((e[:,None]-e)*U))<TOL
    assert np.max(abs(U.T@U-np.eye(len(e))))<TOL
    return U


def immediate(N,r,z,exact=False):
    # Propagate both sign choices on every surviving sign prefix.
    live=[z]
    wrong=blank=0.
    for bit in r:
        p=live[0]**2
        U=instrument(N,bit,p,exact)
        new=[]
        for state in live:
            for sign in (0,1):
                src=np.kron(np.r_[H[sign],[0.,0.]],state)/np.sqrt(2)
                result=(U@src).reshape(4,N+1)
                new.append(result[2+sign])
                wrong+=np.sum(result[3-sign]**2)
                blank+=np.sum(result[:2]**2)
        live=new
    correct=np.sum(np.array(live)**2)
    assert abs(correct+wrong+blank-1)<TOL
    if exact:
        assert wrong<TOL
    return correct,wrong,blank


def enumerate_orders():
    for N in SIZES:
        one=cos(pi/(2*N+3))**2
        for k in range(1,7):
            peak=0.
            for r in it.product((0,1),repeat=k):
                P,D=paths(N,r)
                assert np.max(abs(P-matrix(N,r)))<TOL
                C,z=optimum(P)
                block,_=optimum(D)
                peak=max(C,peak)
                assert C<=min(block,one**k)+TOL
                if sum(r) in (0,k):
                    assert abs(C-block)<TOL
                if all(a!=b for a,b in zip(r,r[1:])):
                    assert abs(C-one**k)<TOL
                # Clock mixture with the same populations as the coherent optimum.
                erased=sum(np.linalg.norm(P[:,i]*z[i])**2 for i in range(N+1))
                yield dict(N=N,k=k,order="p"+"".join(map(str,r)),correct=C,block=block,
                           fresh=one**k,erased=erased,no_errors=max(0.,1-k/(N+1)))
            assert abs(peak-one**k)<TOL


def tests():
    rng=np.random.default_rng(SEED)
    for N in SIZES:
        for code in ("0","10","0000","0011","0101","1100","10110","000111","101010"):
            r=tuple(map(int,code))
            k=len(r)
            P,D=paths(N,r)
            run=record_matrix(N,r)
            for name,z in (("flat",np.ones(N+1)/np.sqrt(N+1)),
                           ("immediate",optimum(P)[1]),("block",optimum(D)[1]),
                           ("random",np.sqrt(rng.dirichlet(np.ones(N+1))))):
                ideal=perfect(z*z,k)
                c,w,b=immediate(N,r,z)
                exact=immediate(N,r,z,True)[0]
                late=run(z)
                diff=max(abs(ideal-exact),abs(c-np.linalg.norm(P@z)**2),
                         abs(late-np.linalg.norm(D@z)**2))
                assert diff<TOL and exact<=max(0,1-k/(N+1))+TOL
                if name=="flat":
                    assert abs(exact-max(0,1-k/(N+1)))<TOL
                yield dict(N=N,order="p"+code,clock=name,correct=c,first_wrong=w,
                           first_blank=b,block=late,no_errors=exact,check_error=diff)


def controls():
    # N=1, two signals, r=(0,1). Restrict key to ++ or --. Compare even and odd sectors.
    F=hadamard(4)/2
    ans=[]
    for total in (1,2):
        use=[i for i in range(4) if total-i.bit_count() in (0,1)]
        cols=F[use,:][:,[0,3]]/np.sqrt(2)
        lam=np.linalg.eigvalsh(cols.T@cols)[0]
        effects=np.sqrt(lam)*np.linalg.pinv(cols)
        assert np.linalg.norm(effects,2)<1+TOL
        assert np.max(abs(effects@cols-np.sqrt(lam)*np.eye(2)))<TOL
        ans.append(lam)
    assert abs(sum(ans)-.5)<TOL
    # Classical mixture, propagate the pure energy components separately.
    r=(0,0,1,1)
    P,_=paths(1,r)
    _,z=optimum(P)
    mix=sum(z[i]**2*immediate(1,r,x)[0] for i,x in enumerate(np.eye(2)))
    assert abs(mix-np.sum((P*z)**2))<TOL
    return [dict(test="equal_signs",N=1,order="p01",score=sum(ans),comparison="unambiguous"),
            dict(test="independent",N=1,order="p01",score=0.,comparison="unambiguous"),
            dict(test="dephased",N=1,order="p0011",score=mix,comparison="correct"),
            dict(test="renewed",N=1,order="p0011",score=cos(pi/5)**8,comparison="correct")]


if __name__=="__main__":
    save("sequence-data",list(enumerate_orders()))
    save("sequence-check",list(tests()))
    save("sequence-control",controls())
    P,D=paths(1,(0,0,1,1))
    save("sequence-cost",trial_plan("four_payments",optimum(P)[0],optimum(D)[0],.003,SEED+1))
