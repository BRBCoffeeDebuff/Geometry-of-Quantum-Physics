"""Two timed, isospectral meters with the same mean deposit and different receipts."""
import numpy as np
from common import save

P=2*np.pi


def motion(n,offset):
    j=np.arange(n)
    V=np.exp(2j*np.pi*np.outer(j,j)/n)/np.sqrt(n)
    theta=P*((j+offset)%n)/n
    return (V*theta)@V.conj().T


def unitary(H):
    e,V=np.linalg.eigh(H)
    return e,(V*np.exp(-1j*e))@V.conj().T


def run(n,kind,law):
    # h=1/n. Generator matrices in mean angle units. The second dial factors.
    j=np.arange(1,n+1)
    p=np.exp(-j/n) if law=="exp" else np.ones(n)
    p=p/sum(p)
    source=np.repeat(np.arange(4),4)
    receiver=np.tile(np.arange(4),4)
    blank=np.eye(16)[12]
    target={"zero":blank,"one":np.eye(16)[9],"two":np.eye(16)[6],
            "three":np.eye(16)[3],"lottery":(np.eye(16)[9]+np.eye(16)[3])/np.sqrt(2),
            "unpaid":np.eye(16)[14]}[kind]
    delta=target-blank
    W=np.eye(16)
    if np.linalg.norm(delta)>0:
        W-=2*np.outer(delta,delta)/(delta@delta)
    exchange=np.eye(32*n)
    exchange[:16*n,:16*n]=np.kron(np.eye(n),W)
    A=motion(2*n,1)
    stored=np.diag(np.tile(source+receiver,2*n))/n
    base=np.kron(A,np.eye(16))
    full=stored+exchange@base@exchange.T
    eigen,U=unitary(full)
    spectrum=max(abs(eigen-np.linalg.eigvalsh(stored+base)))
    comm=np.linalg.norm(full@stored-stored@full)
    if kind=="unpaid":
        assert comm>.01
        return None,dict(n=n,law=law,charge_error=comm,spectrum_change=spectrum)
    x=np.zeros(2*n)
    x[-j]=np.sqrt(p)
    state=np.kron(x,blank)
    # Nontrivial initial uncertainty on the second dial, correct with probability .95.
    d=np.zeros(n)
    d[:2]=np.sqrt([.95,.05])
    H=motion(n,0)
    _,V=unitary(H)
    angle=(state@full@state+d@H@d).real
    time_cost=(x@A@x+d@H@d).real
    err=max(abs(angle-time_cost-3/n),spectrum,comm)
    q=1-np.exp(-1.)
    rec=np.bincount(receiver,weights=abs(target)**2)
    bydate=np.zeros((n,4))
    measured=state.copy()
    for t in j:
        state=U@state
        measured=U@measured
        d=V@d
        mark=measured[:16*n].reshape(n,16)
        r=np.bincount(receiver,weights=np.sum(abs(mark)**2,axis=0))
        bydate+=np.outer(abs(d)**2,r)
        measured[:16*n]=0.
        expected=p[t-1]*rec
        joint=abs(state.reshape(2*n,16))**2
        current=np.bincount(receiver,weights=joint.sum(axis=0))
        theory=p[:t].sum()*rec
        theory[0]+=1-p[:t].sum()
        err=max(err,max(abs(r-expected)),max(abs(current-theory)),
                abs(np.sum(joint*(source+receiver))-3))
    time_table=.95*np.roll(p,1)+.05*np.roll(p,2)
    err=max(err,np.max(abs(bydate-np.outer(time_table,rec))))
    assert err<1.e-8
    deposit=q*bydate.sum(axis=0)
    return dict(n=n,law=law,model=kind,report=q,angle=q*angle,clock=q*time_cost,
                gain=deposit@np.arange(4),remaining=3*q-deposit@np.arange(4),
                on_zero=deposit[0],on_one=deposit[1],on_two=deposit[2],on_three=deposit[3],
                error=err,comm=comm,spectrum=spectrum),None


rows=[]
broken=[]
for n in (4,8,12):
    for law in ("flat","exp"):
        for k in ("zero","one","two","three","lottery","unpaid"):
            row,fail=run(n,k,law)
            if row:
                rows.append(row)
            else:
                broken.append(fail)
save("paidclock-data",rows)
save("paidclock-broken",broken)
print(len(rows),len(broken),max(r["error"] for r in rows),min(r["charge_error"] for r in broken))
print(rows[-1])
