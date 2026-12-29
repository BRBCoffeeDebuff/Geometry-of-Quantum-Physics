"""40Y. Three chiral ladders, occupation counting and the cost of a time loop."""
from math import sqrt, ceil, log, exp
from itertools import combinations
import numpy as np
from common import save


def rotation(n,arm,B,prob):
    R=np.broadcast_to(np.eye(3,dtype=complex),(n,3,3)).copy()
    R[:,arm,arm]=R[:,2,2]=sqrt(1-prob)
    R[:,arm,2]=sqrt(prob)*B
    R[:,2,arm]=-np.conj(R[:,arm,2])
    return R


def drive(n,case,p=.7,phase=0.,x=.05):
    z=np.exp(-2j*np.pi*np.arange(n)/n)
    r=1/sqrt(3)
    B=(z-r)/(1-r*z)
    unit=rotation(n,0,z,1.)
    mix=np.array([[sqrt(p),-np.exp(-1j*phase)*sqrt(1-p),0.],
                  [np.exp(1j*phase)*sqrt(1-p),sqrt(p),0.],[0.,0.,1.]])
    if case=='one': U=unit
    elif case=='noninteger': U=rotation(n,0,z,.65)
    elif case=='bent': U=rotation(n,0,B,1.)
    elif case=='two': U=rotation(n,0,z*z,.5)
    elif case=='repeat': U=unit@unit
    elif case=='reverse': U=unit.conj()
    elif case=='empty': U=unit
    elif case=='defect':
        U=rotation(n,1,z*z,x/(1+x))@rotation(n,0,z,1-x)
    elif case=='neutral':
        U=unit.copy()
        U[:,0,:]*=np.exp(.5j*np.sin(2*np.pi*np.arange(n)/n))[:,None]
        U[:,1,:]*=np.exp(-.5j*np.sin(2*np.pi*np.arange(n)/n))[:,None]
    else: raise ValueError(case)
    return mix@U


def moments(U):
    # Independent boundary calculation. Central difference for the speed check.
    n=len(U)
    coeff=np.fft.ifft(U,axis=0)
    k=np.fft.fftfreq(n,1/n)
    power=np.sum(abs(coeff)**2,axis=(1,2))
    speed=.5*np.sum(k*k*power)
    sheet=.5*(abs(k)@power)
    diff=(np.roll(U,-1,axis=0)-np.roll(U,1,axis=0))*n/(4*np.pi)
    return speed,sheet,.5*np.sum(abs(diff)**2)/n,coeff


def distribution(A):
    # Occupations of the restricted Slater projector. No constant term is dropped.
    eig=np.linalg.eigvalsh(A@A.conj().T)
    assert min(eig)>-1.e-10 and max(eig)<1+1.e-10
    law=np.ones(1)
    for s in eig.clip(0,1):
        law=np.convolve(law,[1-s,s])
    return law


def ladder(U,depth,case):
    n=len(U)
    assert n>=4*depth
    speed,sheet,fd,c=moments(U)
    i=np.arange(depth)
    # Crossings alone, evaluated with both occupied and empty incident orbitals.
    top=c[i[:,None]+i[None,:]+1].transpose(0,2,1,3).reshape(3*depth,-1)
    low=c[-i[:,None]-i[None,:]-1].transpose(0,2,1,3).reshape(3*depth,-1)
    if case=='empty':
        top*=0
        low*=0
    def counts(A):
        return np.sum(abs(A)**2,axis=1).reshape(depth,3)
    electrons=counts(top)
    holes=counts(low)
    q=(electrons-holes).sum(axis=0)
    energy=(i+.5)@(electrons+holes).sum(axis=1)
    D=top[np.arange(3*depth)%3!=2]
    law=distribution(D)
    sides=[distribution(top[j::3]) for j in [0,1]]
    both=1-sides[0][0]-sides[1][0]+law[0]
    return dict(depth=depth,time=n,case=case,Q=q[0]+q[1],left=q[0],right=q[1],
                source=q[2],energy=energy,speed=speed,sheet=sheet,finite_difference=fd,
                particles=electrons.sum(),holes=holes.sum(),p0=law[0],p1=law[1],
                many=law[2:].sum(),both=both)


