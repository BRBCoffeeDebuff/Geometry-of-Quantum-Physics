"""66E. Stochastic contacts reconstructed from their joint equilibrium flows."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import brentq,minimize
from scipy.special import rel_entr
from itertools import product,permutations
rng=np.random.default_rng(66005)
orders=list(permutations(range(3),2))
scores=np.log([.96,1.08,1.02**2/1.08])


def goal(c):
    f,s=c/2,c/2-c*c/8
    return np.array([f,s,1-f-s])


def slopes(c):
    f,s,b=goal(c)
    x=brentq(lambda u:f/u-2*b/(3-u)-2*(s-b)/(3-2*u),.54,1.,xtol=1.e-14)
    return np.array([x,(3-x)/2,3-2*x])


def primal(c):
    # Independently vary all four equilibrium pattern frequencies (0 to 3)
    # and the actual weight given to a fair choice on the second contact.
    f,s,b=goal(c)
    def cost(v):
        a0,a1,a2,a3,h=v
        return sum(rel_entr([f,b-h/2,h,s-h/2],
                            [(a1+2*a2+3*a3)/3,a0,2*a1/3,a2/3]))
    fit=minimize(cost,[.05,.50,.40,.05,b],method='SLSQP',
                 bounds=[(1.e-11,1)]*4+[(0,2*b)],
                 constraints={'type':'eq','fun':lambda v:sum(v[:4])-1},
                 options={'maxiter':700,'ftol':1.e-13})
    return fit.fun,fit.success


def engineer(c,six):
    f,s,b=goal(c)
    if six:
        actual=np.array([f,2*b,s-b])
        weights=actual/slopes(c)
    else:
        actual=np.array([f,s,b])
        weights=actual/np.array([1.5*(1-s),3*s,1.5*(1-s)])
    assert abs(sum(weights)-1)<1.e-10
    a=3*weights[0]-1
    assert 0<a<1 and weights[0]<=.5
    # Uniform within each of the single and double activation groups.
    patterns=np.array([v for v in product(range(2),repeat=3) if 0<sum(v)<3])
    masses=np.where(patterns.sum(axis=1)==1,1-a,a)/3
    h=np.repeat(patterns,3,axis=0)
    roles=np.tile(np.arange(3),len(patterns))
    mu=np.kron(masses,weights)
    w=np.kron(masses,actual)
    n=len(mu)
    pi=np.r_[mu,.5,.5,.5]
    pi/=sum(pi)
    R,K=[],[]
    for i in range(3):
        # Build the reversed contact as an explicit stochastic matrix.
        A=np.eye(n+3)
        A[:n]=0
        A[n+i]=0
        A[np.where(roles==0)[0],n+i]=1
        for r in (1,2):
            target=(h[:,i]==0)&((h.sum(axis=1)==r) if six else (h[:,(i+1)%3]==2-r))
            assert abs(mu@target-weights[r])<1.e-10
            A[np.where(roles==r)[0],:n]=mu*target/weights[r]
        A[n+i,:n]=2*mu*h[:,i]
        A[n+i,n+i]=1-2*weights[0]
        B=(A.T*pi)/pi[:,None]
        for P in (A,B):
            assert min(P.flat)>-1.e-12
            assert max(abs(P.sum(axis=1)-1))<1.e-10
            assert max(abs(pi@P-pi))<1.e-10
        assert max(abs(B[:n,n+i]-h[:,i]))<1.e-10
        R.append(A)
        K.append(B)
    def read(q,wrong=False):
        results=[]
        for i,j in orders:
            u=np.r_[q,0.,0.,0.]@(K[i] if wrong else R[i])@K[j]
            results.append([u[n+i],u[n+j],sum(u[:n])])
        return np.array(results)
    eq=read(mu)
    actual=read(w)
    used=np.array([six or j==(i+1)%3 for i,j in orders])
    assert abs(actual[used]-goal(c)).max()<1.e-10
    assert abs(eq[:,1].mean()-1/3)<1.e-10
    cost=sum(rel_entr(w,mu))
    if six:
        x,y,z=slopes(c)
        exact=goal(c)@np.log([x,z,y*y/z])
    else:
        exact=sum(rel_entr([s,1-s],[1/3,2/3]))
    assert abs(cost-exact)<1.e-10
    return cost,eq,actual,read(w,True),weights[0]


rows=[]
for c in np.linspace(.846,.90,28):
    single=engineer(c,False)[0]
    six=engineer(c,True)[0]
    independent,success=primal(c)
    rows.append(dict(activation=c,one_cycle=single,all_orders=six,
                     minimized=independent,residual=independent-six,success=int(success)))
save('tiltedblank-data',rows)
checks=[]
trials=[]
for six in (False,True):
    cost,eq,actual,wrong,f0=engineer(.90,six)
    for name,matrix in [('unbiased',eq),('biased',actual),('wrong reverse',wrong)]:
        for (i,j),(f,s,b) in zip(orders,matrix):
            checks.append(dict(design=6 if six else 3,case=name,i=i+1,j=j+1,first=f,second=s,blank=b,
                               solo_forward=f0,hidden_cost=0 if name=='unbiased' else cost))
        if six or name=='biased':
            law=matrix.mean(axis=0)
            counts=rng.multinomial(2000000,law)
            trials.append(dict(design=6 if six else 3,case=name,expected=law@scores,first=counts[0],
                               second=counts[1],blank=counts[2],observed=counts@scores/2000000))
counts=rng.multinomial(2000000,goal(.9))
trials.append(dict(design=6,case='coherent',expected=goal(.9)@scores,first=counts[0],
                   second=counts[1],blank=counts[2],observed=counts@scores/2000000))
save('tiltedblank-check',checks)
save('tiltedblank-trials',trials)
fig,(a,b)=figure('tiltedblank','Reversing the test raises the cost of a classical imitation')
for k,col,label in [('one_cycle',orange,'Three orders'),('all_orders',blue,'All six orders')]:
    a.plot([r['activation'] for r in rows],[1000*r[k] for r in rows],color=col,label=label)
a.set(xlabel='Target activation',ylabel='Hidden preparation cost (0.001 nats)')
a.legend()
x=np.arange(6)
for design,col,label,shift in [(3,orange,'First imitation',-.17),(6,blue,'Second imitation',.17)]:
    y=[r['second'] for r in checks if r['case']=='biased' and r['design']==design]
    b.bar(x+shift,y,.32,color=col,label=label)
b.axhline(goal(.9)[1],c=green,ls='--',lw=1.4,label='Coherent target')
b.set(xticks=x,xticklabels=[str(i+1)+'→'+str(j+1) for i,j in orders],
      xlabel='Order of commands',ylabel='Chance of the second label',ylim=(.26,.395))
b.legend(fontsize=8,ncol=2,loc='upper right')
finish(fig,'tiltedblank')
