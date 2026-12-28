"""Single-axis verification of a three-rail majority meter, Note 26U."""
from math import sqrt,ceil,log
import numpy as np
from scipy.spatial.transform import Rotation
from regions import save
from square import TSTAR, shape

I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
FRAME=(I-1j*(X+Y+Z))/2
TAGS=np.array([[[1,1],[1,-1]],[[1,1j],[1,-1j]]])/sqrt(2)
SINGLET=np.array([0.,1.,-1.,0.])/sqrt(2)
PASS=np.array([i.bit_count()<=1 for i in range(8)])
SEED=262100
TOL=1e-10


def spin(u):
    # Eigensolver gives a well-conditioned direction state at either pole.
    return np.linalg.eigh(u[0]*X+u[1]*Y+u[2]*Z)[1][:,1]


def basis(n):
    return np.stack([spin(n),spin(-n)]).conj()


def triple(v):
    return np.kron(v,np.kron(v,v))


def tables(t,n):
    """Full joint tensor amplitudes with reference frame applied before analysis."""
    h=sqrt(t)
    pair=np.array([sqrt((1+h)/2),0.,0.,sqrt((1-h)/2)])
    joint=np.kron(pair,SINGLET)
    prep=np.kron(I,triple(FRAME))@joint
    test=triple(basis(n))
    tagged=np.array([abs((np.kron(tag,test)@prep).reshape(2,8))**2 for tag in TAGS])
    direct=np.array([abs(test@triple(spin(u)))**2 for u in shape(t)])
    # Check both left marginals, all eight right rates, then the conditional examples.
    assert np.max(abs(tagged.sum(2)-.5))<TOL
    assert np.max(abs(tagged[0].sum(0)-tagged[1].sum(0)))<TOL
    assert np.max(abs(direct.sum(1)-1))<TOL
    return tagged,direct


def check():
    dirs=Rotation.random(512,random_state=np.random.default_rng(SEED)).as_matrix()[:,2,:]
    rows=[]
    for t in [TSTAR,0.,1.]:
        points=shape(t)
        errors=np.zeros(4)
        for n in np.vstack((points,-points,dirs)):
            tag,direct=tables(t,n)
            p=(1+points@n)/2
            a=tag[:,:,PASS].sum(2).ravel()
            b=direct[:,PASS].sum(1)
            # Independent bit pattern formula. k is the number of B results.
            prod=np.array([p**(3-j.bit_count())*(1-p)**j.bit_count()
                           for j in range(8)]).T
            paired=np.zeros((4,8))
            paired[:,[1,2]]=p[:,None]/4
            paired[:,[5,6]]=(1-p[:,None])/4
            errors=np.maximum(errors,[max(abs(a-p/2)),max(abs(b-p*p*(3-2*p))),
                           np.max(abs(prod-direct)),np.max(abs(paired-tag.reshape(4,8)))])
        assert max(errors)<TOL
        rows.append(dict(t=t,seed=SEED,random=512,matched_or_reversed=8,
                         tag_joint=errors[0],direct=errors[1],direct_full=errors[2],
                         joint_full=errors[3]))
    save("verify-checks",rows)


def extrema(p):
    # Direct product projector on the new direction, restricted to old pass states.
    m=np.array([2*sqrt(p*(1-p)),0.,2*p-1])
    test=triple(basis(m))
    overlap=test[np.ix_(PASS,PASS)]
    restricted=overlap.conj().T@overlap
    w=np.array([j.bit_count() for j in range(8) if PASS[j]])
    averaged=restricted*(w[:,None]==w[None,:])
    return np.linalg.eigvalsh(restricted), np.linalg.eigvalsh(averaged)


def angles():
    data=[]
    for size in (40,160,640):
        worst=np.zeros(3)
        points=np.linspace(0,1,size+1)
        for p in points:
            v,w=extrema(p)
            diff=p*(1-p)*(2*p-1)
            x=p*(1-p)
            center=2*p*(1-x)-p*p
            half=2*x*sqrt(1-x)
            assert max(abs(v-np.sort([center+half,center-half,p,p])))<TOL
            assert max(abs(w-np.sort([p+diff,p-3*diff,p,p])))<TOL
            worst=np.maximum(worst,[abs(diff),np.ptp(w),np.ptp(v)])
            if size==640:
                data.append(dict(p=p,tag=p,direct=p+diff,axial_min=w[0],axial_max=w[-1],
                                 free_min=v[0],free_max=v[-1]))
        print("grid",size,"max gaps",worst)
    save("verify-angles",data)
    peak=(1+1/sqrt(3))/2
    v,w=extrema(peak)
    assert abs(np.ptp(w)-4/(6*sqrt(3)))<TOL
    assert abs(np.ptp(extrema(.5)[0])-sqrt(3)/2)<TOL


def sampling():
    rng=np.random.default_rng(SEED+1)
    n=20000
    # Four settings, each with three rates. Also retain the independent pattern table.
    bias=.001
    rad=sqrt(log(2400)/(2*n))+bias
    rows,patterns=[],[]
    for p in (.8,0.,.5,1.):
        axis=(2*p-1)*shape(TSTAR)[0]+2*sqrt(p*(1-p))*np.array([0.,0.,1.])
        tag,direct=tables(TSTAR,axis)
        ct=rng.multinomial(n,tag[0].ravel()).reshape(2,8)
        cd=rng.multinomial(n,direct[0])
        for i in range(8):
            patterns.append(dict(p=p,bits=format(i,"03b"),A=int(PASS[i]),
                      direct=cd[i],plus=ct[0,i],minus=ct[1,i],
                      direct_prob=direct[0,i],plus_prob=tag[0,0,i],minus_prob=tag[0,1,i]))
        observed=ct[0,PASS].sum()/n
        left=ct[0].sum()/n
        right=cd[PASS].sum()/n
        contrast=left*right-observed
        d=p*(1-p)*(2*p-1)/2
        assert abs(.5*direct[0,PASS].sum()-tag[0,0,PASS].sum()-d)<TOL
        rows.append(dict(p=p,n_per_source=n,seed=SEED+1,left_plus=left,direct_A=right,
             joint_plus_A=observed,contrast=contrast,ideal=d,radius=3*rad,
             reject=abs(contrast)>3*rad,
             sufficient=ceil(log(2400)/(2*(abs(d)/6-bias)**2)) if abs(d)>6*bias else ""))
    save("verify-patterns",patterns)
    save("verify-counts",rows)
    print("primary",rows[0])


if __name__=="__main__":
    check()
    angles()
    sampling()
