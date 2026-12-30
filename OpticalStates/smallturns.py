"""Two small-angle tests and a separate binary count, with unbounded aliases."""
from itertools import product
import numpy as np
from scipy.linalg import expm
from common import save

step=np.pi/3
bits=np.array(list(product([0,1],repeat=3)))
H=(-1.)**(bits@bits.T)/np.sqrt(8)
probes=np.vstack([np.zeros(3),np.eye(3),-np.eye(3)])
weights=np.sqrt([5/11]+[1/11]*6)
analyze=weights.copy()
analyze[0]*=-1
phase=np.array([np.pi/6,0.,0.])


def close(x,y):
    assert np.max(abs(np.asarray(x)-y))<1e-8,(x,y)


def probabilities(x):
    # Pointwise joint spectral calculation. Columns are pair test, destructive
    # port, full-angle failure and a rigorous bound before averaging.
    s=np.sin(step*x/2)**2
    pair=(s*np.roll(s,1,axis=1)).sum(axis=1)-2*s.prod(axis=1)
    dark=((1-4*s.sum(axis=1))/11)**2
    f=np.sin(np.pi*x/2)**2
    bad=1-sum(f[:,j]*(1-f[:,j-1])*(1-f[:,j-2]) for j in range(3))
    upper=242*dark+273*pair
    assert np.max(bad-upper)<1e-8
    return np.column_stack([pair,dark,bad,upper])


def test(case,t,x,w=None):
    n=len(x)
    if w is None:
        w=np.ones(n)/n
    a=np.sqrt(w)
    # Act in a rotated basis to avoid reading a component as a classical draw.
    F=np.exp(2j*np.pi*np.outer(np.arange(n),np.arange(n))/n)/np.sqrt(n)
    A=np.array([(F*v)@F.conj().T for v in x.T])
    def control(s):
        return expm(1j*np.einsum("j,jkl->kl",s,A))@(F@a)
    def count(t):
        Y=np.array([control(t*b) for b in bits])/np.sqrt(8)
        q=(abs(H@Y)**2).sum(axis=1)
        close(q.sum(),1.)
        return q
    out=np.array([control(step*b) for b in probes])
    null=np.linalg.norm((weights*analyze)@out)**2
    weak=count(step)
    full=count(np.pi)
    multiple=weak[bits.sum(axis=1)>1].sum()
    bad=full[bits.sum(axis=1)!=1].sum()
    close(probabilities(x).T@w,[multiple,null,bad,242*null+273*multiple])
    held=abs(np.vdot(F@a,control(phase)))**2
    if case in ("ideal","aliased"):
        close([multiple,null,bad],[0.,0.,0.])
        for h,b in product(range(3),repeat=2):
            s=(b+h*np.arange(3)+1)%3-1
            close(control(2*step*s),F@(a*np.exp(2j*step*s)))
    return dict(case=case,parameter=t,pair=multiple,dark=null,wrong=bad,
                limit=242*null+273*multiple,held_return=held)


def main():
    I=np.eye(3)
    data=[test("ideal",1,I),test("aliased",7,I*7),
          test("vacuum",0.,np.zeros((1,3))),test("all_three",1.,np.ones((1,3)))]
    for t in np.linspace(.7,1.3,41):
        data.append(test("drift",t,t*I))
    for t in np.linspace(.05,.95,19):
        # Total weak probability stays at 1/4, split between two arms.
        x=np.r_[2*np.arcsin(np.sqrt([t,1-t])/2)/step,0.]
        data.append(test("divided",t,x[None,:]))
        close(data[-1]["dark"],0.)
    rng=np.random.default_rng(55515)
    for j in range(12):
        x=rng.uniform(-17.,17.,(7,3))
        w=rng.dirichlet(np.ones(7))
        data.append(test("continuous_atoms",j,x,w))
    for s in [1e-4,.1,1.,1000.]:
        probabilities(I[0]+s*rng.normal(size=(25000,3)))
    # The cheap check of one-site weak probabilities cannot see
    # the difference between one active and all-or-none.
    mix=test("same_marginals",0.,np.vstack([np.zeros(3),np.ones(3)]),[2/3,1/3])
    close(mix["wrong"],1.)
    data.append(mix)
    save("smallturns-data",data)
    print(len(data),data[:2],mix)


if __name__=="__main__":
    main()
