"""A chain with a larger early fraction and a later completion."""
from math import comb, factorial
from scipy.linalg import expm
from common import np,save,figure,finish,blue,orange

rows,tests=[],[]


def run(n,variant,rate=1.):
    nodes=np.arange(n+1)
    j=nodes[1:]
    if variant=="rotation":
        links=np.sqrt(j*(n+1-j))/n
        freq=1-2*nodes/n
        law=np.array([comb(n,k) for k in nodes])/2**n
    else:
        links=np.full(n,.5)
        links[[0,-1]]=np.sqrt(.5)
        freq=np.cos(np.pi*nodes/n)
        law=np.full(n+1,1./n)
        law[[0,-1]]*=.5
    h=rate*(np.diag(links,1)+np.diag(links,-1))
    width=np.ptp(np.linalg.eigvalsh(h))
    assert abs(width-2*rate)<1e-10
    for count in (121,241):
        err=gain=0.
        for t in np.linspace(0,n*np.pi/2,count):
            y=expm(-1j*t*h)[:,0]
            phase=np.exp(-1j*rate*t*freq)
            remote=abs(y[-1])**2
            base=np.sin(t/n)**(2*n)
            err=max(err,abs(y[0]-law@phase),abs(y[-1]-(law*(-1)**nodes)@phase))
            if variant=="rotation":
                err=max(err,abs(base-remote))
            if n==3 and variant=="extrema":
                err=max(err,abs(remote-((2*np.sin(t/2)-np.sin(t))/3)**2))
            gain=max(gain,remote-base)
            if count==241:
                rows.append(dict(steps=n,model=variant,t_pi=t/np.pi,fraction=t/(n*np.pi/2),
                                 above=remote,fast=base,difference=remote-base,width=width))
        probe=.18
        coeff=np.prod(rate*links)/factorial(n)
        approx=abs(expm(-1j*probe*h)[-1,0])/probe**n
        primary=abs(expm(-1j*np.pi*h)[-1,0])**2
        if n==3 and variant=="extrema":
            assert abs(primary-4/9)<1e-10 and primary-27/64>1e-9
        if variant=="extrema":
            assert abs(coeff-2**(1-n)/factorial(n))<1e-12
            assert gain<1e-9 if n==2 else gain>1e-9
        assert abs(approx/coeff-1)<.02 and err<1e-9
        tests.append(dict(n=n,model=variant,points=count,width=width,amplitude_coefficient=coeff,
                          finite_ratio=approx/coeff,identity_error=err,prob_pi=primary,
                          max_gain=gain,end_prob=remote))


for steps in [2,3,4,6]:
    run(steps,"rotation")
    run(steps,"extrema")
run(3,"faster_drive",1.05)
save("race-data",rows)
save("race-tests",tests)
print(max(r["identity_error"] for r in tests))
fig,(a,b)=figure("race","Getting more across early and finishing first are different goals")
for tag,col,lab in [("rotation",blue,"Earliest finish"),("extrema",orange,"Chebyshev spectrum")]:
    d=[r for r in rows if r["steps"]==3 and r["model"]==tag]
    a.plot([r["t_pi"] for r in d],[r["above"] for r in d],color=col,label=lab,lw=2)
a.set_ylabel("Probability above two steps")
a.legend(loc="upper left",fontsize=9)
a.set_xlabel("Half-width × time / π")
a.axvline(1,color="#6c7680",ls=":")
d=[r for r in d if r["t_pi"]<=1.15]
b.plot([r["t_pi"] for r in d],[100*r["difference"] for r in d],lw=2,color=orange)
b.axhline(0,lw=1,color=blue)
b.scatter([1],[100*13/576],color=orange,zorder=4)
b.annotate("+2.26 points",(1,100*13/576),xytext=(.78,3.5),fontsize=9)
b.set_xlabel("Early interval, half-width × time / π")
b.set_ylabel("Chebyshev advantage (percentage points)")
b.set_ylim(-4,4.3)
finish(fig,"race")
