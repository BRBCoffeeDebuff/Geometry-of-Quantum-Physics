"""Entropy of a possible input signal from the geometry of a split purification."""
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.special import xlogy
from scipy.stats import binom
from scipy.linalg import expm
from math import comb,sqrt
name="sourceprice"


def entropy(p):
    return -np.sum(xlogy(p,p))


def g(n):
    n=np.maximum(n,0)
    return xlogy(1+n,1+n)-xlogy(n,n)


def theory(a,mu,y):
    r,e=a*mu,y*mu
    q=np.sqrt((1+r+e)**2-4*a*y*mu*(1+mu))
    return g((q-1+r-e)/2)+g((q-1+e-r)/2)


def splitlaw(d,u):
    # Fixed-total states by repeated creation on the two exits.
    A=np.zeros((d+1,d+1))
    A[0,0]=1
    for n in range(1,d+1):
        j=np.arange(n+1)
        A[n]=0
        A[n,:n]=A[n-1,:n]*np.sqrt((n-j[:-1])*(1-u)/n)
        A[n,1:n+1]+=A[n-1,:n]*np.sqrt(j[1:]*u/n)
    return A


def fock(t,a,y):
    d=len(t)-1
    R,E=splitlaw(d,a),splitlaw(d,y)
    # Reshape a pure four-mode vector as RE versus BF and take singular
    # values blockwise. r-e=f-b is conserved, and b+r=f+e=n.
    spec=[]
    for k in range(-d,d+1):
        r=np.arange(max(k,0),d+1+min(k,0))[:,None]
        b=np.arange(max(-k,0),d+1-max(k,0))[None,:]
        n=b+r
        m=np.minimum(d,n)
        block=np.where(n<=d,np.sqrt(t[m])*R[m,r]*E[m,r-k],0.)
        spec.extend(np.linalg.svd(block,compute_uv=False)**2)
    assert abs(sum(spec)-1)<1e-9
    left=t@(R*R)
    right=t@np.array([np.r_[z[:n+1][::-1],np.zeros(d-n)] for n,z in enumerate(R)])**2
    return entropy(left),entropy(right),entropy(np.array(spec)),1-sum((t@(E*E))**2)


def phase(x,d):
    # Compare a sign on level two to matching inverse signs at the device.
    # Direct projection of the heterodyne conjugator dilation on the dark mode.
    bad=good=analytic=0.
    for n in range(d+1):
        k=np.arange(n)
        v=np.diag(np.sqrt((n-k)*(k+1)),-1)
        col=expm(np.arctan(sqrt(x))*(v-v.T))[:,0]
        j=np.arange(n+1)
        phi=np.where(j==2,-1,1)
        # Heterodyne preparation channel Kraus amplitudes,
        # derived by integrating coherent-state matrix elements.
        amp=np.array([sqrt((1-x)*x**i*comb(n,i)/2**(n+1)) for i in j])
        bad+=(col@(amp*phi))**2
        good+=(col@(amp*phi*phi))**2
        analytic+=((1-x)/2)*((1+x)/2)**n*(1-2*binom.pmf(2,n,x/(1+x)))**2
    return dict(x=x,last=d,matched=good,unmatched=bad,binomial=analytic,
                omitted=((1+x)/2)**(d+1),phase_probe_odd=(1-x)*4*x*x/(1+x*x))


records,checks,small,phases=[],[],[],[]
for x in (.5,.25,2/3):
    mu=(1+x)/(1-x)
    a=x/(1+x)
    for y in (0.,.125,.25,.5,.75,.875,1.):
        e=theory(a,mu,y)
        records.append(dict(x=x,reference_share=a,hidden_share=y,mean_total=mu,
                            S_R=g(a*mu),S_B=g((1-a)*mu),S_A=e,excess=e-g(a*mu)))
    for d in (8,24,64,144):
        z=mu/(1+mu)
        t=(1-z)*z**np.arange(d+1)
        t/=t.sum()
        for y in (0.,.25,1.):
            r,b,h,p=fock(t,a,y)
            checks.append(dict(x=x,last=d,hidden_share=y,S_R=r,S_B=b,S_A=h,hidden_impurity=p,
                               tail=z**(d+1),error=h-theory(a,mu,y)))
            if d==144:
                assert abs(h-theory(a,mu,y))<1.e-8
        test=phase(x,d)
        assert abs(test['unmatched']-test['binomial'])<1e-9
        assert abs(1-test['matched']-test['omitted'])<1e-9
        phases.append(test)
for a in (.2,1/3,.49,.5,.51,.7):
    for y in (0,.5,1):
        for label,t in [("one",np.array([0.,1.])),("two-level",np.array([.7,.3])),
                       ("gapped",np.array([.35,0.,0.,.65])),("flat",np.ones(13)/13)]:
            r,b,h,p=fock(t,a,y)
            assert abs(entropy(t@(splitlaw(len(t)-1,1-a)**2))-b)<1e-10
            assert h>=min(r,b)-1e-10
            small.append(dict(bright=label,ref=a,hidden=y,S_R=r,S_B=b,S_A=h,
                              hidden_impurity=p,difference=h-r))
save(name+"-data",records)
save(name+"-entropy",checks)
save(name+"-finite",small)
save(name+"-phases",phases)

# Directly undoing a transmission below one is ill-conditioned at high number.
save(name+"-loss",[dict(x=x,n=n,distinguishability_loss=(1-x)**n)
                  for x in [.25,.5,2/3] for n in [1,2,10,30,100,1000]])
a=.5
# The two-outcome phase question tests the projector orthogonal to
# |00>+x|22>. No postselection in the other sectors.
prob=(1-a)*4*a*a/(1+a*a)
n=128
save(name+"-trials",[dict(x=a,ideal=0,flipped=prob,bias=.01,n=n,cut=16,
                    false_positive=binom.sf(15,n,.01),false_negative=binom.cdf(15,n,prob-.01))])

fig,(ax,ay)=figure(name,"Who holds the missing part of the state?",(10.7,4.1))
z=np.linspace(0,1,250)
for a,c,label in [(1/3,blue,'Reference gets 1/3'),(.5,green,'Equal shares'),(2/3,orange,'Reference gets 2/3')]:
    ax.plot(z,theory(a,3,z)-g(a*3),c=c,label=label)
ax.axhline(0,ls=':',c=gray)
ax.set(title='Thermal bright mode, mean three',xlabel='Fraction of purifier kept outside the device',
       ylabel='Signal entropy minus reference entropy (nats)')
ax.legend(fontsize=9)
for x,c in [(.25,green),(.5,blue),(2/3,orange)]:
    r=[k for k in phases if k["x"]==x][-1]
    ay.bar([str(round(x,3))],[1-r["unmatched"]],color=c,width=.55)
ay.set(title='A hidden sign on just the two-photon level',
       xlabel='Source probability ratio',ylabel='Lit probability if sign is left uncorrected')
ay.text(.5,.09,"Both matched devices stay dark",ha="center",transform=ay.transAxes,
        color="white",bbox=dict(facecolor=gray,boxstyle="round,pad=.4",edgecolor='none'))
for k in (ax,ay):
    k.grid(alpha=.16)
finish(fig,name)
