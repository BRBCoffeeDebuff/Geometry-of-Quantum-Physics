"""Exact cyclic triples, independent finite direction programs and deliberate erasure."""
from itertools import permutations
from math import log,ceil,sqrt
from scipy.optimize import linprog
from scipy.stats import poisson
from common import np,save,figure,finish,blue,orange,green,gray

name="sharedtriple"
seed=82015
rng=np.random.default_rng(seed)
w=np.exp(2j*np.pi/3)
t=w**np.arange(3)
F=w**np.outer(np.arange(3),np.arange(3))
critical=2*log(2)/3


def model(q):
    q=np.asarray(q)
    assert min(q)>=0 and abs(sum(q)-1)<1.e-12
    a,b,c=sorted(q,reverse=True)
    g=q@t
    s=max(0.,a-(sqrt(b)+sqrt(c))**2)
    return g,s,max(abs(g),a-sqrt(b*c))


def design(q):
    X=np.sqrt(q)[:,None]*F
    G=X.conj().T@X
    # Deduct the largest balanced row for which the residual is on the
    # half-overlap boundary, solving the circle intersection independently.
    j=np.argmax(q)
    u=t[j]
    g=G[0,1]
    s=0.
    if abs(g)>.5+1.e-13:
        # |g-s*u|^2=(1-s)^2/4
        # Solve in the remaining weight v. Accumulate 1-g/u directly
        # from the two smaller sectors for pulses near the vacuum.
        h=sum(q[k]*(1-t[(k-j)%3]) for k in range(3) if k!=j)
        D=h.real**2-3*h.imag**2
        if abs(D)<1.e-14*abs(h)**2:
            D=0.
        v=(4*h.real+2*sqrt(max(0.,D)))/3
        s=max(0.,1-v)
        z=u*(v-h)
    else:
        v=1.
        z=g
    h=max(0.,v*v-4*abs(z)**2)
    if s>0 or abs(abs(g)-.5)<1.e-13:
        h=0.
    a=sqrt(max(0.,(v+sqrt(h))/2))
    b=z/a if a>1.e-10 else 0.
    Y=np.vstack([sqrt(max(0.,s))*F[j], [a,b,0],[0,a,b],[b,0,a]])
    err=max(abs(Y.conj().T@Y-G).ravel())
    basis=q>1.e-12
    M=Y@np.linalg.pinv(X[basis,:])
    residual=np.max(abs(M.conj().T@M-np.eye(sum(basis))))
    score=(abs(Y)*abs(np.roll(Y,-1,axis=1))).sum(axis=0)
    return score,s,err,residual


def check(q):
    g,s,answer=model(q)
    achieved,spent,err,residual=design(q)
    assert max(err,residual,abs(spent-s),max(abs(achieved-answer)))<1.e-8,(q,s,spent,answer,achieved,residual)
    return dict(q0=q[0],q1=q[1],q2=q[2],radius=abs(g),failure=s,optimal=answer,
                achieved=max(achieved),gap=answer-abs(g),gram_error=err,isometry_error=residual)


def sectors(mu):
    k=np.arange(72)
    prob=poisson.pmf(k,mu)
    v=np.array([prob[j::3].sum() for j in range(3)])
    assert abs(v@t-np.exp(mu*(w-1)))<1.e-13
    return v


rows=[]
for mu in [0,.0001,.001,.005,.01,.025,.05,.1,.15,.2,.25,.3,.4,.45,critical,.5,.6,.8,1.,2.,4.]:
    d=check(sectors(mu))
    rows.append(dict(mu=mu,**d,rate_ratio=d["gap"]/mu if mu>0 else "undefined",
                     omitted=poisson.sf(71,mu)))
save(name+"-data",rows)
# Retain the original, ill-conditioned intersection at mu=0.0001.
q=sectors(.0001)
X=np.sqrt(q)[:,None]*F
g=(X.conj().T@X)[0,1]
B=.5-2*g.real
old=(-B-sqrt(B*B-3*(abs(g)**2-.25)))/1.5
a=sqrt((1-old)/2)
b=(g-old)/a
bad=np.vstack([sqrt(old)*F[0],[a,b,0],[0,a,b],[b,0,a]])@np.linalg.pinv(X)
save(name+"-precision",[dict(mu=.0001,original=max(abs(bad.conj().T@bad-np.eye(3)).ravel()),
                                  corrected=rows[1]["isometry_error"])])
