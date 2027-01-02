"""52N. Compare rotated and untouched branches by one two-state readout."""
import numpy as np
from scipy.linalg import expm,block_diag
from scipy.special import eval_jacobi
from scipy.stats import binom
from common import save


def explicit(spins,rho,t,phase,v,off=False):
    # Each input basis vector has magnetic weight one in its own spin block.
    Us=[]
    for j in spins:
        i=np.arange(1,2*j+1)
        J=np.diag(np.sqrt(i*(2*j+1-i))/2,1)
        Us.append(expm((J-J.T)*np.arccos(2*t-1)))
    U=block_diag(*Us)
    D=len(U)
    start=np.cumsum([0]+[len(a) for a in Us[:-1]])
    ix=start+np.asarray(spins)-1
    S=np.zeros((D,D),complex)
    S[np.ix_(ix,ix)]=rho
    identity=np.eye(D)
    if off:
        U=identity
    ctrl=block_diag(identity,np.exp(1j*phase)*U)
    joint=ctrl@np.kron(np.array([[1.,v],[v,1.]])/2,S)@ctrl.conj().T
    mixer=np.kron(np.array([[1.,1.],[1.,-1.]])/np.sqrt(2),identity)
    out=mixer@joint@mixer.conj().T
    measured=np.trace(out[:D,:D]).real
    d=t*eval_jacobi(np.asarray(spins)-1,0,2,2*t-1)
    expected=(1+v*np.cos(phase)*(d@np.diag(rho).real))/2
    diff=abs(measured-expected)
    if not off:
        assert diff<1.e-9
    return dict(t=t,phase=phase,visibility=v,higher=sum(np.diag(rho).real[1:]),
                bright=measured,formula=expected,difference=diff)


def main():
    rng=np.random.default_rng(5214)
    spins=[1,2,3,6,33]
    tests=[]
    for rep in range(6):
        a=rng.normal(size=(5,3))+1j*rng.normal(size=(5,3))
        S=a@a.conj().T
        S/=np.trace(S)
        for t in [.5,.745,.75,.755]:
            for phi in [0.,.2,2.7,np.pi]:
                tests.append(dict(rep=rep,**explicit(spins,S,t,phi,rng.uniform(.2,1.))))
    save("returnarm-checks",tests)
    controls=[]
    for key,S,t,phi,v,off in [
        ("ordinary",np.diag([1.,0.,0.]),.75,0.,1.,False),
        ("next",np.diag([0.,1.,0.]),.75,0.,1.,False),
        ("balanced",np.diag([1.,0.,0.]),.5,0.,1.,False),
        ("balanced_next",np.diag([0.,1.,0.]),.5,0.,1.,False),
        ("sign_reversed",np.diag([0.,1.,0.]),.5,np.pi,1.,False),
        ("no_visibility",np.diag([1.,0.,0.]),.75,0.,0.,False),
        ("both_untouched",np.diag([0.,1.,0.]),.75,0.,1.,True),
        ("hidden",np.diag([.9,0.,.1]),.75,0.,1.,False)]:
        controls.append(dict(case=key,**explicit([1,2,6],S,t,phi,v,off)))
    save("returnarm-controls",controls)
    rows=[]
    for d in np.linspace(0,1,101):
        rows.append(dict(higher=d,aligned=(1+(1-d)*.75+d*81/256)/2,
                         absolute=(1+(1-d)*.755+d*.43)/2,
                         lower=(1+(1-d)*.745-d*.43)/2))
    save("returnarm-data",rows)
    samples=[]
    null=(1+.9*.755+.1*.43)/2+.001
    for n in [8000,16000,25000,40000]:
        k=int(binom.isf(.025,n,null))+1
        for v in [.95,.98,.99,.995,1.]:
            p=(1+.745*v*np.cos(.03))/2-.001
            samples.append(dict(n=n,visibility=v,threshold=k,null=null,
                                size=binom.sf(k-1,n,null),alternative=p,power=binom.sf(k-1,n,p)))
    save("returnarm-power",samples)
    print(max(r["difference"] for r in tests),samples[13],samples[18])


if __name__=="__main__":
    main()
