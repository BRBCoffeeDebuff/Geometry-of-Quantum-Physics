"""Purity, repeatability, and the information hiding in the returned pulse."""
from common import np,save,figure,finish,blue,orange,green,gray
name = 'passedwave'
rng = np.random.default_rng(88308)


def gauss(n,m):
    return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))


def pure(states):
    return np.einsum('ai,aj->aij',states,states.conj())


def swap(rho):
    n = len(rho)
    S = np.eye(n*n).reshape(n,n,n,n).transpose(1,0,2,3).reshape(n*n,n*n)
    return np.trace(S@np.kron(rho,rho)).real


def check(p,states,E,x,y,r):
    likelihood = np.einsum('xij,yji->xy',states,E).real
    assert abs(likelihood.sum(axis=1)-1).max() < 1e-12
    accepted = abs(x[:,None]-y[None,:])<=r
    joint = p[:,None]*np.maximum(0,likelihood)
    far = abs(x[:,None]-x[None,:])>2*r
    spread = p@far@p
    error = joint[~accepted].sum()
    # Bound from the full table and its attaining states in the space of answers.
    a = np.sqrt(joint)
    cap = np.sum((a@a.T)**2)
    replacement = pure(np.sqrt(np.maximum(0,likelihood)))
    assert abs(swap(np.einsum('x,xij->ij',p,replacement))-cap)<1e-10
    assert abs(joint-p[:,None]*np.diagonal(replacement,axis1=1,axis2=2).real).max()<1e-11
    rho = np.einsum('x,xij->ij',p,states)
    P = swap(rho)
    assert abs(P-np.sum(abs(rho)**2))<1e-10
    assert P <= cap+1e-10
    u = np.linalg.norm((a@a.T)*far)
    bound = sum(np.linalg.norm(np.outer(z,z)*far) for z in a.T)
    assert u<=bound+1e-10 and bound**2 <= error*(2-error)+1e-10
    assert spread <= 1-P+error*(2-error)+1e-10
    return dict(radius=r,error=error,purity=P,table_cap=cap,far_pairs=spread,
                table_far=u*u,posterior_cap=bound**2,error_cost=error*(2-error),
                scalar_ceiling=min(1,1-P+error*(2-error)))


data = []
for i in range(600):
    m = 3+i%5
    d = 2+i%3
    p = rng.dirichlet(np.ones(m))
    x = np.arange(m,dtype=float)
    y = np.r_[x,np.inf]
    A = np.stack([gauss(d,1+i%4) for j in range(m)])
    states = A@A.conj().transpose(0,2,1)
    states /= np.trace(states,axis1=1,axis2=2)[:,None,None]
    V = np.linalg.qr(gauss(m+1,d))[0]
    data.append(dict(test=i,dim=d,**check(p,states,pure(V.conj()),x,y,(i//5)%3*.5)))
save(name+'-data',data)
tests = []
def add(label,p,s,x,y,r):
    tests.append(dict(case=label,**check(np.array(p),pure(np.array(s)),pure(np.eye(len(y))),
                                      np.array(x),np.array(y),r)))
for z in [0,.005,.02,.10,.25,.50]:
    c,d = np.sqrt(1-z),np.sqrt(z)
    add('binary '+str(z),[.7,.3],[[c,d],[d,c]],[1,2],[1,2],0)
add('exactly 2r',[.5,.5],[[1],[1]],[1,2],[1.5],.5)
add('overlap chain',[.2,.6,.2],[[1,0],[2**-.5,2**-.5],[0,1]],[1,2,3],[1.5,2.5],.5)
add('repeated input with missing second',[1],[[np.sqrt(.96),.2]],[1],[1,np.inf],0)
add('always absent',[1],[[1]],[1],[np.inf],0)
add('near saturator',[.9]+[.001]*100,[[1]]*101,np.arange(101)+1,[1],0)
save(name+'-trials',tests)
# Two counterexamples. The logs agree but the tested optical system is incomplete
# or its two-copy preparation has a common random sign/label.
corr = np.diag([.7,0,0,.3])
S = np.eye(4)[[0,2,1,3]]
bad = []
for label,obs,truth in [('separate copies',swap(np.diag([.7,.3])),.58),
                        ('paired labels',np.trace(S@corr),.58),
                        ('electrical bypass',swap(np.diag([1,0])),1.)]:
    bad.append(dict(test=label,error=0,first_pair_spread=.42,swap=obs,
                    single_marginal_purity=truth,apparent_violation=.42-1+obs))
assert abs(bad[0]['apparent_violation'])<1e-12 and min(row['apparent_violation'] for row in bad[1:])>.4
save(name+'-broken',bad)
fig,(a,b)=figure(name,'What two readings reveal about the returned wave',(10.4,3.9))
grid=np.linspace(0,.25,181)
a.fill_between(grid,0,np.minimum(1,.58+grid*(2-grid)),color='#e4eef5')
a.plot(grid,np.minimum(1,.58+2*grid),label='Discrete bound',color=gray,ls='--')
a.plot(grid,np.minimum(1,.58+grid*(2-grid)),label='Tolerance bound',color=blue,lw=2)
a.plot(grid,.58+1.68*grid*(1-grid),label='Full table, symmetric errors',color=orange,lw=2)
a.set(xlabel='Repeat error probability',ylabel='Purity ceiling for a 70/30 pair',ylim=(.50,1.045))
a.legend(loc='lower right',fontsize=8.5)
b.barh(['Independent','Shared label','Side channel'],[v['swap'] for v in bad],color=[blue,orange,orange],
       height=.48)
b.axvline(.58,color=gray,ls='--')
b.set(xlim=(0,1.07),xlabel='Apparent overlap at zero repeat error',xticks=[0,.2,.4,.58,.8,1])
b.invert_yaxis()
finish(fig,name)
