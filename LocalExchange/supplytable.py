"""65S. Supply histograms, a sharp separable test and a conserving readout."""
from common import np,save,figure,finish,blue,orange,green,gray
from fractions import Fraction as F
from scipy.optimize import brentq,linprog
rng=np.random.default_rng(65019)
pi=np.pi


def table(x):
    return (1+x*np.array([[-1,1],[-1,1],[1,-1],[1,-1]]))/8


def limits(p):
    return np.minimum(np.sqrt(p[1:,0]*p[:-1,1]),np.sqrt(p[1:,1]*p[:-1,0]))


def twirl(rho):
    E=np.add.outer(np.arange(len(rho)//2),[0,1]).ravel()
    return rho*(E[:,None]==E[None,:])


def candidate(p):
    rho=np.diag(p.ravel())
    for j,g in enumerate(limits(p)):
        rho[2*j+1,2*j+2]=rho[2*j+2,2*j+1]=g
    return rho


def cert(x):
    u=brentq(lambda y:1-y*y-x*np.sqrt(1+2*y),0.,1.)
    r=.5*np.sqrt(u*(2+u)/(1+2*u))
    mean=r*(1+u)/u
    dif=.5*np.sqrt(1+2/u)
    z=np.array([r,mean+dif,mean-dif,r])
    D=np.column_stack((z,z[::-1]))
    t=(1-np.sqrt((1-u*u)/(1+2*u)))/2
    w=(1-np.sqrt(1-u*u))/2
    f=np.kron(np.sqrt([w,w,1-w,1-w])/np.sqrt(2),np.sqrt([1-t,t]))
    sep=twirl((np.outer(f,f)+np.outer(f[::-1],f[::-1]))/2)
    assert abs(np.diag(sep).reshape(4,2)-table(x)).max()<1.e-10
    assert abs(2*shift(sep)-(D*table(x)).sum())<1.e-10
    return D,sep,u


def shift(rho):
    return np.diag(rho,1)[1::2].sum().real


def physical(rho):
    # Diagonalize the actual supplied state. Both paths write two bits.
    # Keep the second bit and spent supply inaccessible. Apply one fixed
    # quarter rotation in the energy-1 subspace of the first bit and R.
    d=len(rho)//2
    eig,E=np.linalg.eigh(rho)
    assert eig.min()>-1.e-12 and abs(eig.sum()-1)<1.e-12
    W=(E*np.sqrt(eig.clip(0))).reshape(d,2,2*d)
    amps=np.sqrt([[.625,.175],[.175,.025]])
    markers=np.stack([amps,amps[::-1,::-1]])
    waves=np.zeros((2,2,d+2,2*d,2,2),complex)
    for j,x,y,r in np.ndindex(d,2,2,2):
        rem=j+2-x-y
        assert rem>=0 and rem+y+x+r==j+2+r
        waves[:,y,rem,:,x,r]+=markers[:,x,y,None]*W[j,r]
    a,b=waves.reshape(2,-1,4)
    V=np.eye(4)
    V[1:3,1:3]=[[0,-1],[1,0]]
    pos=np.linalg.norm(a+b@V)**2/4
    neg=np.linalg.norm(a-b@V)**2/4
    assert abs(pos+neg-1)<1.e-10
    assert abs(pos-neg-.3-np.sqrt(.28)*shift(rho))<1.e-10
    return pos-neg


def spectrum(rho):
    m=len(rho)//2
    P=rho.reshape(m,2,m,2).transpose(0,3,2,1).reshape(2*m,2*m)
    return np.linalg.eigvalsh(P)


def search(p,n):
    # Cutting planes from the minimum eigenvector on a grid of product states.
    a=np.linspace(0,pi/2,n)
    sn,cs=np.sin(a),np.cos(a)
    z=np.array([.5,2.,1.,1.])
    constr=[]
    rhs=[]
    for it in range(90):
        base=cs[:,None]**2*z+sn[:,None]**2*z[::-1]
        M=base[:,:,None]*np.eye(4)-(sn*cs)[:,None,None]*(np.eye(4,k=1)+np.eye(4,k=-1))
        val,v=np.linalg.eigh(M)
        if val[:,0].min()>-1.e-8 and it>1:
            break
        f=v[:,:,0]
        G=f*f*cs[:,None]**2+f[:,::-1]**2*sn[:,None]**2
        h=2*cs*sn*(f[:,:-1]*f[:,1:]).sum(axis=1)
        ids=np.argsort(val[:,0])[:8]
        constr.extend(G[ids])
        rhs.extend(h[ids])
        res=linprog(p[:,0],A_ub=-np.array(constr),b_ub=-np.array(rhs),
                    options={'dual_feasibility_tolerance':1.e-10,'primal_feasibility_tolerance':1.e-10})
        assert res.success
        z=res.x
    return 2*p[:,0]@z,val[:,0].min(),it


# Optional implementable rational diagonal. Certify a lower bound on the
# determinant for the full interval, separately from the optimized curve.
r,b,c=F(3,8),F(5,2),F(1,16)
lin=(b-c)**2-(b+c)/r-1
assert b+c>1/(2*r)
assert b*c-(lin*r/2)**2==F(510231,16777216)
assert (r*5+b+4*c)/10==F(37,80)
# Exact isolating interval for the sharp parameter at x=3/5.
def eq(u):
    return (1-u*u)**2-F(9,25)*(1+2*u)
assert eq(F(42754124,10**8))>0>eq(F(42754125,10**8))

rows=[]
for x in np.arange(100)/100:
    p=table(x)
    D,sep,u=cert(x)
    alt=candidate(p)
    assert spectrum(alt).min()>-1.e-12
    upper=(D*p).sum()
    assert upper<=2*shift(alt)+1.e-10
    rows.append(dict(skew=x,u=u,w_outer=D[0,0],w_large=D[1,0],w_small=D[2,0],
                     separable=2*shift(sep),joint_positive=2*shift(alt),marginal=.75,
                     contrast_sep=physical(sep),contrast_alt=physical(alt)))
save('supplytable-data',rows)
mesh=[]
for n in (41,101,501,2001):
    val,least,it=search(table(.6),n)
    mesh.append(dict(grid=n,minimum=val,smallest_eigenvalue=least,iterations=it,
                     analytic=rows[60]['separable'],error=val-rows[60]['separable']))
assert abs(mesh[-1]['error'])<1.e-6
save('supplytable-grid',mesh)
# Three rows at a constant conditional distribution. Twirl a pure product.
f=np.kron(np.sqrt([.25,.5,.25]),np.sqrt([.5,.5]))
rho=twirl(np.outer(f,f))
assert abs(shift(rho)-limits(np.diag(rho).reshape(3,2)).sum())<1.e-10
checks=[]
for j in range(300):
    rho=np.zeros((8,8),complex)
    for m in rng.dirichlet(np.ones(3)):
        v=np.kron(rng.normal(size=4)+1j*rng.normal(size=4),rng.normal(size=2)+1j*rng.normal(size=2))
        rho+=m*np.outer(v,v.conj())/np.vdot(v,v)
    x=rng.uniform(0,.99)
    D,_,_=cert(x)
    p=rho.diagonal().real.reshape(4,2)
    bound=(D*p).sum()
    assert bound>=2*abs(shift(rho))-1.e-10
    checks.append(dict(case=j,skew=x,witness=bound,twice_shift=2*shift(rho),contrast=physical(rho)))
save('supplytable-check',checks)

trials=[]
f=np.array([0.,1.,1.,0.])/np.sqrt(2)
N=200000
for case,rho in [('paired',np.outer(f,f)),('dephased',np.diag(f*f)),('joint product twirl',twirl(np.ones((4,4))/4)),
                 ('overflow',candidate(table(.6)))]:
    score=physical(rho)
    vals=rng.multinomial(N,np.r_[np.diag(rho)[:4],np.diag(rho)[4:].sum()])/N
    obs=2*rng.binomial(N,(1+score)/2)/N-1
    a,b,t=vals[[0,3,4]]+.013
    cap=np.sqrt(a*b)+np.sqrt(b*t)+t/2
    low=(obs-.013-.3)/np.sqrt(.28)
    trials.append(dict(case=case,corner1=vals[0],corner2=vals[3],overflow=vals[4],
                       score=obs,shift_low=low,shift_upper=cap,reject=int(low>cap)))
assert [r['reject'] for r in trials]==[1,0,0,0]
save('supplytable-trials',trials)
fig,(a,b)=figure('supplytable','The joint energy table can expose a correlation missed by either meter')
x=np.array([r['skew'] for r in rows])
for key,col,label in [('marginal',gray,'Supply alone'),('joint_positive',orange,'Positive partial transpose'),
                      ('separable',blue,'Separable maximum')]:
    a.plot(x,[r[key] for r in rows],color=col,lw=2,label=label)
a.axvline(.6,c=gray,lw=1,ls=':')
a.set(xlabel='Skew of the calibrated table',ylabel='Twice the joint coherence',ylim=(0,.93))
a.legend(fontsize=8)
for key,col,label in [('contrast_alt',orange,'Target state'),('contrast_sep',blue,'Best separable state')]:
    b.plot(x,[r[key] for r in rows],color=col,lw=2,label=label)
b.axvline(.6,c=gray,lw=1,ls=':')
b.set(xlabel='Skew of the calibrated table',ylabel='Fixed recovery contrast',ylim=(.29,.56))
b.legend(fontsize=8)
finish(fig,'supplytable')