hold=[]
for q in [[1.,0.,0.],[.75,.25,0.],[.82,.16,.02],[.8,.1,.1],[.72,.21,.07],
          [.58,.37,.05],[.48,.34,.18],[1/3]*3,[2/3,1/6,1/6]]:
    for perm in sorted(set(permutations(q))):
        hold.append(check(np.array(perm)))
save(name+"-held",hold)

# Random output amplitudes. Search both arbitrary and nearly phase-aligned rows.
stress=[]
for kind in ["complex","almost real","sparse"]:
    z=rng.normal(size=(150000,3))+1j*rng.normal(size=(150000,3))
    if kind=="almost real":
        z=abs(z)*np.exp(1j*rng.normal(size=z.shape)*.001)
    if kind=="sparse":
        z[:,2]=0
    z/=np.linalg.norm(z,axis=1)[:,None]
    c=z@F.conj()/sqrt(3)
    pairs=z*np.roll(z,-1,axis=1)
    residual=np.max(abs(c[:,0]**2-c[:,1]*c[:,2]-pairs.sum(axis=1)))
    largest,middle,smallest=np.sort(abs(c),axis=1).T[::-1]
    slack=abs(pairs).sum(axis=1)-largest**2+smallest*middle
    assert residual<1.e-12 and min(slack)>-1.e-12
    stress.append(dict(kind=kind,n=len(z),seed=seed,min_slack=min(slack),identity_error=residual))
save(name+"-rows",stress)

# Independent finite LP in the Fourier basis. Unit directions u are rotated
# through three outputs, so only the diagonal completeness constraints remain.
D=9000
U=rng.normal(size=(D,3))+1j*rng.normal(size=(D,3))
U/=np.linalg.norm(U,axis=1)[:,None]
grid=[]
for q in [sectors(.25),sectors(.41),np.array([.82,.16,.02]),np.array([.58,.37,.05]),
          np.array([.75,.25,0.])]:
    X=np.sqrt(q)[:,None]*F
    for n in [600,2400,9000]:
        dirs=np.vstack([np.eye(3),U[:n]])
        amplitudes=abs(dirs@X)
        score=(amplitudes*np.roll(amplitudes,-1,axis=1)).mean(axis=1)
        M=(abs(dirs)**2).T
        fit=linprog(score,A_eq=M,b_eq=[1,1,1],method="highs")
        assert fit.success and max(abs(M@fit.x-1))<1.e-8
        g,s,best=model(q)
        assert fit.fun>best-1.e-8
        grid.append(dict(q0=q[0],q1=q[1],q2=q[2],seed=seed,directions=len(dirs),
                         search=fit.fun,analytic=best,search_excess=fit.fun-best))
save(name+"-grid",grid)

p=1-model(sectors(.25))[1]
cut=.95*p
N=ceil(log(100)/(2*(.05*p-.002)**2))
trials=[]
for v,bias in [(p,-.002),(.9*p,.002)]:
    reps=30000
    y=rng.binomial(N,v+bias,size=reps)/N
    trials.append(dict(conclusive=v,bias=bias,N=N,cut=cut,reject_below=np.mean(y<cut),
                       repeats=reps,seed=seed,sd=y.std(ddof=1)))
save(name+"-trials",trials)

fig,(a,b)=figure(name,"The exact price of using one meter for three phases",(11.1,4.4))
x=np.linspace(0,.62,400)
v=[model(sectors(mu)) for mu in x]
base=np.array([abs(g) for g,s,y in v])
opt=np.array([y for g,s,y in v])
a.plot(x,opt,color=blue,lw=2,label="Best common meter")
a.plot(x,base,color=green,ls="--",label="Tune for each pair")
a.axvline(critical,color=gray,ls=":")
a.set(xlabel="Mean excitation number",ylabel="Least overlap",title="Three equally spaced coherent pulses")
a.legend(loc="lower left",fontsize=9)
b.plot(x,opt-base,color=orange,lw=2,label="Unavoidable loss")
b.axvline(critical,color=gray,ls=":")
b.plot(.25,model(sectors(.25))[2]-abs(model(sectors(.25))[0]),"o",color=blue)
b.set(xlabel="Mean excitation number",ylabel="Added overlap",title="Where the meter must lose information",
      ylim=(-.001,.033))
b.annotate("One quarter excitation",xy=(.25,.0246),xytext=(.185,.0300),fontsize=10,
           arrowprops=dict(arrowstyle="->",color=gray))
finish(fig,name)