def samples():
    rows=[]
    for name,p,phase in [('one',.7,0.),('one',.5,np.pi/2),('one',.37,1.23),
                         ('bent',.7,0.),('two',.7,0.),('noninteger',.7,0.),
                         ('reverse',.7,0.),('repeat',.7,0.),('empty',.7,0.),
                         ('neutral',.7,0.),('defect',.7,0.)]:
        rec=ladder(drive(1024,name,p,phase),64,name)
        rows.append(dict(p=p,phase=phase,**rec))
        if name!='empty':
            assert abs(rec['energy']-rec['speed'])<1.e-9
            assert abs(rec['Q']+rec['source'])<1.e-9
        if name in ['one','bent','two']:
            assert abs(rec['left']-p)<1.e-9 and abs(rec['right']-1+p)<1.e-9
            assert abs(rec['Q']-1)<1.e-9 and abs(rec['sheet']-1)<1.e-9
            assert abs(rec['energy']-(1 if name=='one' else 2))<1.e-9
            assert abs(rec['many']-(.25 if name=='two' else 0.))<1.e-9
    save('chargecost-data',rows)
    grid=[]
    for n,d in [(256,3),(256,6),(256,12),(256,24),(256,48),
                (128,32),(512,32),(2048,32),(8192,32),(65536,32),(524288,32)]:
        grid.append(ladder(drive(n,'bent'),d,'bent'))
    save('chargecost-grid',grid)
    assert abs(grid[-1]['finite_difference']-2)<1.e-9


def exterior(U):
    # Distinct full occupation check by Plucker minors. Shifts <= 2.
    # Include every initial orbital that can reach the positive levels.
    # Count particles only above the edge.
    basis=[(j,a) for j in range(-2,2) for a in range(3)]
    z=np.exp(-2j*np.pi*np.arange(len(U))/len(U))
    A=np.array([[np.mean(U[:,a,b]*z**(k-j)) for k,b in basis[:6]] for j,a in basis])
    # Complete the positive block to an isometry using auxiliary rows
    # for its unobserved complement. Only the positive marginal is used.
    P=A[6:]
    gram=np.eye(6)-P.conj().T@P
    l,V=np.linalg.eigh(gram)
    B=np.vstack([np.sqrt(l.clip(0))[:,None]*V.conj().T,P])
    probabilities=np.zeros((3,3))
    for inds in combinations(range(len(B)),6):
        prob=abs(np.linalg.det(B[list(inds)]))**2
        left=sum(j>=6 and j%3==0 for j in inds)
        right=sum(j>=6 and j%3==1 for j in inds)
        probabilities[left,right]+=prob
    return probabilities


def cases():
    rows=[]
    for case in ['one','noninteger','two','defect','repeat','reverse']:
        U=drive(64,case)
        law=exterior(U)
        ref=ladder(U,4,case)
        assert abs(law.sum()-1)<1.e-9
        assert abs(law[0,0]-ref['p0'])<1.e-9
        assert abs(law[1,0]+law[0,1]-ref['p1'])<1.e-9
        assert abs(law[1:,1:].sum()-ref['both'])<1.e-9
        for (i,j),p in np.ndenumerate(law):
            rows.append(dict(case=case,left=i,right=j,prob=p))
    save('chargecost-ports',rows)


def defects():
    rows=[]
    for x in [0.,1.e-5,.001,.01,.05,.1,.2,.3,.4,.5,.7,1.]:
        U=drive(256,'defect',p=1.,x=x)
        rec=ladder(U,4,'defect')
        # Good requires the first branch and no particle from the deeper source.
        joint=exterior(U)
        bad=1-joint[1,0]
        assert abs(bad-2*x/(1+x))<1.e-9
        assert abs(rec['energy']-1-x)<1.e-9 and abs(rec['Q']-1)<1.e-9
        rows.append(dict(x=x,cost=rec['energy'],bad=bad,bound=min(1,2*x),
                         variance=rec['many']+rec['p0']))
    save("chargecost-defect",rows)


def spectrum():
    rows=[]
    for q in range(-8,9):
        E=min((a*a+(q-a)**2+q*q)//2 for a in range(-16,17))
        margin=2*E-3*q+1
        assert margin>=(q-1)**2
        rows.append(dict(q=q,energy=E,gap_twice=margin))
    save('chargecost-lattice',rows)


def decision():
    bias=.02
    mid=.125
    n=ceil(log(100)/(mid-bias)**2)
    save("chargecost-test",[dict(per_group=n,bias=bias,threshold=mid,count_gap=int(n*mid)+1,
                  risk=exp(-n*(mid-bias)**2),previous=exp(-(n-1)*(mid-bias)**2))])


if __name__=="__main__":
    samples()
    cases()
    defects()
    spectrum()
    decision()
