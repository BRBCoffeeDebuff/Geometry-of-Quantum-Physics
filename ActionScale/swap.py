"""Independent thermal copies, physically ordered swap measurements and blind local words."""
from itertools import product
from math import pi,exp,sqrt,log
import numpy as np
from mirror import device, pair, beta0
from common import save


def state(H,beta):
    x=np.exp(-beta*H)
    return np.diag(x/x.sum())


def swap_projectors(n):
    S=np.zeros((n*n,n*n))
    for a,b in product(range(n),repeat=2):
        S[n*b+a,n*a+b]=1
    return [(np.eye(n*n)+s*S)/2 for s in (1,-1)]


def experiments(two,T):
    # Each row stores the joint probabilities of positive success, negative
    # success and failure. A swap followed by success testing differs from
    # applying T on the first sample before measuring the swap.
    n=len(T)
    projections=swap_projectors(n)
    gates=[np.kron(U,np.eye(n)) for U in (T.conj().T,T,T)]
    out=[]
    for index,G in enumerate(gates):
        p=[]
        for P in projections:
            M=G@P if index<2 else P@G
            p.append(np.trace(M@two@M.conj().T).real)
        p.append(1-sum(p))
        assert min(p)>-1e-11
        out.append(np.clip(p,0.,1.))
    return np.array(out)


def coefficients(beta):
    c=exp(-beta)
    return np.array([1.,c*c,-2*c])


def norm(H,T,beta):
    r=state(H,beta)
    D=r@T-exp(-beta)*T@r
    total=np.trace(D.conj().T@D).real
    check=0.
    for j,i in product(range(len(T)),repeat=2):
        check+=abs(T[j,i])**2*(r[i,i]*(exp(-beta*(H[j]-H[i]))-exp(-beta)))**2
    assert abs(total-check)<1e-11
    return total


def outcome_score(P,beta):
    return coefficients(beta)@(P[:,0]-P[:,1])


def gates():
    yield "straight",device(0.)
    yield "cross",device(pi/2)
    yield "mix",device(pi/4)
    yield "complex",device(.61,phase=1.23)
    H,T=device(0.)
    T[3,1]=.38
    yield "unequal",(H,T)
    H,T=device(.84,phase=.69)
    T[:,0]*=.25
    T[2,:]*=.74
    yield "lossy",(H,T)
    H=np.array([0.,.5,1.,1.5,2.,2.5])
    T=np.zeros((6,6),complex)
    T[2:4,:2]=[[.31,.12j],[.27,.15]]
    T[4:,2:4]=[[0,.45],[-.54j,.5]]
    assert np.linalg.norm(T,2)<=1
    yield "cascade",(H,T)


def full():
    data=[]
    raw=[]
    for name,(H,T) in gates():
        for beta in (beta0,beta0/2,2.7):
            r=state(H,beta)
            P=experiments(np.kron(r,r),T)
            for arm,probs in zip(("reverse_after","up_after","up_before"),P):
                raw.append(dict(case=name,beta=beta,arm=arm,plus=probs[0],minus=probs[1],failed=probs[2]))
            score=outcome_score(P,beta)
            target=norm(H,T,beta)
            _,_,dark,_,_=pair(H,T,2*beta)
            purity=np.trace(r@r)
            equivalent=2*(1+exp(-2*beta))*dark*purity
            assert max(abs(score-target),abs(score-equivalent))<1e-11
            data.append(dict(case=name,beta=beta,dim=len(H),norm=target,swap=score,purity=purity,
                    divided_by_purity=score/purity,thermal_double_dark_2beta=dark,
                    check=max(abs(score-target),abs(score-equivalent))))
    save("swap-data",data)
    save("swap-events",raw)


def controls():
    out=[]
    for name,(H,T) in list(gates())[:2]:
        r=state(H,beta0)
        product_state=np.kron(r,r)
        classical=np.diag(np.diag(r).repeat(len(r))*np.eye(len(r)).ravel())
        vec=np.sqrt(r).ravel()
        coherent=np.outer(vec,vec)
        for mode,two in (("independent",product_state),("hot_copy",np.kron(r,state(H,beta0/2))),
                         ("same_label",classical),("thermal_double",coherent),
                         ("shared_10pct",.9*product_state+.1*classical)):
            score=outcome_score(experiments(two,T),beta0)
            out.append(dict(case=name,preparation=mode,score=score,pass_threshold=score<=.004))
    save("swap-controls",out)


def local():
    # Branching label-level rotations and filters. In the same word, select
    # the next rotation by the previous success record.
    arrays=[]
    for _,(H,T) in list(gates())[:2]:
        I=np.eye(len(T))
        layers=[state(H,beta0)]
        for level in range(9):
            nxt=[]
            for history,r in enumerate(layers):
                V=T if (history+level)%2==0 else T.conj().T
                z=np.exp(1j*(.12*history+.63*level))
                L=z*V+z.conjugate()*V.conj().T
                a=.53+.14*(history%3)
                U=np.cos(a)*I-1j*np.sin(a)*L
                assert np.linalg.norm(U@U.conj().T-I)<1e-11
                for G in (V,I-V.conj().T@V):
                    M=G@U
                    nxt.append(M@r@M.conj().T)
            layers=nxt
        arrays.append([np.trace(x).real for x in layers])
    assert np.max(abs(np.diff(np.array(arrays),axis=0)))<1e-11
    assert abs(sum(arrays[0])-1)<1e-11
    save("swap-words",[dict(record="s"+format(i,"09b"),straight=a,cross=b)
                      for i,(a,b) in enumerate(zip(*arrays))])


def test():
    n=2**22
    w=coefficients(beta0)
    threshold=.004
    bias=.0005
    rng=np.random.default_rng(3304001)
    out=[]
    for name,(H,T) in list(gates())[:2]:
        r=state(H,beta0)
        P=experiments(np.kron(r,r),T)
        for size in (1,2,4,16,64):
            expected=outcome_score(P,beta0)/size
            ok=P[:,0]+P[:,1]
            signed=(P[:,0]-P[:,1])/size
            pop=np.column_stack(((ok+signed)/2,(ok-signed)/2,1-ok))
            counts=np.array([rng.multinomial(n,p) for p in pop])
            measured=outcome_score(counts/n,beta0)
            floor=threshold-bias
            diff=max(0.,expected-threshold-bias)
            out.append(dict(case=name,spectator=size,N_per_arm=n,expected=expected,measured=measured,
                    reject=measured>threshold,false_alarm=exp(-n*floor**2/(2*(w@w))),
                    miss_bound=exp(-n*diff**2/(2*(w@w))),
                    se=sqrt((w*w)@(ok-signed**2)/n),
                    **{arm+"_"+key:value for arm,c in zip(("rev","up","first"),counts)
                       for key,value in zip(("pos","neg","fail"),c)}))
    save("swap-test",out)


if __name__=="__main__":
    full()
    controls()
    local()
    test()
