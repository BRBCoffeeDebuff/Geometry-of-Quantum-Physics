"""Adjacent power settings for arbitrary local response probabilities. All gates counted."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import beta,binom
name='nextsplit'
t=1/3;rho=t/(1-t)
k=4;edges=[(i,i) for i in range(k)]+[(i,i+1) for i in range(k-1)]
whole=edges+[(i,j) for i in range(k) for j in range(i+2,k)]
def design(k,h):
    waste=np.maximum(0,np.arange(k)-1)
    g=(1-h*(k+waste.sum()))/(k+1)
    x=g+np.r_[0,np.cumsum(h*(1+waste[:-1])+g)]
    return x/(1-h)
def raw(a,b,w,E=whole):
    return np.array([[w@((1-a[i])*(1-b[j])),w@(a[i]*(1-b[j])),
                     w@((1-a[i])*b[j]),w@(a[i]*b[j])] for i,j in E])
def benchmark(p,eta):
    def F(x):return .999*(1-x)+.001*(1-x)**2
    l=[]
    for i,j in whole:
        x=eta*p[i];y=eta*(1-p[j])
        d=.9999**2*F(x+y)
        s=.9999*F(y)-d
        u=.9999*F(x)-d
        l.append([d,s,u,1-d-s-u])
    return np.array(l)
def bands(sl,su,d,c,allpairs=False):
    right=su+d+c[:k]/t
    if allpairs:
        for z,(i,j) in enumerate(whole[k:],k):
            right[j]+=c[z]/t
    else:
        right[1:]+=np.cumsum(c[k:2*k-1])/t
        right[2:]+=np.cumsum(d[1:-1])
    return sl-rho*d,right
def gap(L,U):return min(np.r_[L[0],L[1:]-U[:-1],1-U[-1]])
def certify(tab,n,bias=.001,forecast=False,allpairs=False):
    d,s,c=tab[:k,0],tab[:k,1],tab[:len(whole) if allpairs else len(edges),3]
    q=.01/(3*k+len(c))
    lo=s
    vals=np.r_[s,d,c]
    if forecast:
        lo=binom.ppf(q,n,np.maximum(0,s-bias))
        vals=binom.ppf(1-q,n,np.minimum(1,vals+bias))
    low=beta.ppf(q,np.maximum(1,lo),n-lo+1)
    low=np.maximum(0,np.where(lo==0,0,low)-bias)
    hi=beta.isf(q,vals+1,np.maximum(n-vals,1))
    hi=np.minimum(1,np.where(vals==n,1,hi)+bias)
    return bands(low,hi[:k],hi[k:2*k],hi[2*k:],allpairs)
def run():
    rng=np.random.default_rng(8617)
    p=design(4,.05)
    n=100000;rows=[];trials=[];extra=[]
    for eta in [.95,1.,.85]:
        P=benchmark(p,eta)
        obs=np.array([rng.multinomial(n,r) for r in P])
        L,U=certify(obs,n)
        if eta==.95:L0,U0=L,U
        for z,(i,j) in enumerate(whole):
            rows.append(dict(eta=eta,i=i+1,j=j+1,Ain=p[i],Bin=1-p[j],dump=p[j]-p[i],planned=z<len(edges),
                  N=n,neither=obs[z,0],Aonly=obs[z,1],Bonly=obs[z,2],both=obs[z,3],
                  exact_double=P[z,3],lower=L[i] if i==j else '',upper=U[i] if i==j else ''))
        trials.append(dict(eta=eta,n=n,measured=gap(L,U),all_diagnostic=gap(*certify(obs,n,allpairs=True)),
                        guaranteed=gap(*certify(P,n,forecast=True))))
        for N in [10000,20000,40000,n,200000,500000]:
            for bias in [.0,.001,.002,.004,.008]:
                extra.append(dict(eta=eta,n=N,bias=bias,guarantee=gap(*certify(P,N,bias,True))))
    save(name+'-data',rows);save(name+'-trials',trials);save(name+'-power',extra)
    # Failure if one adjacent pair is absent. Each subset supports A and its complement B.
    w=np.array([.16,.19,.37,.28])
    T=np.array([[1,0,0,0],[1,1,0,0],[1,0,1,0],[1,1,1,0]])
    a=T*(.95*p/(T@w))[:,None]
    b=(1-T)*(.95*(1-p)/((1-T)@w))[:,None]
    assert max(a.max(),b.max())<1+1.e-10
    tab=raw(a,b,w)
    assert np.allclose(tab[:k,1],.95*p) and np.allclose(tab[:k,2],.95*(1-p))
    assert np.flatnonzero(tab[:,3]>1.e-10).tolist()==[5]
    save(name+'-omit',[dict(i=i+1,j=j+1,neither=r[0],Aonly=r[1],Bonly=r[2],both=r[3])
                for (i,j),r in zip(whole,tab)])
    # One shared continuum. For match at all ten pairs, use a different cut for each marginal.
    v=np.unique(np.r_[0,.95*p,.05+.95*p,1])
    u=(v[:-1]+v[1:])/2
    table=raw((u<.95*p[:,None]).astype(float),(u>.05+.95*p[:,None]).astype(float),np.diff(v))
    assert np.max(table[:,3])<1.e-9
    # Setting leak can fake the table with three labels: one per record, weights depend on the pair.
    for i,j in whole:
        f=np.array([.95*p[i],.95*(1-p[j]),1-.95*(1+p[i]-p[j])])
        assert np.allclose(f,table[whole.index((i,j)),[1,2,0]])
    errors=[]
    for r in [1,2,4,5,10]:
        for style in ['uniform','step','structured']:
            m=1.;g=-1.e3
            for rep in range(600):
                w=rng.dirichlet(np.ones(r)*.8)
                a,b=rng.uniform(size=(2,k,r))
                if style=='step':
                    a=np.round(a*3)/3;b=np.round(b*3)/3
                if style=='structured':
                    a=(a>.5)*1.;b=1-a
                v=raw(a,b,w)
                W=np.maximum.accumulate(a>t,axis=0)@w
                for allpairs in [False,True]:
                    L,U=bands(v[:k,1],v[:k,1],v[:k,0],v[:,3],allpairs)
                    m=min(m,min(W-L),min(U-W))
                    g=max(g,gap(L,U))
            assert m>=-1.e-9 and (r>k or g<1.e-9)
            errors.append(dict(labels=r,style=style,N=600,min_slack=m,max_gap=g))
    save(name+'-audit',errors)
    fig,(l,r)=figure(name,'Checking for hidden reversals with three extra splits',(10.7,4.1))
    for z,(i,j) in enumerate(whole):
        l.plot(p[i],1-p[j],'o',color=blue if i==j else (orange if z<len(edges) else gray),
             ms=9 if z<len(edges) else 5,label={0:'Full split',4:'Add these',7:'Unneeded'}.get(z))
    l.plot([0,1],[1,0],ls=':',color=blue,zorder=-1)
    l.set(title='The rest goes to an unused port',xlabel='Input fraction at A',ylabel='Input fraction at B',xlim=(0,1),ylim=(0,1))
    l.legend(fontsize=9)
    for j in range(k):
        r.plot([L0[j],U0[j]],[j,j],'o-',lw=3,color=green)
    r.set(yticks=range(k),yticklabels=[f'{v:.2%}' for v in p],title='Four separated ranges after errors',
          xlabel='Mass of labels used up to this setting',ylabel='Full split sent to A',xlim=(0,1),ylim=(-.4,k-.6))
    finish(fig,name)
if __name__=='__main__':run()
