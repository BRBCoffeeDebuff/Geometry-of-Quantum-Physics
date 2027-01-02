"""Uniform subsets, unknown tag weights, and the finite grid seen by the threshold."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import linprog
name='masksteer'
seed=88302
def statecheck(d):
    # Alice acts on the first factor. Trace out her outcome after full ray contractions.
    j=np.arange(d)
    F=np.exp(2j*np.pi*np.outer(j,j)/d)/np.sqrt(d)
    pair=np.eye(d)/np.sqrt(d)
    rho=[]
    for basis in [np.eye(d),F]:
        terms=basis.conj().T@pair
        rho.append(terms.T@terms.conj())
    return abs(rho[0]-rho[1]).max()
def masks(d,k):
    j=np.arange(d)
    return ((j[:,None]-j)%d<k).astype(float)
def extremes(d,t):
    # Unknown nonnegative masses P(j,tag) and P(bin,tag) with arbitrary correlation.
    # The last mask fixes the tag marginal. Use just the averaged constraints.
    N=4*d;A=[np.r_[np.ones(2*d),np.zeros(2*d)]];b=[1.]
    for c in range(2):
        for k in range(1,d+1):
            row=np.zeros(N);row[c*d:(c+1)*d]=masks(d,k).mean(0)
            row[2*d+c*d:2*d+c*d+k]=-1.
            A.append(row);b.append(0.)
    row=np.zeros(N);row[2*d:2*d+t]=1;row[:d]=-t/d
    return max(-linprog(s*row,A_eq=A,b_eq=b,bounds=(0,None)).fun for s in (-1,1))
def cdf(z,w,x):
    return (x[:,None]>z)@w
def integrated(z,w):
    t=np.unique(np.r_[0,z,1])
    u=cdf(z,w,(t[1:]+t[:-1])/2)
    def H(a):return a*abs(a)/2
    return np.sum(H(t[1:]-u)-H(t[:-1]-u))
def study():
    rng=np.random.default_rng(seed)
    rows=[];steps=[];check=[]
    for d in [2,3,4,7,10,17,32]:
        j=np.arange(d)
        a=statecheck(d);assert a<1.e-11
        P=rng.dirichlet(.15*np.ones(2*d)).reshape(2,d)
        for k in sorted(set([1,d//2,round(.7*d),d-1])):
            M=masks(d,k);p=k/d
            y=M@P.T
            bias=np.max(abs(y.mean(0)-p*P.sum(1)))
            lp=extremes(d,k)
            assert lp<1e-8 and bias<1e-11
            # Broken control allows a different threshold law for every mask.
            maskleak=np.max(abs(y.sum(1)-p))
            rows.append(dict(d=d,k=k,quantum=a,p=p,balanced_error=bias,LP=lp,
                             unknown_weight_mask_leak=maskleak))
        for law in ['left','middle','biased','within_cell']:
            x=np.arange(d+1)/d
            if law=='within_cell':
                # Binary side record reveals which half of the cell contains a continuous U.
                # Joint marginal uniform, each cut between cell edges can expose the tag.
                y=(np.arange(d*128)+.5)/(d*128)
                f=np.floor(y*d)/d
                val=(np.minimum(2*(y-f),1/d)+f-y)
                steps.append(dict(d=d,law=law,error_at_nodes=0.,W=abs(val).mean(),bound=.5/d,
                                  irrational=abs(min(2*((np.sqrt(2)/3*d)%1),1)-((np.sqrt(2)/3*d)%1))/d))
                continue
            z=(j+(.5 if law=='middle' else 0))/d
            w=np.ones(d)/d if law!='biased' else rng.dirichlet(.8*np.ones(d))
            delta=abs(cdf(z,w,x)-x)
            W=integrated(z,w)
            bound=(.5+delta[1:-1].sum())/d
            assert W<=bound+1e-11
            if law=='left':assert abs(W-bound)<1.e-11
            t=np.sqrt(2)/3
            steps.append(dict(d=d,law=law,error_at_nodes=delta.max(),W=W,bound=bound,
                              irrational=abs(w[z<t].sum()-t)))
    for d,k,r in [(2,1,1.),(3,1,.4),(10,7,.10),(10,7,0.)]:
        N=500000;p=k/d
        # Z tags biased and correlated with the earlier record, but independent of the mask.
        U=rng.random(N)
        tag=np.where(rng.random(N)<r,U,rng.random(N))<p
        J=(rng.random(N)**3*d).astype(int)
        J[tag]=0
        m=rng.integers(0,d,N)
        y=(J-m)%d<k
        z=U<p
        gaps=(y!=tag).astype(float)-(z!=tag).astype(float)
        se=gaps.std(ddof=1)/np.sqrt(N)
        goal=2*r*p*(1-p)
        assert abs(gaps.mean()-goal)<6*se+1.e-7
        check.append(dict(d=d,k=k,r=r,n=N,first_Z=y.mean(),first_F=z.mean(),gap=goal,MC=gaps.mean(),se=se))
    save(name+'-data',rows);save(name+'-resolution',steps);save(name+'-trials',check)
    return steps
def chart(steps):
    fig,(a,b)=figure(name,'An independent record at every tested cut can still reveal finer detail',(11.4,4.0))
    x=np.linspace(0,1,1201);d=4
    left=np.floor(x*d)/d
    a.plot(x,x,color=gray,ls='--',label='uniform threshold')
    a.plot(x,left+np.minimum(2*(x-left),1/d),color=blue,label='tag reports early half')
    a.plot(x,left+np.maximum(2*(x-left)-1/d,0),color=orange,label='tag reports late half')
    a.scatter(np.arange(d+1)/d,np.arange(d+1)/d,color=green,label='tested cuts',zorder=4)
    a.set(xlabel='Gain',ylabel='First-answer probability given the tag',title='Four equal cells')
    a.legend(fontsize=8)
    for law,label,c in [('left','atoms at left edges',blue),('within_cell','tag within cell',orange)]:
        vals=[r for r in steps if r['law']==law]
        b.loglog([v['d'] for v in vals],[v['W'] for v in vals],'-o',color=c,label=label)
    b.set(xlabel='Number of cells',ylabel='Integrated absolute error',title='Unseen area shrinks with cell width')
    for ax in [a,b]:ax.grid(alpha=.17)
    b.legend(fontsize=8)
    finish(fig,name)
if __name__=='__main__':chart(study())
