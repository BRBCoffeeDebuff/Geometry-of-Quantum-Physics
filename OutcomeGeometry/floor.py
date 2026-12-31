"""One real no-transfer probability bounds a complex path matrix element."""
from math import sqrt,exp,ceil,log
import numpy as np
from scipy.optimize import linprog
from scipy.stats import poisson
from common import save
from weak import modes,packets
from silence import labels,witness_wave

A,L = .25,64
S = 1+A/L*(np.exp(2j*np.pi/3)-1)
R = abs(S)
M = R**L
B = sqrt(1-A/L)
C = abs(1-S)**2/(1-R)**2
REF = .5+(B**L+(S**L).imag)/4
THRESH = M+4*(REF-.75)/C


def cost(s,r,L):
    a = abs(s)
    return (abs(1-s)/(1-r))**2*max(1,(a/r)**(L-1)*(1-r)/(1-a))


def row(name,n,p):
    n,p = np.array(n),np.array(p)
    q = p@R**n
    diff = p@S**n-S**L
    g = .5+(p@B**n+(p@S**n).imag)/4
    true = abs(n@p-L)<1e-9
    if true:
        assert abs(diff)<C*(q-M)+1e-11
        assert g>REF-C*(q-M)/4-1e-11
        assert abs(p@B**n-B**L)<cost(B,R,L)*(q-M)+1e-10
    return dict(case=name,mean=n@p,dark=q,excess=q-M,abs_error=abs(diff),plus=g,
                lower_bound=REF-C*(q-M)/4 if true else "",
                ratio=abs(diff)/(q-M) if q-M>1e-10 else "")


def optimize(N):
    # Optimize directly over number probabilities with only normalization and mean fixed.
    n = np.arange(N+1)
    eq = np.stack([np.ones_like(n),n])
    qp = R**n
    score = .5+(B**n+(S**n).imag)/4
    opt = dict(method="highs",options={"primal_feasibility_tolerance":1e-10,
                                         "dual_feasibility_tolerance":1e-10})
    f = linprog(qp,A_eq=eq,b_eq=[1,L],A_ub=score[None,:],b_ub=[.75],**opt)
    assert f.success and f.fun>THRESH-1e-9
    # Linear fractional program. Change variables to probabilities divided by q-M.
    q = qp-M
    z = S**n-S**L
    # Center by the slope of the comparison to improve conditioning.
    q -= (n-L)*(R**L-R**(L-1))
    z -= (n-L)*(S**L-S**(L-1))
    u = (S-1)**2*S**(L-1)
    objective = (z*u.conjugate()/abs(u)).real
    mask = n!=L
    g = linprog(-objective[mask],A_eq=np.stack([(n-L)[mask],q[mask]]),b_eq=[0.,1.],**opt)
    assert g.success and abs(-g.fun-C)<1e-9
    return dict(cut=N,exact_neighbor_constant=C,optimized_ratio=-g.fun,
                first_dark_at_or_below_ceiling=f.fun,
                support=" ".join(map(str,np.where(f.x>1e-8)[0])))


def main():
    n = np.arange(300)
    rows = [row("exact",[L],[1.]),row("neighbors",[L-1,L+1],[.5,.5]),
            row("Poisson",n,poisson.pmf(n,L)),row("one common coin",[0,2*L],[.5,.5]),
            row("wrong mean",[0,2*L],[M/(1+M),1/(1+M)])]
    for N in (128,256,1024,16384,1048576):
        w = 1/(N-L+1)
        rows.append(row("rare_"+str(N),[L-1,N],[1-w,w]))
    save("floor-data",rows)
    checks = []
    for n in (0,1,16,32,63,64,65,96,128,200):
        # Operate the calibration and the path device separately.
        q = abs(packets(np.array([[sqrt(R)],[sqrt(1-R)]]),n)[0,0])**2
        v = modes(labels(A),L)
        W = packets(v,n)
        g = witness_wave(W)
        assert abs(q-R**n)<1e-10 and abs(g-(.5+(B**n+(S**n).imag)/4))<1e-10
        checks.append(dict(n=n,through_only=q,plus=g))
    save("floor-propagate",checks)
    save("floor-lp",[optimize(n) for n in (128,200,512,1024,4096)])
    cases = []
    for L0 in (4,8,16,32,64,128,256,1024,4096,16384):
        r0 = 1-(-L*log(R))/L0
        s0 = 1+A/L0*(np.exp(2j*np.pi/3)-1)
        b0 = sqrt(1-A/L0)
        cases.append(dict(L=L0,through=r0,complex_bound=cost(s0,r0,L0),
                          spoke_bound=cost(b0,r0,L0),Poisson_dark_excess=exp(L0*(r0-1))-r0**L0,
                          tied_dark_excess=.5*(1+r0**(2*L0))-r0**L0,
                          Fock_abs_error=abs(s0**L0-np.exp(A*(np.exp(2j*np.pi/3)-1)))))
    save("floor-asymptotic",cases)
    # Exhaustively mix two counts situated on either side of 64.
    pairs = []
    for i in range(L):
        j = np.arange(L+1,513)
        w = (L-i)/(j-i)
        q = (1-w)*R**i+w*R**j
        z = (1-w)*S**i+w*S**j
        g = .5+((1-w)*B**i+w*B**j+z.imag)/4
        assert max(abs(z-S**L)-C*(q-M))<1e-10
        for k in range(0,len(j),4):
            pairs.append(dict(low=i,high=j[k],dark=q[k],plus=g[k],ratio=abs(z[k]-S**L)/(q[k]-M)))
    save("floor-pairs",pairs)
    save("floor-test",[dict(dark_min=M,reference_plus=REF,coefficient=C,dark_limit=THRESH,
                            decision=(M+THRESH)/2,bias=.001,risk=.01,
                            trials=ceil(log(100)/(2*((THRESH-M)/2-.001)**2)))])


if __name__=="__main__":
    main()
