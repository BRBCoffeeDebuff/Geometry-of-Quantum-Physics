"""Two threshold settings, exact projection geometry and finite confidence."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom,beta
from scipy.linalg import expm
name="vacuumtap"
rng=np.random.default_rng(8317)
levels=(.25,.1,.5,2/3)


def certificate(delta,other,L,U,eps,Q):
    # True vacuum probabilities, and a lower bound Q on the weighted dark mass.
    b=np.sqrt(delta)+np.sqrt(eps)
    root=(b+np.sqrt(b*b+4*(1-Q)))/2
    lower=max(0,1-root**2)
    off=np.sqrt((delta+other)*max(0,1-delta-other)) if delta+other<.5 else .5
    ceiling=min(1.,.5+np.hypot(max(abs(L-.5),abs(U-.5)),off))
    return lower,ceiling


def explicit(x,t,z,n,f):
    # Direct detector response to a thermal sum over same-number pairs
    # and to the thermal distribution at the bright exit.
    j=np.arange(n+1)
    no=(1-f)*(1-z)**j
    src=(1-x)*x**j
    total=(1+x)/2
    return np.array([src@no,src@(no*(1-no)),(1-total)*total**j@((1-f)**2*(1-t)**j)])


def expected(x,t,z=.99,f=1e-5):
    p=(1-f)*(1-x)/(1-x*(1-z))
    mismatch=p-(1-f)**2*(1-x)/(1-x*(1-z)**2)
    clear=(1-f)**2/(1+t*(1+x)/(1-x))
    return p,mismatch,clear


def rotated(a,n):
    u=np.arange(1,n+1)
    L=np.diag(np.sqrt(u*(n+1-u)),-1)
    return expm(np.arcsin(np.sqrt(a))*(L-L.T))


def stress(x,d):
    # A random mixed RA and an independent finite channel A->B,F.
    # Use a purification, but do not use its basis to drive the experiment.
    def rand(shape):
        return rng.normal(size=shape)+1j*rng.normal(size=shape)
    q,_=np.linalg.qr(rand((2*d,d)))
    src=rand((d,d,3))
    src[0,0,0]+=2*d
    src/=np.linalg.norm(src)
    u=np.einsum("iae,bfa->ibfe",src,q.reshape(d,2,d))
    v=src[0,0]
    v=v/np.linalg.norm(v)
    w=np.eye(3)-np.outer(v,v.conj())
    rem=np.einsum("el,ijfl->ijfe",w,u)
    lost=np.linalg.norm(rem)**2
    s=1/(1+x)
    Q=sq=dark=0.
    for n in range(2*d-1):
        j=np.arange(n+1)
        ids=j[(j<d)&(n-j<d)]
        M=rotated(1-s,n)
        amp=np.einsum("j,jfe->fe",M[ids,0],u[ids,n-ids])
        rev=np.einsum("j,jfe->fe",M[ids,0],rem[ids,n-ids])
        dark+=np.linalg.norm(amp)**2
        Q+=s**(n/2)*np.linalg.norm(amp)**2
        sq+=s**n*np.linalg.norm(rev)**2
    a=src.reshape(d*d,-1)
    p=np.linalg.norm(src[0])**2
    delta=np.linalg.norm(src[0,1:])**2
    other=np.linalg.norm(src[1:,0])**2
    lead=np.linalg.eigvalsh(a.conj().T@a)[-1]
    ref=src.reshape(d,-1)
    largest=np.linalg.eigvalsh(ref@ref.conj().T)[-1]
    lower,cap=certificate(delta,other,p,p,1-dark,Q)
    assert lower<=lead+1e-8 and largest<=cap+1e-8
    assert sq<=(np.sqrt(delta)+np.sqrt(1-dark))**2+1e-8
    assert Q<=1-lost+np.sqrt(sq*lost)+1e-8
    return dict(x=x,levels=d,lead=lead,lower=lower,largest_ref=largest,ceiling=cap,
                mismatch=delta,lit=1-dark,weighted=Q,perp=lost,projection_sq=sq)


# Primary fixed decisions. Six one-sided binomial limits, no independence
# required among scores computed within either setting.
n=100000
size=.01/6
def hi(k):
    return beta.isf(size,k+1,n-k)


def lo(k):
    return beta.ppf(size,k,n-k+1)


false=1e-5
d=hi(300)/(.99*(1-false))
pmin=(lo(74000)-.01)/.99
pmax=hi(76300)/(1-false)
eps=hi(5)/.90
Q=lo(84300)-.1*eps
lower,upper=certificate(d,d,pmin,pmax,eps,Q)
assert lower>upper and lower>.807
save(name+"-data",[dict(per_setting=n,mismatch_max=300,no_R_min=74000,no_R_max=76300,
     dark_max=5,both_quiet_min=84300,one_side=size,delta=d,R_min=pmin,R_max=pmax,
     nonvacuum=eps,weighted=Q,lower=lower,separable_max=upper)])


def power(z,t,f):
    p,m,clear=expected(.25,t,z,f)
    miss_m=2*binom.sf(300,n,m)
    miss_r=binom.cdf(73999,n,p)+binom.sf(76300,n,p)
    miss_b=binom.cdf(84299,n,clear)
    miss_c=binom.sf(5,n,f)
    return dict(direct=z,tap=t,dark_noise=f,no_R=p,each_mismatch=m,both_quiet=clear,
                ref_fail=miss_r,mismatch_union=miss_m,tap_fail=miss_b,dark_fail=miss_c,
                pass_lower=max(0.,1-miss_m-miss_r-miss_b-miss_c))


save(name+"-trials",[power(z,t,f) for z,t,f in
    [(.99,.106,1e-5),(.99,.106,0.),(.995,.106,1e-5),(.99,.11,1e-5),(.99,.125,1e-5),
     (.98,.106,1e-5),(.90,.106,1e-5),(.99,.106,1e-4)]])
basis,finite,means,examples,contrast=[],[],[],[],[]
for x in levels:
    s=1/(1+x)
    t=1-np.sqrt(s)
    for j in (0,1,2,5,12,32,64,128):
        col=rotated(1-s,j)[:,0]
        dot=np.sqrt(binom.pmf(np.arange(j+1),j,1-s))
        err=np.max(abs(col-dot))
        assert err<1.e-8 and abs(col[0]-s**(j/2))<1e-8
        basis.append(dict(x=x,total=j,empty_overlap=col[0],tap_weight=(1-t)**j,
                          amplitude_error=err))
    for j in (2,4,7):
        finite.extend(stress(x,j) for _ in range(12))
    for last in (12,48,128,256):
        e=np.array(expected(x,t))
        val=explicit(x,t,.99,last,1.e-5)
        err=max(abs(val-e))
        if last==256:
            assert err<1e-8
        means.append(dict(x=x,last=last,ref_no=val[0],mismatch=val[1],
                          both_quiet=val[2],error=err))
    p=1-x
    U=1/(1+t*(1+x)/(1-x))
    # An unrecorded random optical phase is precisely a separable,
    # same-number dephased source. An external label can undo it.
    for tag,lit,q in [('ideal',0,U),('hidden_phase_wire',0,U)]:
        lead=1 if tag=='ideal' else p
        examples.append(dict(x=x,source=tag,lead=lead,nonvacuum=lit,score=q,
                             inferred=certificate(0,0,p,p,lit,q)[0]))
    # The same dephased input with no wire. Evaluate splitter amplitudes
    # directly, including nonzero and zero reference components.
    hit=score=mass=0
    for j in range(257):
        m=np.arange(j+1)
        init=p*x**m*.5*binom.pmf(m,j,.5)
        passprob=binom.pmf(m,j,1-s)
        mass+=sum(init)
        hit+=init@(1-passprob)
        score+=init@passprob*s**(j/2)
    assert abs(mass-1)<1e-8
    examples.append(dict(x=x,source='dephased',lead=p,nonvacuum=hit,score=score,
                         inferred=certificate(0,0,p,p,hit,score)[0]))
    # Mixture of vacuum and a classically flagged coherent beam.
    for energy in (1,4,8,16,32,100):
        delta=x*np.exp(-energy)
        for tap in (t,.005,0.):
            T=p+x*np.exp(-tap*energy/(1-s))
            val,ceil=certificate(delta,0,p+delta,p+delta,0,T)
            if tap==t:
                assert val<=max(p,x)+1.e-8
            contrast.append(dict(x=x,mean_R_if_on=energy,tap=tap,required=t,score=T,
                            mismatch=delta,source_max=max(x,p),claimed=val,ceiling=ceil))
save(name+'-basis',basis)
save(name+'-finite',finite)
save(name+'-cutoff',means)
save(name+'-examples',examples)
save(name+'-tap',contrast)

fig,(a,b)=figure(name,'Two threshold settings can test the source',(10.8,4.1))
grid=np.geomspace(1e-6,.03,350)
for ep,c,label in [(0,green,'Perfect cancellation'),(eps,blue,'Finite dark limit'),(.01,orange,'1% nonvacuum')]:
    a.semilogx(grid,[certificate(v,v,pmin,pmax,ep,Q)[0] for v in grid],c=c,label=label)
a.semilogx(grid,[certificate(v,v,pmin,pmax,0,Q)[1] for v in grid],c=gray,ls='--',label='Separable ceiling')
a.axvline(d,c=gray,alpha=.55,ls=':')
a.plot(d,lower,'o',color=blue)
a.set(title='Under the stated calibration',xlabel='Upper limit on each direct mismatch',
      ylabel='Weight in a single source state',ylim=(.64,.90))
a.legend(fontsize=8,loc='lower left')
energy=np.linspace(.1,30,260)
for tap,c,label in [(1-np.sqrt(.8),blue,'Matched tap'),(.005,orange,'Too weak'),(0,green,'Disconnected')]:
    y=.75+.25*np.exp(-tap*energy/.2)
    b.plot(energy,[certificate(.25*np.exp(-u),0,.75,.75,0,q)[0] for u,q in zip(energy,y)],c=c,label=label)
b.axhline(.75,c=gray,ls='--',label='True source maximum')
b.set(title='A separable source with a miscalibrated tap',xlabel='Mean photons in the reference when lit',
      ylabel='Inferred weight if calibration is assumed',ylim=(.42,1.04))
b.legend(fontsize=8,loc='lower right')
for ax in a,b:
    ax.grid(alpha=.16)
finish(fig,name)
