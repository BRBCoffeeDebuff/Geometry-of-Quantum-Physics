"""52B. Joint signal/reference preparations in total-order sectors."""
import numpy as np
from scipy.optimize import minimize, brentq
from common import save

def roots(n,z):
    q=np.arange(n+1)
    off=np.diag(np.ones(n)/2,1)
    val,U=np.linalg.eigh(off+off.T-z*np.diag(q))
    return val[-1],abs(U[:,-1])


def state(L):
    if L<=1:
        return 0.,[(0,1-L,np.ones(1)),(1,L,np.sqrt([.5,.5]))]
    a=max(2-L,0)
    def eq(z):
        return a*(1-z/np.hypot(z,1))/2+(1-a)*(1-z/np.hypot(z,np.sqrt(.5)))-.5
    z=brentq(eq,0.,1.,xtol=1.e-14)
    return z,[(1,a,roots(1,z)[1]),(2,1-a,roots(2,z)[1])]


def bound(L):
    if L<=1:
        return L/2
    z,_=state(L)
    a=max(2-L,0.)
    return z/2+a*(np.hypot(z,1)-z)/2+(1-a)*(np.hypot(z,np.sqrt(.5))-z)


def pay(n,common):
    # Derive the payoff from each switch, symbol and true phase.
    angles=np.arange(6)*np.pi/3
    phi=np.arange(3)*2*np.pi/3
    out=np.zeros((n+1,n+1),complex)
    for b in [0,1]:
        choices=[(np.angle(np.exp(1j*x)-np.exp(1j*y)),(x,y)[b]+b*np.pi)
                 for i,x in enumerate(phi) for j,y in enumerate(phi) if i!=j] if common else [
                     (x+b*np.pi,x+b*np.pi) for x in phi]
        for t in angles:
            P=np.zeros_like(out)
            for u,j in choices:
                v=np.exp(1j*np.arange(n+1)*(u-t))/np.sqrt(len(choices))
                E=np.outer(v,v.conj())
                P+=E
                out+=E*np.sign(np.cos(t-j))/24
            assert abs(P-np.eye(n+1)).max()<1.e-12
    assert abs(out.imag).max()<1.e-12
    return out.real


def direct(st):
    return np.array([sum(p*(x@pay(len(x)-1,b)@x) for k,p,x in st) for b in [False,True]])


def independent(L,cap):
    # Optimize the risk directly over all real amplitudes, including higher blocks.
    from scipy.linalg import block_diag
    if L==0:
        return 0.
    A=block_diag(*[pay(min(k,2),False) for k in range(cap+1)])
    k,q=np.array([(k,q) for k in range(cap+1) for q in range(min(k,2)+1)]).T
    x=np.ones(len(q))
    x/=np.linalg.norm(x)
    result=minimize(lambda x:-x@A@x,x,jac=lambda x:-2*A@x,method="SLSQP",
                    constraints=[dict(type="eq",fun=lambda x:x@x-1,jac=lambda x:2*x),
                         dict(type="ineq",fun=lambda x:L-k@(x*x),jac=lambda x:-2*k*x),
                         dict(type="ineq",fun=lambda x:.5-q@(x*x),jac=lambda x:-2*q*x)],
                    options=dict(ftol=2.e-13,maxiter=1000))
    assert result.success,result.message
    return -result.fun


def controls():
    x=np.array([3.,np.sqrt(6),1.])/4
    y=x[::-1]
    # Full joint states ordered by signal then reference.
    pure=np.diag(x)[:,::-1].reshape(-1)
    ent=np.outer(pure,pure)
    product=np.outer(x,y).reshape(-1)
    rho=np.outer(product,product)
    Q,R=np.indices((3,3)).reshape(2,-1)
    K=Q+R
    mask=K[:,None]==K
    items=[("fixed",ent),("measured_orders",np.diag(pure**2)),
           ("same_marginals",np.diag(product**2)),("product",rho),("twirl",rho*mask)]
    rows=[]
    for name,a in items:
        risk=np.zeros(2)+.5
        for k in range(5):
            i=np.flatnonzero(K==k)
            for b in [0,1]:
                risk[b]-=np.trace(pay(len(i)-1,b)@a[np.ix_(i,i)])
        rows.append(dict(case=name,total=K@np.diag(a),weight2=np.diag(a)@(K==2),
                         signal=Q@np.diag(a),switched=risk[0],common=risk[1]))
    assert abs(rows[1]["switched"]-.5)+abs(rows[2]["switched"]-.5)<1.e-12
    assert abs(rows[3]["switched"]-rows[4]["switched"])<1.e-12
    rows.append(dict(case="signal_cap_removed",total=2,weight2=1.,signal=1.,
                     switched=.5-roots(2,0)[1]@pay(2,False)@roots(2,0)[1],
                     common=.5-roots(2,0)[1]@pay(2,True)@roots(2,0)[1]))
    rows.append(dict(case="phase_label",total=0,weight2=0,signal=0,switched=0,common=0))
    return rows


def main():
    cutoff=brentq(lambda L:bound(L)-3*np.sqrt(2)/8,1.,2.)
    out=[]
    for L in sorted(set([*np.linspace(0.,2.5,101),1.137,1.823,cutoff])):
        z,st=state(L)
        g=direct(st)
        s=sum(p*np.arange(len(x))@(x*x) for k,p,x in st)
        used=sum(k*p for k,p,x in st)
        assert used<=L+1.e-10 and s<=.5+1.e-10
        F=bound(L)
        err=abs(g-F*np.array([2/3,1/np.sqrt(3)])).max()
        assert err<1.e-10
        out.append(dict(L=L,total=used,signal=s,z=z,sharpness=F,switched=.5-g[0],
                        common=.5-g[1],direct_error=err))
    save("insideclock-data",out)
    checks=[]
    for L in [0.,.25,.9,1.,1.01,1.137,cutoff,1.5,1.823,1.98,2.,2.2]:
        for cap in [2,4,8]:
            val=independent(L,cap)
            e=abs(val-bound(L)*2/3)
            assert e<1.e-7
            checks.append(dict(L=L,cap=cap,switched=.5-val,abs_error=e))
    save("insideclock-search",checks)
    save("insideclock-controls",controls())
    print(cutoff,max(q["abs_error"] for q in checks))

if __name__=="__main__":
    main()
