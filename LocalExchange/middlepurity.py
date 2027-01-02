"""Visible purity tradeoff with pure global paths. One universal pulse speed."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import differential_evolution
from scipy.linalg import expm

name='middlepurity'
rng=np.random.default_rng(75014)
pi=np.pi
s2=np.sqrt(2)
P=np.array([[[0.,1.],[1.,0.]],[[0.,-1j],[1j,0.]],[[1.,0.],[0.,-1.]]])
X,Y,Z,H=np.eye(4)
M=(X+Y)/s2
a=.30
g=np.arcsin(a)
k=np.cos(g)
coef=np.array([1.,-s2*k,1.])
times=[pi/4,g/2,g/2,pi/4]


def family(q,sign):
    B=sign*np.sqrt(1-q)*M+np.sqrt(q)*H
    def beside(x):
        residual=x-(x@B)*B
        return k*B+a*residual/np.linalg.norm(residual)
    return np.array([Z,beside(X),B,beside(Y),-Z])


def density(x):
    return (np.eye(2)+np.einsum('i,ijk->jk',x[:3],P))/2


def root(r):
    eig,v=np.linalg.eigh(r)
    return (v*np.sqrt(np.maximum(0.,eig)))@v.conj().T


def explicit(q,sign):
    lifted=family(q,sign)
    assert np.min(lifted[:,3])>=-1.e-12
    start=root(density(lifted[0]))
    states=[start]
    err=0.
    for t,r in zip(times,lifted[1:]):
        W=root(density(r))
        D=states[-1].conj().T@W
        l,s,rh=np.linalg.svd(D)
        V=W@rh.conj().T@l.conj().T
        err=max(err,abs(np.cos(t)-s.sum()))
        states.append(V)
    state=start.ravel()
    read=[]
    for t,B in zip(times,states[1:]):
        goal=B.ravel()
        v=goal-state*np.vdot(state,goal)
        v/=np.linalg.norm(v)
        G=1j*(np.outer(v,state.conj())-np.outer(state,v.conj()))
        state=expm(-1j*t*G)@state
        err=max(err,np.linalg.norm(state-goal),max(abs(np.linalg.eigvalsh(G)-[-1.,0.,0.,1.])))
        W=state.reshape(2,2)
        read.append(np.einsum('ij,kji->k',W@W.conj().T,P).real)
    read=np.array(read)
    err=max(err,np.linalg.norm(read-lifted[1:,:3]))
    score=np.dot(coef,[read[0,0],read[1]@M[:3],read[2,1]])
    half=states[2].ravel()
    rho=np.outer(half,half.conj())
    twirl=0*rho
    for U in [np.eye(2),*P]:
        R=np.kron(np.eye(2),U)
        twirl+=R@rho@R.conj().T/4
    err=max(err,np.linalg.norm(twirl-np.kron(density(lifted[2]),np.eye(2)/2)))
    c=4*abs(np.linalg.det(states[2]))**2
    assert abs(c-q)<1.e-7 and err<1.e-7,(q,err,c)
    return score,c,err


def maximize(q):
    # Independent optimization over the direction of B. At fixed B, the best A
    # or C is a spherical cap support. If the polar restriction binds, repeat
    # the calculation on the equator. Never use the claimed tradeoff here.
    def extremum(z):
        polar,az=z
        B=np.r_[np.sqrt(1-q)*np.array([np.sin(polar)*np.cos(az),
             np.sin(polar)*np.sin(az),np.cos(polar)]),np.sqrt(q)]
        val=-k*(B[0]+B[1])
        for j,sign in [(0,1),(1,-1)]:
            if B[j]>=k:
                val+=1
                continue
            r=k*B+a*(np.eye(4)[j]-B[j]*B)/np.sqrt(1-B[j]**2)
            if r[2]*sign>=-1.e-12:
                val+=r[j]
                continue
            size=np.sqrt(1-B[2]**2)
            if size<k:
                return 4.
            ratio=B[j]/size
            val+=ratio*k/size+np.sqrt((1-ratio**2)*max(0.,1-k*k/size**2))
        return -val
    opt=differential_evolution(extremum,[(0,pi),(-pi,pi)],seed=rng,tol=2.e-10,
                               popsize=12,maxiter=180,polish=True)
    return -opt.fun,opt.success


data=[]
for q in [0.,1.e-6,.01,.05,.10,.20,.35,.50,.67,.8,.93,.99,1.]:
    h,c,err=explicit(q,1.)
    j,d,err2=explicit(q,-1.)
    optimum,ok=maximize(q)
    limit=s2*a*np.sqrt(1+q)
    assert abs(h-limit)<1.e-8 and abs(j-limit)<1.e-8
    assert abs(optimum-limit)<1.e-5
    data.append(dict(q=q,purity=1-q/2,limit=limit,forward=h,reflected=j,
                     squared_concurrence=c,error=max(err,err2),search=optimum,success=int(ok)))
save(name+'-data',data)
random=[]
for i in range(80):
    # Mixtures of arbitrary conditional mixing strengths.
    q=rng.uniform(size=5)
    p=rng.dirichlet(np.ones(5))
    vals=np.array([explicit(t,1.)[0] for t in q])
    S=p@vals
    lower=max(0.,S*S/(2*a*a)-1)
    assert lower<=p@q+1.e-9
    random.append(dict(run=i,L=p@q,mean_purity=1-p@q/2,score=S,inferred_min=lower))
save(name+'-mixtures',random)

# Compare one pure global realization and a randomized partner basis.
twirls=[]
for q in [0.,.25,.5,.75,1.]:
    A=family(q,1.)[2]
    psi=root(density(A)).ravel()
    pure=np.outer(psi,psi.conj())
    mixed=np.kron(density(A),np.eye(2)/2)
    for label,rho in [('coherent',pure),('averaged',mixed)]:
        pt=rho.reshape(2,2,2,2).transpose(0,3,2,1).reshape(4,4)
        twirls.append(dict(q=q,preparation=label,minimum_pt=np.linalg.eigvalsh(pt)[0],
                           joint_purity=np.trace(rho@rho).real,
                           visible=np.trace(density(A)@density(A)).real))
save(name+'-twirl',twirls)
n=65536
eta=.003
ap,kp=np.sin(g+.005),np.cos(g+.005)
bias=.006*sum(abs(coef))
sampling=np.sqrt(2*(coef@coef)*np.log(1000)/n)
remainder=2*eta+s2*abs(k-kp)
cut=s2*ap*np.sqrt(1.5)+remainder+bias+sampling
tests=[]
for label,q,b in [('boundary',.5,0.),('boundary adverse',.5,.003),('fully mixed',1.,0.),
                  ('full adverse',1.,-.003),('partial',.75,0.)]:
    # Alternate the two signs randomly to keep the mean central reading zero.
    x=a*np.sqrt((1+q)/2)
    prob=.5+np.array([x,0.,x])/2+b*np.sign(coef)
    scores=(2*rng.binomial(n,prob,size=(20000,3))/n-1)@coef
    low=np.maximum(0.,np.maximum(scores-remainder-bias-sampling,0.)**2/(2*ap*ap)-1)
    tests.append(dict(law=label,n=n,mean=scores.mean(),cut=cut,mean_lower=low.mean(),
                      reject=(scores>cut).sum(),repeats=len(scores)))
save(name+'-trials',tests)
loss=[]
x=a*np.sqrt(.75)
p=(1+x)/2
for retained in [1.,.9,.75,.5]:
    counts=rng.multinomial(n,[p,(1-p)*retained,(1-p)*(1-retained)],(20000,2))
    center=2*rng.binomial(n,.5,size=20000)/n-1
    raw=(2*counts[:,:,0]/n-1).sum(axis=1)+coef[1]*center
    broken=(2*counts[:,:,0]/counts[:,:,:2].sum(axis=2)-1).sum(axis=1)+coef[1]*center
    loss.append(dict(outer_keep=retained,all_score=raw.mean(),selected_score=broken.mean(),
                     rejects=(raw>cut).sum(),false_selected=(broken>cut).sum(),repeats=len(raw)))
save(name+'-loss',loss)
fig,(l,r)=figure(name,'A three-reading score limits how pure the middle signal can be',(11.6,4.2))
pur=np.linspace(.5,1,200)
l.plot(pur,s2*a*np.sqrt(3-2*pur),color=blue,lw=2.4,label='Sharp maximum')
l.scatter([row['purity'] for row in data],[row['search'] for row in data],
          color='white',edgecolor=green,zorder=5,label='Direct search')
l.axvline(.75,color=gray,ls=':')
l.axhline(cut,color=orange,ls='--',label='Rejection threshold for 0.75')
l.set(xlabel='Mean conditional purity',ylabel='Three-reading score',xlim=(.485,1.015),
      ylim=(.397,.625),title='Same speed budget throughout')
l.legend(fontsize=8,loc='lower left')
for j,(label,col) in enumerate([('Coherent pair',blue),('Random partner basis',orange)]):
    shift=.055*(2*j-1)
    r.bar(np.arange(3)+shift,[.60,.5,(1.,.25)[j]],width=.11,label=label,color=col)
r.set_xticks(np.arange(3),['Score','Visible purity','Joint purity'])
r.set(title='Identical visible data, different joint states',ylim=(0,1.17))
r.legend(fontsize=8,loc='upper left')
finish(fig,name)
