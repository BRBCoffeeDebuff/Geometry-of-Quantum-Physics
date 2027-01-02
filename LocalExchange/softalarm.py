"""A scalar early instrument and dual linear bounds for two successive decisions."""
from common import np,figure,finish,save,blue,green,orange,gray
from scipy.optimize import minimize
from scipy.stats import nbinom
from scipy.linalg import expm
name='softalarm'
eta=.6
def problem(mu,task,N):
    q=mu/(1+mu)
    j=np.arange(N+1)
    # Tail rule e_N for all j>=N. First N weights are exact.
    a=(j-mu)*q**j/mu
    a[-1]=N*q**(N-1)
    assert abs(a.sum())<1e-12
    ops=[]
    for m in range(N+1):
        k=np.arange(1,m+1)
        J=np.diag(np.sqrt(k*(m+1-k)),1)
        w=eta*q**m/(mu*(1+mu)**3)
        X=J+J.T
        op=w*(X if task=='phase' else X/2+(m/2-mu)*np.eye(m+1))
        ops.append(op)
    return a,ops
def value(e,ops,detail=False):
    # Return an achievable score and coefficients of a supporting affine function.
    val=0.;g=e*0.;base=0.;violation=0.;primal=0.
    for m,A in enumerate(ops):
        for yes in (0,1):
            p=e[:m+1] if yes else 1-e[:m+1]
            root=np.sqrt(p)
            D=root[:,None]*A*root
            l,U=np.linalg.eigh(D)
            lp=np.maximum(0,l)
            val+=lp.sum()
            if min(p)<=0:continue
            z=(U**2@lp)/p
            g[:m+1]+=(2*yes-1)*z
            if not yes:base+=z.sum()
            if detail:
                T=U/root[:,None]
                Z=(T*lp)@T.T
                F=root[:,None]*U[:,l>0]
                F=F@F.T
                primal+=np.einsum('ij,ji',A,F)
                for h in [Z,Z-A,F,np.diag(p)-F]:
                    violation=max(violation,-np.linalg.eigvalsh(h)[0])
    return val,g,base,violation,primal
def plane(mu,g,b,a,s):
    # Evaluate the dual over the whole box, including unrestricted j>N.
    # g_N multiplies e_N only. a_N in the saved policy includes the infinite tail.
    N=len(a)-1
    q=mu/(1+mu)
    extra=(N+1)*q**N
    A=np.r_[a,extra];A[N]-=extra
    G=np.r_[g,0.]
    slopes=G/A
    V=b+slopes*s+np.maximum(0,G[None,:]-slopes[:,None]*A).sum(axis=1)
    i=V.argmin()
    return V[i],slopes[i]
def stepinfo(e,ops):
    g=e*0.;H=np.zeros((len(e),len(e)));val=0.
    for m,A in enumerate(ops):
        if not m:continue
        for yes in (1,0):
            p=e[:m+1] if yes else 1-e[:m+1]
            w=np.sqrt(p)
            l,V=np.linalg.eigh(w[:,None]*A*w)
            # Remove numerical zeros forced by the odd dimension of X.
            l[abs(l)<np.max(abs(l))*5e-15]=0
            pos=l>0;neg=l<0
            u=l[pos];v=-l[neg]
            val+=u.sum()
            g[:m+1]+=(2*yes-1)*(V[:,pos]**2@u)/p
            c=np.sqrt(2*u[:,None]*v/(u[:,None]+v))
            W=((V[:,pos][:,:,None]*V[:,neg][:,None,:]*c).reshape(len(l),-1)/p[:,None])
            H[:m+1,:m+1]+=W@W.T
    return val,g,H
def interior(a,ops,s,target=3e-10):
    e=np.full(len(a),(1+s)/2)
    e[0]=1-e[0];steps=0
    # Eliminate e0 to preserve the equality exactly.
    R=np.vstack([a[1:],np.eye(len(a)-1)])
    def barrier(p):return (np.log(p)+np.log1p(-p)).sum()
    for eps in [1e-4,3e-6,1e-7,3e-9,target]:
        for _ in range(45):
            steps+=1
            v,g,H=stepinfo(e,ops)
            g+=eps*(1/e-1/(1-e))
            H+=np.diag(eps*(1/e**2+1/(1-e)**2))
            dx=R@np.linalg.solve(R.T@H@R,R.T@g)
            pred=dx@g
            if pred<max(1e-16,eps*.000001):break
            alpha=1/max(1.,np.max(-dx/e)/.96,np.max(dx/(1-e))/.96)
            now=v+eps*barrier(e)
            for __ in range(35):
                y=e+alpha*dx
                y[0]=a[1:]@y[1:]-s
                if min(y)>0 and max(y)<1 and value(y,ops)[0]+eps*barrier(y)>=now+.025*alpha*pred-3e-16: break
                alpha*=.5
            e=y
    return e,steps
