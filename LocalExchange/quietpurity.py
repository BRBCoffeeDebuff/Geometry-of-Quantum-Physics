"""Purity before and after a channel and one destructive interference probability."""
from common import np,save,figure,finish,blue,green,orange,gray
from math import sqrt,comb
from scipy.linalg import expm
from scipy.optimize import brentq,minimize
from scipy.stats import beta,binom

name="quietpurity"
rng=np.random.default_rng(83013)


def best(delta,s):
    # Supremal darkness and support size, 0 denotes escape of mass.
    if delta==0:
        return 1.,1
    p=1-delta
    if p<=(1-s)/(1+s)+1e-14:
        return sqrt(p/(1-s*s)),0
    def shape(t):
        k=int(np.ceil(np.log(t)/np.log(s))) if t>1e-14 else 256
        z=np.maximum(s**np.arange(max(1,k))-t,0)
        return z/z.sum()
    def fun(t):
        z=shape(t)
        return z@z-p
    t=brentq(fun,0.,s,xtol=1e-15)
    v=shape(t)
    return v@s**np.arange(len(v)),len(v)


def finite(p,s,n):
    if n*p<1:
        return np.nan
    v=s**np.arange(n)
    sol=minimize(lambda a:-(a@v),np.ones(n)/n,jac=lambda a:-v,
                 constraints=[dict(type="ineq",fun=lambda a:p-a@a,jac=lambda a:-2*a),
                              dict(type="eq",fun=lambda a:a.sum()-1,jac=lambda a:np.ones(n))],
                 method="SLSQP",bounds=[(0.,1.)]*n,options=dict(maxiter=500,ftol=1.e-12))
    assert abs(sol.x.sum()-1)<1e-8 and sol.x@sol.x<=p+1e-8
    return -sol.fun


def split(d,x):
    # Build the exact vacuum effect by exponentiating the passive
    # transformation in each total sector BEFORE compressing both inputs.
    theta=np.arctan(sqrt(x))
    v=np.zeros((d*d,2*d-1))
    for n in range(2*d-1):
        i=np.arange(n)
        J=np.diag(np.sqrt((n-i)*(i+1)),-1)
        z=expm(theta*(J-J.T))[:,0]
        for k in range(max(0,n-d+1),min(n,d-1)+1):
            v[d*k+n-k,n]=z[k]
    return v@v.T


def draw(n):
    return rng.normal(size=n)+1j*rng.normal(size=n)


def pure(n):
    w=draw(n)
    return w/np.linalg.norm(w)


def purity(x):
    return np.vdot(x,x).real


def outer(z):
    return np.outer(z,z.conj())


def randomchannel(d,x,reps):
    scores=[]
    effect=split(d,x)
    s=1/(1+x)
    for _ in range(reps):
        V=np.linalg.qr(draw((2*d,d)))[0]
        w=rng.dirichlet(np.ones(6))
        a,b,joint=np.zeros((d,d),complex),np.zeros((d,d),complex),np.zeros((d*d,d*d),complex)
        error=0.
        for y in w:
            r,u=pure(d),pure(d)
            z=(V@u).reshape(d,2)
            out=z@z.conj().T
            a+=y*outer(u)
            b+=y*out
            joint+=y*np.kron(outer(r),out)
            h=np.kron(r[:,None],np.eye(d))
            eig=np.linalg.eigvalsh(h.conj().T@effect@h)[::-1]
            error=max(error,np.max(np.cumsum(eig-s**np.arange(d))))
        gap=purity(a)-purity(b)
        dark=np.vdot(effect,joint).real
        scores.append((gap,1-dark,best(max(gap,0),s)[0]-dark,error))
    return scores


def thermal(mu,n=250):
    return (mu/(1+mu))**np.arange(n)/(1+mu)


def copies(x,eta):
    u=x/(1-x)
    v=eta/(1-x)
    inputquiet=1/(1+(1-x)*u)
    out=thermal(v)
    # A splitter on two identical independent thermal states preserves both.
    odd=out[1:8:2].sum()
    pA=1/(1+2*u)
    pB=1/(1+2*v)
    delta=pA-pB
    floor=1-best(max(0,delta),1/(1+x))[0]
    return dict(x=x,eta=eta,mean_input=u,mean_tested_B=v,purity_A=pA,purity_B=pB,
                purity_gap=delta,quiet_A=inputquiet,first_four_odd=odd,
                sep_floor=floor,linear_floor=max(0,delta)*x/(2*(1+x)),
                truncated_floor=max(0,pA+2*odd-1)*x/(2*(1+x)))


