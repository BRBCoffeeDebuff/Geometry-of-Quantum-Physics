"""Matched thermal marginals with and without a number-correlated reference."""
from itertools import product
from math import comb,log,sqrt
from scipy.special import roots_genlaguerre
from common import np,save,figure,finish,blue,orange,green

states=list(product((0,1),repeat=3))
score=np.array([h*((a!=b)-.5) for h,a,b in states])
axes=np.array(states)
rows,tests,scan=[],[],[]


def exact(mu,h,s,d,pair):
    # Probability of silence for the subset of counters indexed by H,A,B.
    def silence(H,A,B):
        y=(A+B)*s/2
        exponent=1-(1-H*h)*(1-y) if pair else H*h+y
        return (1-d)**(H+A+B)/(1+mu*exponent)**2
    cells=[]
    for bits in states:
        p=0.
        for mask in states:
            if all(i or j for i,j in zip(bits,mask)):
                p+=(-1)**sum(i*j for i,j in zip(bits,mask))*silence(*mask)
        cells.append(p)
    return np.array(cells)


def paired(mu,h,s,d,cutoff):
    # Independent pair number sum and explicit multinomial routing to A, B or loss.
    mix=np.zeros(8)
    for n in range(cutoff+1):
        weight=(n+1)*(mu/(1+mu))**n/(1+mu)**2
        if not weight:
            continue
        H=1-(1-d)*(1-h)**n
        pAB=np.zeros(4)
        for j in range(n+1):
            for k in range(n-j+1):
                p=comb(n,j)*comb(n-j,k)*(s/2)**(j+k)*(1-s)**(n-j-k)
                A=1 if j else d
                B=1 if k else d
                pAB+=p*np.array([(1-A)*(1-B),(1-A)*B,A*(1-B),A*B])
        mix+=weight*np.kron([1-H,H],pAB)
    return mix


def gaussian(mu,h,s,d,n):
    x,w=roots_genlaguerre(n,1.)
    silent=(1-d)*np.exp(-mu*x[:,None]*[h,s/2,s/2])
    return np.array([w@np.prod(np.where(bits,1-silent,silent),axis=1) for bits in states])


def check(case,mu,h,s,d):
    signals=[]
    for pair in (False,True):
        label="pairs" if pair else "waves"
        p=exact(mu,h,s,d,pair)
        assert abs(p.sum()-1)<1e-10 and min(p)>-1e-12
        errors=[]
        for grid in [4,16,48]:
            y=(paired if pair else gaussian)(mu,h,s,d,grid)
            errors.append(max(abs(p-y)))
        assert errors[-1]<1e-9
        signals.append(np.r_[p[:4]+p[4:],p[4:].sum()])
        z=p@score
        if not pair:
            assert z<1e-10
        for bits,v in zip(states,p):
            rows.append(dict(case=case,model=label,mu=mu,ref_eff=h,signal_eff=s,dark=d,
                             H=bits[0],A=bits[1],B=bits[2],prob=v))
        tests.append(dict(case=case,model=label,score=z,herald=sum(p[4:]),
                          marginal_none=p[0]+p[4],marginal_single=sum(p[[1,2,5,6]]),
                          marginal_double=p[3]+p[7],err4=errors[0],err16=errors[1],err48=errors[2]))
    assert max(abs(signals[0]-signals[1]))<1e-10


check("primary",.08,.75,.8,1e-4)
check("loss",.08,.75,.35,1e-4)
check("bright",.55,.75,.8,1e-4)
check("vacuum",0,.75,.8,1e-4)
check("dark",.08,.75,.8,.02)
N=50000
threshold=.05**2/2+.002+sqrt(log(100)/(2*N))
assert tests[1]["score"]>threshold and tests[3]["score"]<0
# Shared electronic veto transforms simultaneous clicks to random exclusive ones.
p=exact(.55,.75,.8,1e-4,False)
for i in (0,4):
    p[i+1:i+3]+=p[i+3]/2
    p[i+3]=0
assert p@score>threshold
# Threshold and score use all trials. The veto is a deliberately broken detector.
print("decision",threshold,"veto",p@score)
rng=np.random.default_rng(712)
Z=(rng.normal(size=(2048,2))+1j*rng.normal(size=(2048,2)))*np.sqrt(.08/2)
eta=(1-1/np.sqrt(3))/2
c,t=np.sqrt(eta),np.sqrt(1-eta)
for phi in np.arange(3)*2*np.pi/3:
    U=np.array([[c,t],[-t,c]])*np.array([1.,np.exp(1j*phi)])
    assert max(abs(np.sum(abs(Z@U.T)**2,axis=1)-np.sum(abs(Z)**2,axis=1)))<1e-10
for s in np.linspace(0,1,101):
    scan.append(dict(efficiency=s,wave=exact(.08,.75,s,1e-4,False)@score,
                     pairs=exact(.08,.75,s,1e-4,True)@score,cut=threshold))
save("idler-data",rows)
save("idler-tests",tests)
save("idler-scan",scan)
fig,(a,b)=figure("idler","The signal alone agrees. An earlier reference separates the preparations.",size=(10,3.7))
for i,lab,col,field in [(0,"Gaussian waves",orange,"wave"),(1,"Paired numbers",blue,"pairs")]:
    d=tests[i]
    a.bar(np.arange(3)+(i-.5)*.35,[d[k] for k in ["marginal_none","marginal_single","marginal_double"]],
          color=col,width=.35,label=lab)
    b.plot([r["efficiency"] for r in scan],[r[field] for r in scan],color=col,lw=2)
a.set_xticks([0,1,2],["Neither","One bank","Both"])
a.set_ylabel("Fraction of all signal trials")
a.legend(fontsize=9)
b.axhline(threshold,ls=":",color=green,label="Rejection threshold")
b.scatter([.8],[tests[1]["score"]],s=33,color=blue,zorder=3)
b.set_xlabel("Signal detection efficiency")
b.set_ylabel("Mean score with reference")
b.legend(fontsize=9,loc="lower right")
finish(fig,"idler")
