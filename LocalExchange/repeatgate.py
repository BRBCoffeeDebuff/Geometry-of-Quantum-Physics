"""Full click patterns in two distinct gated launches. No postselection."""
from common import np,save,figure,finish,blue,green,gray,orange
from sharingpair import pulse,simplex
name='repeatgate'
X=simplex(3,8,8415)
p=np.array([.60,.30,.10])
q=pulse(X,p,512,2,.625)
qc=pulse(X,p,512,2,1.25)
assert max(abs(q.sum(axis=1)-1))<1e-9
q=q/q.sum(axis=1)[:,None]
qc=qc/qc.sum(axis=1)[:,None]
save(name+'-settings',[dict(index=i,x1=x[0],x2=x[1],x3=x[2],center=v[0],q1=v[1],q2=v[2],q3=v[3],
    mesh=max(abs(v-qc[i]))) for i,(x,v) in enumerate(zip(X,q))])
masks=np.arange(16)
bits=((masks[:,None]>>np.arange(4))&1)
eta=np.array([.78,.75,.70,.80])
dark=np.array([1,2,1,3])*1e-4
source=np.array([.06,.93,.01])
def law(out,eta,dark,P):
    # inclusion-exclusion from probability of joint silence
    miss=1-(out*eta)@bits.T
    quiet=(P[0]+P[1]*miss+P[2]*miss**2)*np.prod((1-dark)**bits,axis=1)
    pm=np.zeros_like(quiet)
    for a in masks:
        for b in masks:
            if a&b==b:
                pm[:,a]+=(-1)**b.bit_count()*quiet[:,(15-a)|b]
    assert abs(pm.sum(axis=1)-1).max()<1e-10 and pm.min()>-1e-12
    return pm
def joint(L,mode):
    avg=L.mean(axis=0)
    F=np.outer(avg,avg)
    C=L.T@L/len(L)
    if mode=='memory':
        # A 50% replay of the entire FIRST electronic record.
        C=.5*F+.5*np.diag(avg)
    if mode=='redraw': C=F.copy()
    if mode=='dead':
        def mute(M):
            r=np.zeros_like(M)
            for i in masks:
                for j in masks: r[i,j&~i]+=M[i,j]
            return r
        C,F=mute(C),mute(F)
    return C,F
def direct(n,reuse):
    r=np.random.default_rng(8416+int(reuse))
    idx=r.integers(len(q),size=n)
    def shot(i):
        N=r.choice(3,size=n,p=source)
        hit=r.random((n,4))<dark
        for j in range(2):
            port=(r.random((n,1))>q[i].cumsum(axis=1)).sum(axis=1)
            ok=(j<N)&(r.random(n)<eta[port])
            hit[np.where(ok)[0],port[ok]]=True
        return hit@(1<<np.arange(4))
    a=shot(idx)
    b=shot(idx if reuse else r.integers(len(q),size=n))
    return np.bincount(a*16+b,minlength=256).reshape(16,16)
results=[]
single=[]
pairs=[]
for mode in ('base','ideal','coarse','zero','redraw','dead','memory'):
    P0,E,D=source,eta,dark
    if mode=='ideal': P0,E,D=np.array([0.,1.,0.]),np.ones(4),np.zeros(4)
    if mode=='zero': P0=np.array([1.,0.,0.])
    L=law(qc if mode=='coarse' else q,E,D,P0)
    C,F=joint(L,mode)
    avg=L.mean(axis=0)
    gap=C.trace()-F.trace()
    if mode in ('base','ideal','coarse','zero'):
        assert abs(gap-((L-avg)**2).sum(axis=1).mean())<1e-10
    first=C.sum(axis=1)
    second=C.sum(axis=0)
    count=bits.sum(axis=1)
    ports=np.isin(masks,[2,4,8])
    diff=ports[:,None]&ports[None,:]&~np.eye(16,dtype=bool)
    results.append(dict(mode=mode,first_empty=first[0],first_one=sum(first[count==1]),
        first_multi=sum(first[count>1]),second_empty=second[0],second_one=sum(second[count==1]),
        second_multi=sum(second[count>1]),same_C=C.trace(),same_F=F.trace(),delta=gap,
        distinct_C=C[diff].sum(),distinct_F=F[diff].sum(),total_C=C.sum(),total_F=F.sum()))
    for i in masks:
        single.append(dict(mode=mode,mask=i,word=format(i,'04b'),first=first[i],second=second[i],
                           second_fresh=F[:,i].sum(),clicks=count[i]))
    if mode=='base':
        for use,A in ((True,C),(False,F)):
            N=200000
            z=direct(N,use)
            # track every pair. For rare bins, give exact simultaneous binomial diagnostic too.
            from scipy.stats import binom
            for i in masks:
                for j in masks:
                    h=z[i,j]
                    v=A[i,j]
                    score=(h-N*v)/np.sqrt(N*v*(1-v)) if v>0 else 0.
                    pv=min(1.,2*min(binom.cdf(h,N,v),binom.sf(h-1,N,v)))
                    pairs.append(dict(shared=int(use),first=i,second=j,theory=v,events=h,trials=N,
                                    z=score,beyond6=int(abs(score)>6),binomial=pv))
        target=gap
        assert abs((C-F).sum(axis=0)).max()<1e-12
        A0=C[:,:].copy()
        A1=F[:,:].copy()
save(name+'-data',results)
save(name+'-masks',single)
save(name+'-pairs',pairs)
trials=[]
for N in [128,256,512,1024,4096]:
    tol=np.sqrt(np.log(40)/N)+.02
    trials.append(dict(blocks=N,pulses=4*N,halfwidth=tol,lower=target-tol,upper=target+tol,
                       excludes_zero=int(tol<target),disjoint=int(2*tol<target)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Did the second launch use the same setting?',(10.55,4.05))
keys=[0,1,2,4,8]
def compact(A):
    K=np.array([masks==i for i in keys]+[count>1]).astype(float)
    R=K@A@K.T
    assert abs(R.sum()-1)<1e-10
    return R
labels=['None','Center','1','2','3','Many']
for ax,A,title in [(a,A0,'Repeated setting'),(b,A1,'Fresh setting')]:
    r=compact(A)
    im=ax.imshow(r,vmin=0,vmax=.34,cmap='Blues')
    ax.set_xticks(range(6),labels)
    ax.set_yticks(range(6),labels)
    ax.tick_params(labelsize=8)
    for i,j in zip(*np.where(r>=.001)):
        ax.text(j,i,f'{100*r[i,j]:.1f}',ha='center',va='center',fontsize=8.7,
            color='white' if r[i,j]>.18 else gray)
    ax.set(title=title,xlabel='Second record',ylabel='First record')
fig.colorbar(im,ax=[a,b],shrink=.77,label='Probability (numbers in %)')
finish(fig,name)
print(results[0],max(abs(z['z']) for z in pairs),min(z['binomial'] for z in pairs))
