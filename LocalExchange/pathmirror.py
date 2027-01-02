"""92J. Compare full receiver records under a mirrored preparation."""
from common import np,save,figure,finish,blue,green,orange
from scipy.stats import binom
name='pathmirror'
rng=np.random.default_rng(92010)
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1,-1])
P=(I+X)/2

def complex_array(n,m):
    return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))

def run(states,U,weights,E):
    out=sum(w*(A@states@A.conj().T) for A,w in zip(U,weights))
    return np.array([np.trace(B@out).real for B in E])

def case(m,k):
    n=2*m
    B=complex_array(n,1+k%n)
    rho=B@B.conj().T
    rho/=np.trace(rho)
    L=2+k%4
    W=np.linalg.qr(complex_array(n*L,n))[0].reshape(L,n,n)
    E=[w.conj().T@w for w in W]
    U=[np.kron(np.linalg.qr(complex_array(2,2))[0],np.eye(m)) for i in range(1+k%3)]
    w=rng.dirichlet(np.ones(len(U)))
    J=np.kron(Y,np.eye(m))
    rho2=J@rho.T@J
    E2=[J@A.T@J for A in E]
    a=run(rho,U,w,E)
    b=run(rho2,U,w,E2)
    c=run(rho2,U,w,E)
    marginal=np.trace((rho+rho2).reshape(2,m,2,m)/2,axis1=1,axis2=3)
    err=np.max(abs(a-b))
    assert max(abs(a.sum()-1),err,np.max(abs(marginal-I/2)))<1e-10
    return dict(memory=m,index=k,outcomes=L,mix=len(w),max_gap=err,
                marginal_error=np.linalg.norm(marginal-I/2),unpaired_TV=np.abs(a-c).sum()/4)

save(name+'-data',[case(m,k) for m in (1,2,5) for k in range(100)])
E=[P,I-P]
def prob(angle,swap,lam):
    u=np.diag([1,np.exp(1j*angle)])@(X if swap else I)
    def out(r):
        return (1-lam)*(u@r@u.conj().T)+lam*P
    def first(r,A):
        return run(out(r),[I],[1],A)[0]
    direct=first(P,E)
    paired=.5*(direct+first(I-P,E[::-1]))
    fresh=first(I/2,E)
    assert max(abs(direct-(1-lam)*np.cos(angle/2)**2-lam),
               abs(direct-paired-lam/2),abs(fresh-(1+lam)/2))<1e-10
    return dict(angle=angle,exchange=swap,replacement=lam,direct=direct,tagged=paired,
                independent_on_mixture=fresh)

sweep=[prob(t,s,0) for s in (0,1) for t in np.linspace(0,2*np.pi,101)]
reset=[prob(0,s,t) for s in (0,1) for t in np.linspace(0,1,101)]
save(name+'-angles',sweep)
save(name+'-control',reset)
save(name+'-risk',[dict(N=200,boundary=.75,margin=.02,
    low_tail_if_direct=binom.cdf(150,200,.98),high_tail_if_tagged=binom.sf(149,200,.52))])
fig,axes=figure(name,'Where a path exchange fails and a replacement works',(10.3,3.8))
for ax,rows,x,label in zip(axes,[sweep,reset],['angle','replacement'],
                           ['Relative phase (radians)','Replacement probability']):
    rows=rows[:101]
    for key,color,style,title in [('direct',blue,'-','Original'),('tagged',orange,'--','With tag'),
                                  ('independent_on_mixture',green,':','Tag discarded')]:
        ax.plot([r[x] for r in rows],[r[key] for r in rows],style,color=color,lw=2.6,label=title)
    ax.set(xlabel=label,ylabel='Plus frequency',ylim=(-.05,1.08))
axes[0].legend(fontsize=8,loc='lower right')
axes[0].set_title('With or without exchange')
axes[1].set_title('Known plus input replaces the original')
finish(fig,name)
