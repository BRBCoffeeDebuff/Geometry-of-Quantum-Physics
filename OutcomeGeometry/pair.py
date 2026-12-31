"""Nested dark flags bound an interference measurement, with no mean input."""
from math import ceil, log, sqrt
import numpy as np
from scipy.optimize import linprog
from scipy.stats import poisson
from common import save
from floor import A, B, L, M, R, REF, S
from weak import modes, packets
from silence import labels, witness_wave

H = log(B)/log(R)
T = -np.angle(S)/log(R)


def f(y):
    return y**(H-1)-np.sin(T*np.log(y))


def df(y):
    return ((H-1)*y**(H-1)-T*np.cos(T*np.log(y)))/y


U, V = (f(M)-M*df(M))/4, df(M)/4


def analyzer(n):
    return .5+(B**n+(S**n).imag)/4


def bounds(q,w):
    z = w/q
    i = max(0,int(np.floor(log(z)/log(R))))
    a,b = R**i,R**(i+1)
    lam = (z-b)/(a-b)
    assert -1e-8 <= lam <= 1+1e-8
    return (.5+U*q+V*w, .5+q*f(z)/4, .5+q*(lam*f(a)+(1-lam)*f(b))/4)


def check(name,n,p):
    n,p = np.array(n),np.array(p)
    assert abs(p.sum()-1)<1e-12
    q,w = p@(R**n), p@(R**(2*n))
    line,smooth,sharp = bounds(q,w)
    score = p@analyzer(n)
    assert line<=smooth+1e-12 and smooth<=sharp+1e-12 and sharp<=score+1e-12
    return dict(source=name,mean=p@n,first_dark=q,both_dark=w,linear=line,
                smooth=smooth,sharp=sharp,plus=score,reversed=p@(.5+(B**n-(S**n).imag)/4))


def optical(n):
    # Evolve all occupation amplitudes at each splitter and through the six analyzers.
    inp = np.array([[sqrt(R)],[sqrt(1-R)]])
    first = packets(inp,n)[:,0]
    double = packets(inp,n)[:,0]*first[0]
    q = abs(first[0])**2
    w = abs(double[0])**2
    modes_in = modes(labels(A),L)
    plus = witness_wave(packets(modes_in,n))
    reverse = witness_wave(packets(modes_in.conj(),n))
    assert max(abs(q-R**n),abs(w-R**(2*n)),abs(plus-analyzer(n)),
               abs(reverse-(.5+(B**n-(S**n).imag)/4)))<1e-10
    return dict(number=n,first=q,both=w,plus=plus,reversed=reverse,
                first_error=q-R**n,both_error=w-R**(2*n),score_error=plus-analyzer(n))


def optimize(row,cap):
    n = np.arange(cap+1)
    eq = np.stack([np.ones_like(n),R**n,R**(2*n)])
    goal = [1,row["first_dark"],row["both_dark"]]
    res = linprog(analyzer(n),A_eq=eq,b_eq=goal,method="highs",
                  options={"dual_feasibility_tolerance":1e-10,"primal_feasibility_tolerance":1e-10})
    assert res.success, (row["source"],res.message)
    err = res.fun-row["sharp"]
    assert err>=-1e-8
    if cap>=12288:
        assert abs(err)<1e-8
    return dict(source=row["source"],cutoff=cap,minimum=res.fun,above_infimum=err,
                moment_error=max(abs(eq@res.x-goal)))


def tail(label,q,w,cap):
    j = int(np.floor(log(w/q)/log(R)))
    if abs(R**j-w/q)<1e-11:
        j -= 1
    n = np.array([j,j+1,cap])
    y = R**n
    p = np.linalg.solve(np.stack([np.ones(3),y,y*y]),[1,q,w])
    if label=="node":
        # At a node the leading term cancels. Use the exact w=q*y[1] identity.
        p[0] = y[2]*(y[1]-q)/((y[0]-y[1])*(y[0]-y[2]))
    assert (min(p)>0)==(cap>=1024) and abs(sum(p)-1)<1e-12
    assert max(abs(p@y-q),abs(p@(y*y)-w))<1e-12
    return dict(target=label,admissible=bool(min(p)>0),i=j,next=j+1,far=cap,mass_i=p[0],mass_next=p[1],mass_far=p[2],
                mean=p@n,first=p@y,both=p@(y*y),plus=p@analyzer(n),infimum=bounds(q,w)[2])


def main():
    n = np.arange(256)
    rows = [check("vacuum",[0],[1.]),check("exact 64",[64],[1.]),
            check("Poisson 64",n,poisson.pmf(n,64)/poisson.pmf(n,64).sum()),
            check("half 0 half 128",[0,128],[.5,.5]),
            check("35G wrong mean",[0,128],[M/(1+M),1/(1+M)]),
            check("exact 128",[128],[1.]),check("exact 4096",[4096],[1.]),
            check("wide",[3,68,250,50000],[.1,.4,.3,.2])]
    save("pair-data",rows)
    save("pair-opt",[optimize(row,k) for row in rows[:6] for k in (256,2048,12288)])
    save("pair-optical",[optical(j) for j in (0,1,12,63,64,65,108,128,512)])
    save("pair-tail",[tail(name,q,w,k) for name,q,w in
                     (("between",rows[3]["first_dark"],rows[3]["both_dark"]),("node",.6,.6*M))
                     for k in (512,1024,2048,4096,8192,16384,32768)])
    # Two fixed physical taps, different uncalibrated efficiencies.
    e1 = 1/(1+sqrt(R))
    e2 = e1/sqrt(R)
    q = (1-(1-R)*e1)**128
    w = (1-(1-R)*(e1+R*e2))**128
    assert max(abs(q-M),abs(w-M*M))<1e-12 and analyzer(128)<.75
    save("pair-fake",[dict(number=128,efficiency1=e1,efficiency2=e2,
                           first=q,both=w,naive=.5+U*q+V*w,actual=analyzer(128))])
    flags = [.5,.5+U,.5+U+V]
    bias,risk = .001,.01
    d = (REF-.75)/2-bias
    save("pair-test",[dict(r=R,h=H,t=T,u=U,v=V,reference=REF,low=min(flags),high=max(flags),
                           threshold=(REF+.75)/2,systematic=bias,risk=risk,
                           trials=ceil(log(1/risk)*np.ptp(flags)**2/(2*d*d)))])


if __name__=="__main__":
    main()