data,finite_rows,random,matched=[],[],[],[]
for x in (.5,.25,2/3):
    s=1/(1+x)
    for delta in [.001,.1,2/15,.3,.5,.7,.85,.92]:
        dark,k=best(delta,s)
        for n in (16,40,100):
            z=finite(1-delta,s,n)
            finite_rows.append(dict(x=x,delta=delta,levels=n,finite_dark=z,
                                   exact_sup=dark,active_support=k,gap=dark-z))
            if k>0 and n>=k:
                assert abs(dark-z)<1e-8
    for eta in [1,.8,.5]:
        data.append(copies(x,eta))
    for d in [2,4,7]:
        scores=randomchannel(d,x,96)
        t=np.array(scores)
        assert t[:,2].min()>=-1e-9 and t[:,3].max()<1e-9
        random.append(dict(x=x,local_dim=d,samples=len(t),
                           max_purity_drop=t[:,0].max(),positive_gaps=(t[:,0]>0).sum(),
                           min_failure=t[:,1].min(),min_slack=t[:,2].min(),
                           max_partial_sum_violation=t[:,3].max()))
    # Matched classical amplitudes. Same R and B as the ideal example.
    # Preparing A as a scaled copy z -> t*z and forwarding it unchanged
    # only cancels at t=1. Supplying a hidden label makes every t pass.
    for a in (0,sqrt(x),1.):
        var=1/(1-x)
        failure=x*(1-a)**2*var/(1+x+x*(1-a)**2*var)
        matched.append(dict(x=x,amplitude_scale=a,mean_A=a*a*var,mean_B_direct=a*a*var,
                     purity_A=1/(1+2*a*a*var),failure_direct=failure,
                     purity_B_if_label=1/(1+2*var),failure_if_label=0.))
save(name+'-data',data)
save(name+'-finite',finite_rows)
save(name+'-random',random)
save(name+'-matched',matched)

# Independent parity test via explicit two-copy Fock probabilities.
# General formula for observing j on the difference port given counts a,b.
def prob(a,b,j):
    if j>a+b:
        return 0
    num=sum((-1)**k*comb(a,k)*comb(b,j-k) for k in range(j+1))
    return num**2*comb(a+b,a)/(2**(a+b)*comb(a+b,j))


rows=[]
for m in [8,24,48,96]:
    d=thermal(1.6,m)
    hist=np.array([sum(p*q*prob(i,k,j) for i,p in enumerate(d)
                      for k,q in enumerate(d)) for j in [1,3,5,7]])
    rows.append(dict(levels=m,odd_through_7=hist.sum(),omitted=1-d.sum()**2,
                  max_error=np.max(abs(hist-thermal(1.6)[1:8:2]))))
assert rows[-1]["max_error"]<1e-8
save(name+'-parity',rows)

trials=[]
for nA,nB,nC,cut in [(24000,48000,4096,6),(30000,60000,3000,4),(30000,60000,6000,10)]:
    bad=.0008
    a=round(nA*.655)
    b=round(nB*.365)
    low_a=beta.ppf(.003,a,nA-a+1)-bad
    low_b=beta.ppf(.003,b,nB-b+1)-bad
    high_c=beta.isf(.003,cut+1,nC-cut)+bad
    floor=(.75*low_a**2+2*low_b-1)/6
    power=(binom.sf(a-1,nA,2/3-bad)*binom.sf(b-1,nB,data[1]['first_four_odd']-bad)
           *binom.cdf(cut,nC,bad))
    trials.append(dict(A_trials=nA,min_A_no_click=a,B_pairs=nB,min_B_odd=b,
                       joint_trials=nC,max_joint_click=cut,lower_A=low_a,
                       lower_B=low_b,upper_click=high_c,separable_floor=floor,
                       certified=int(high_c<floor),joint_power=power))
assert trials[-1]["certified"]
save(name+"-trials",trials)
fig,(ax,ay)=figure(name,"A quiet exit and a change in purity",(10.75,4.3))
d=np.linspace(0,.995,300)
s=2/3
ax.plot(d,[1-best(x,s)[0] for x in d],color=blue,label='Sharp separable limit')
ax.plot(d,d/6,color=green,ls='--',label='Simpler linear bound')
ax.fill_between(d,0,[1-best(x,s)[0] for x in d],color=blue,alpha=.07)
ax.plot([2/15],[0],'o',c=orange,label="Entangled input, ideal device")
ax.set(xlabel="Purity lost from input A to output B",ylabel="Least chance of light at the test port",
       title="What shared randomness allows",ylim=(-.02,.95))
ax.legend(fontsize=9)
t=np.linspace(.3,1,200)
for label,y,c in [("Full parity",[copies(.5,z)['sep_floor'] for z in t],blue),
                  ("Odd reports through seven",[copies(.5,z)['truncated_floor'] for z in t],green)]:
    ay.plot(t,y,c=c,label=label)
ay.set(title="Matched losses on the two returning paths",xlabel="Transmission",ylabel="Guaranteed separation from zero")
ay.legend(fontsize=9)
for a in (ax,ay):
    a.grid(alpha=.15)
finish(fig,name)
