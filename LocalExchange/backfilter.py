"""Finite dark overlap and a randomized three-filter return test."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import pi,exp
from scipy.optimize import linprog
rng=np.random.default_rng(68014)
eps=1e-9
N=60000
cut=2/3+.01
bias=.002
risk=exp(-2*N*(.01-bias)**2)
assert risk<.001
def limit(c,b):
    if b*b>c+eps and b>0:raise ValueError()
    if c>=1:return 1.
    a=max(0.,(b-c)/(1-b))
    return c-(1-c)*a*a
def rule(c,b):
    return 2.75*c-2.25*b+.5
# Stable rational example. The first coordinates are shared.
t=np.array([1.]*11+[8/17]*289)
def bases(x):
    D=np.diag(x)
    P=np.vstack([np.eye(len(x)),np.zeros_like(D)])
    Q=np.vstack([D,np.diag(np.sqrt(1-x**2))])
    M=P+Q
    return P,Q,M/np.linalg.norm(M,axis=0)
def measure(P,Q,M):
    def power(m):return np.linalg.norm(m)**2/m.shape[1]
    A=Q.conj().T@P
    return np.array([power(A),power(M.conj().T@P),power(M.conj().T@Q),
                     power(P.conj().T@(Q@A))])
exact=measure(*bases(t))
assert max(abs(exact[:3]-np.array([.25,.745,.745])))<eps
assert abs(exact[3]-limit(.25,.49))<eps
rows=[]
for tag,x in [('sharp',t),('equal',np.full(4,.5)),('dark',np.zeros(5)),('same',np.ones(3)),
              ('overlap',np.array([1.,0.,0.,0.]))]:
    c,p,q,v=measure(*bases(x))
    b=min(1.,p+q-1)
    assert abs((x**4).mean()-v)<eps and c*c-eps<=v<=limit(c,b)+eps
    rows.append(dict(case=tag,rank=len(x),first=c,pm=p,qm=q,back=v,
          sharp_bound=limit(c,b),simple=rule(c,b),reset_to_best=c*max(x*x)))
save('backfilter-data',rows)
def unit(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
for _ in range(1500):
    n=int(rng.integers(2,11))
    x=rng.random(n)
    P,Q,M=bases(x)
    if rng.random()<.5:M=unit(2*n)[:,:n]
    c,p,q,v=measure(P,Q,M)
    R=unit(2*n)
    assert max(abs(measure(R@P,R@Q,R@M)-[c,p,q,v]))<eps
    assert v<=limit(c,p+q-1)+eps and v<=rule(c,p+q-1)+eps
grid=[]
for k in [20,80,320,1280,510]:
    z=np.linspace(0,1,k+1)
    res=linprog(-z**4,A_eq=np.stack([np.ones_like(z),z**2]),b_eq=[1.,.25],
                A_ub=-z[None,:],b_ub=[-.49],method='highs',
                options=dict(primal_feasibility_tolerance=1e-10,dual_feasibility_tolerance=1e-10))
    assert res.success and -res.fun<exact[-1]+eps
    grid.append(dict(intervals=k,value=-res.fun,error=exact[-1]+res.fun,
                residual=max(abs(res.eqlin.residual)),support=(res.x>eps).sum()))
assert abs(grid[-1]["error"])<eps
save("backfilter-grid",grid)
angles=[]
th=np.arcsin(np.sqrt(.30))
for leak in [0.,.001,.01,.1]:
    for L in [1.,1.01,1.1]:
        d=np.arccos(np.sqrt(leak))
        lo=np.cos(min(pi/2,L*(pi/2-th)))**2
        hi=np.cos(max(0,d-L*th))**2
        for hit in [max(0,d-L*th),min(pi/2,L*(pi/2-th))]:
            assert abs(hit-d)<=L*th+eps and hit<=L*(pi/2-th)+eps
            v=lambda x:np.array([np.cos(x),np.sin(x)])
            assert abs(abs(v(hit)@v(0))**2-np.cos(hit)**2)<eps
        angles.append(dict(leak=leak,speed=L,lower=lo,upper=hi))
save("backfilter-angles",angles)
trials=[]
for case,back,drift in [('sharp',exact[3],0.),('sharp+bias',exact[3],bias),
                         ('reset',.25,0.),('reset-bias',.25,-bias)]:
    # Score = 1 for a two-pass return, Q rejection on a single pass,
    # or a pass at M. An unresolved outcome must be handled separately.
    rates=np.array([back,1-exact[0],exact[1],exact[2]])+drift
    weights=np.array([4,11,9,9])/33
    states=np.outer(weights,[1.,1.])*np.stack([rates,1-rates],axis=1)
    blocks=12000
    counts=rng.multinomial(N,states.ravel(),size=blocks).reshape(blocks,4,2)
    score=counts[:,:,0].sum(1)/N
    pred=weights@rates
    se=np.sqrt(pred*(1-pred)/(N*blocks))
    assert abs(score.mean()-pred)<5*se
    trials.append(dict(case=case,blocks=blocks,attempts=N,theory=pred,observed=score.mean(),se=se,
                cutoff=cut,rejected=(score>cut).sum(),error_limit=risk))
save("backfilter-trials",trials)
fig,(ax,bx)=figure("backfilter","How much light can make it back?",(9.9,3.9))
r=np.linspace(0,.1,301)
ax.plot(r,np.cos(np.arccos(np.sqrt(r))-1.01*th)**2,color=blue,label="upper")
ax.axhline(np.cos(1.01*(pi/2-th))**2,color=green,label="lower")
ax.axhline(.30,color=gray,ls=":",label="ideal")
ax.set(xlabel="leak between opposite poles",ylabel="transmission at the 70/30 setting",xlim=(0,.10))
ax.legend(fontsize=8)
b=np.linspace(.24,.5,401)
h=[limit(.25,x) for x in b]
bx.fill_between((1+b)/2,1/16,h,color=green,alpha=.15)
bx.plot((1+b)/2,h,color=green,label="largest ideal return")
bx.scatter([.745,.745],[exact[3],.25],color=[blue,orange],zorder=3)
bx.annotate("reset",(.745,.25),xytext=(-32,7),textcoords="offset points",color=orange)
bx.annotate("ideal",(.745,exact[3]),xytext=(-32,4),textcoords="offset points",color=blue)
bx.set(xlabel="average pass through the third filter",ylabel="unconditional return after two passes",ylim=(0,.3))
bx.legend(fontsize=8,loc='lower left')
finish(fig,'backfilter')