def optimize(mu,task,N,s,compare=False):
    a,ops=problem(mu,task,N)
    eps=2e-9
    old=np.full(N+1,(1+s)/2)
    old[0]=1-old[0]
    simple=value(old,ops)[0]
    maximum=eta/(1+mu)**2 if task=='blank' else eta/(1+2*mu)
    if s==0 or s==1:
        tail=2*nbinom.sf(N-1,3,1/(1+mu))
        return (dict(mu=mu,task=task,cut=N,s=s,simple=simple,achieved=simple,
                     upper=min(maximum,simple+tail),gap=min(maximum-simple,tail),slope='',gain=0.,
                     eq_error=abs(a@old-s),matrix_error='',tail=tail,iterations=0),old)
    scale=np.maximum(np.sqrt(abs(a)),1e-4)
    def target(y):
        v,g,_,_,_=value(np.clip(y/scale,eps,1-eps),ops)
        return -v,-g/scale
    if compare:
        ans=minimize(target,old*scale,jac=True,method='SLSQP',bounds=list(zip(eps*scale,(1-eps)*scale)),
                     constraints=[dict(type='eq',fun=lambda y:(a/scale)@y-s,jac=lambda y:a/scale)],
                     options=dict(ftol=2e-14,maxiter=350))
        e=np.clip(ans.x/scale,eps,1-eps)
        e[0]=a[1:]@e[1:]-s
        steps=ans.nit
    else:
        e,steps=interior(a,ops,s)
    assert min(e)>0 and max(e)<1 and abs(a@e-s)<1e-11
    v,g,b,err,p=value(e,ops,True)
    assert max(err,abs(v-p),abs(v-b-g@e))<1e-8
    raw,slope=plane(mu,g,b,a,s)
    tail=2*nbinom.sf(N-1,3,1/(1+mu))
    cap=min(raw+tail,maximum)
    assert min(cap-v,v-simple)>-1e-9
    return (dict(mu=mu,task=task,cut=N,s=s,simple=simple,achieved=v,upper=cap,gap=cap-v,
            slope=slope,gain=v-simple,eq_error=abs(a@e-s),matrix_error=err,tail=tail,iterations=steps),e)
rows=[];pol=[];checks=[]
for mu,N in [(.25,17),(.60,27)]:
    for task in ['phase','blank']:
        for s in [0.,.10,.25,.50,.75,.90,.99,1.]:
            r,e=optimize(mu,task,N,s)
            rows.append(r)
            print(mu,task,s,r['gain'],r['gap'],r['iterations'],e[:4],flush=True)
            for j,v in enumerate(e):
                pol.append(dict(mu=mu,task=task,s=s,n=j,tail=int(j==N),early_yes=v))
        for K in [7,12,N+4]:
            r,_=optimize(mu,task,K,.5)
            checks.append(r)
failed=[]
for mu,s in [(.25,.10),(.25,.50),(.60,.25),(.60,.50),(.60,.75)]:
    old,_=optimize(mu,'phase',17 if mu==.25 else 27,s,True)
    failed.append(old)
save(name+'-first',failed)
assert max(v['gap'] for v in rows)<1e-5
# Broken comparison: use the complete wave test at both times, retaining
# its one bit with probability s/2 at the earlier time. Requires access to B.
assert all(r['upper']<eta/(1+r['mu'])**2 for r in rows if r['task']=='blank' and r['s']==.5)
save(name+'-data',rows);save(name+'-policy',pol);save(name+'-checks',checks)
fig,(a,b)=figure(name,'Optimizing an early report on the same pulse',(10.8,4.05))
for task,label,col in [('phase','Later phase',blue),('blank','Later light',orange)]:
    data=[r for r in rows if r['mu']==.25 and r['task']==task]
    x=[r['s'] for r in data]
    a.plot(x,[r['achieved'] for r in data],'o-',ms=4,color=col,label=label)
    a.plot(x,[r['simple'] for r in data],'--',color=col)
    pts=[r for r in pol if r['task']==task and r['mu']==.25 and r['s']==.5 and r['n']<=6]
    b.plot(range(7),[r['early_yes'] for r in pts],'o-',ms=5,color=col,label=label)
a.set(xlabel='Fraction of maximum early contrast',title='Simple probe dashed, optimized solid',ylabel='Late alarm contrast')
b.plot(range(7),[.25]+[.75]*6,'k--',lw=1,label='Simple probe')
b.set(xlabel='Photons in the early mode',title='Half of maximum early contrast',ylabel='Probability of the early yes answer',ylim=(-.02,1.04))
for ax in (a,b):ax.legend(fontsize=8)
finish(fig,name)
