"""Forward energy matching, Gibbs path lengths and a wraparound control."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linear_sum_assignment,linprog
from itertools import permutations
name='upward'
s=np.log(4.)
r=.25
rng=np.random.default_rng(73002)
cases,scans,dimensions,trial,wraps=[],[],[],[],[]
def floor(d,h):
    v=np.exp(-s-h)
    return (1-v)*v**(d-1)/(1-v**d)
def analyze(E,h,key,lp=False):
    E=np.sort(np.asarray(E,dtype=float))
    d=len(E)
    p=np.exp(-E)
    p/=p.sum()
    # Tolerance of 1e-12 is only for roundoff on analytic boundary spectra.
    mask=np.abs(E[:,None]-E[None,:]-s)<=h+1e-12
    nxt={}
    used=set()
    for i in range(d):
        for j in np.nonzero(mask[:,i])[0]:
            if j not in used:
                used.add(j)
                nxt[i]=j
                break
    err=sum(p[i] for i in range(d) if i not in nxt)
    score=mask*p[None,:]
    a,b=linear_sum_assignment(score,maximize=True)
    discrepancy=abs(1-score[a,b].sum()-err)
    assert discrepancy<1e-9
    lpdev=brutedev=arbitrary=''
    if lp:
        A=np.vstack([np.kron(np.eye(d),np.ones((1,d))),
                     np.kron(np.ones((1,d)),np.eye(d))])
        sol=linprog(-score.ravel(),A_ub=A,b_ub=np.ones(2*d),
                    method='highs',options={'dual_feasibility_tolerance':1e-10,
                                    'primal_feasibility_tolerance':1e-10})
        assert sol.success
        lpdev=abs(1+sol.fun-err)
        assert lpdev<1e-9
        if d<=6:
            perms=np.array(list(permutations(range(d))))
            brutedev=abs(1-score[perms,np.arange(d)].sum(axis=1).max()-err)
            assert brutedev<1e-9
        U,_=np.linalg.qr(rng.normal(size=(2*d,2*d))+1j*rng.normal(size=(2*d,2*d)))
        arbitrary=1-(score*abs(U[:d,d:])**2).sum()
        assert arbitrary>=err-1e-9
    starts=sorted(set(range(d))-used)
    weights=p[starts]/p[starts].sum()
    long=0
    tv=0.
    short=0.
    for i,w in zip(starts,weights):
        k=i
        ids=[i]
        while k in nxt:
            k=nxt[k]
            ids.append(k)
        length=len(ids)
        long=max(long,length)
        if length<=5:
            short+=sum(p[ids])
        tv+=(abs(p[ids]-w*(1-r)*r**np.arange(length)).sum()+w*r**length)/2
    limit=r/(1-r)*(err+np.expm1(h)*(1-err))
    assert err>=floor(long,h)-1e-9 and tv<=limit+1e-9 and short*floor(5,h)<=err+1e-9
    return dict(case=key,h=h,d=d,longest=long,top_mass=err,floor=floor(long,h),
            short5=short,tv=tv,tv_bound=limit,assignment_error=discrepancy,
            linear_program_error=lpdev,exhaustive_error=brutedev,
            random_unitary_failure=arbitrary,energies=' '.join(format(x,'.16g') for x in E))

for h in (0.,.025,.2):
    for d in range(2,21):
        for key,gap in [('ideal',s),('upper',s+h),('lower',s-h)]:
            u=analyze(np.arange(d)*gap,h,key)
            if key=='upper':
                assert abs(u['top_mass']-floor(d,h))<1e-12
            cases.append(u)
        cases.append(analyze((np.arange(d)//2)*s,h,'pairs'))
    for i in range(80):
        d=i%11+2
        if i%3==0:
            E=np.sort(rng.choice(np.arange(d),d))*s
        elif i%3==1:
            E=np.arange(d)*s+rng.uniform(-1.2*h,1.2*h,d)
        else:
            E=np.sort(rng.uniform(0,s*d/2,d))
        scans.append(analyze(E,h,'draw'+str(i),True))
    for E in ([0,0,0,s,s,2*s,2*s],[0,.02,s+.021,s+.04,2*s+.02],
              [0,s,2*s,2*s,3*s,4*s]):
        scans.append(analyze(E,h,'crowded',True))

for N in (5000,100000,1000000):
    x=-np.expm1(np.log(.001)/N)+.00002
    for d in range(2,16):
        prob=floor(d,.025)
        dimensions.append(dict(n=N,max_levels=d,upper_failure=x,min_failure=prob,
                 excluded=int(prob>x),min_mass_longer=max(0,1-x/prob),
                 quiet_n_needed=int(np.floor(np.log(.001)/np.log1p(-(prob-.00002))))+1
                                 if prob>.00002 else 'impossible'))

for d in (4,8,12,16,20):
    p=r**np.arange(d)
    p/=p.sum()
    for wrap in (False,True):
        # Actual permutation of both sets of endpoints, not a transition recursion.
        U=np.eye(2*d)
        for i in range(d if wrap else d-1):
            a,b=i+d,(i+1)%d
            U[[a,b]]=U[[b,a]]
        assert np.allclose(U.T@U,np.eye(2*d))
        total=s*np.r_[np.arange(d),np.arange(1,d+1)]
        dif=total[:,None]-total[None,d:]
        fw=(U[:,d:]*U[:,d:])*p[None,:]
        flags=(abs(dif)>.02)|(np.arange(2*d)[:,None]>=d)
        pr=fw[flags].sum()
        reverse=((U.T[d:,:d])**2*p[None,:]).sum()
        assert abs(pr-p[-1])<1e-12
        assert abs(reverse-(1 if wrap else 1-p[0]))<1e-12
        wraps.append(dict(d=d,wrap=int(wrap),flag=pr,forward_no_flip=fw[d:].sum(),
                   forward_energy_alarm=fw[abs(dif)>.02].sum(),reverse_first=reverse,
                   reverse_nontermination=int(wrap),mean_forward_work=(fw*dif).sum(),
                   mean_reverse_work=d*s*p[0] if wrap else 0.))
        if d!=12:
            continue
        mid=1-p[0]/2
        for N in (5000,100000):
            sample=rng.choice(2*d*d,size=N,p=fw.ravel())
            readings=dif.ravel()[sample]+rng.uniform(-.005,.005,N)
            seen=(abs(readings)>.02)|(sample//d>=d)
            outcomes=rng.choice(d,N,p=p)
            restored=(U.T[d:,:d].sum(axis=0)[outcomes]).mean()
            for expected,m in [(pr,seen.mean()),(reverse,restored)]:
                assert abs(expected-m)<5*np.sqrt(expected*(1-expected)/N)+.0001
            # Any independent binary meter within .001 bias in the marginal.
            risk=.25/(N*(abs(mid-reverse)-.001)**2)
            trial.append(dict(d=d,wrap=int(wrap),n=N,expected_flag=pr,flag=seen.mean(),
                predicted_reverse=reverse,reverse=restored,midpoint=mid,risk=risk))

for tag,data in [('data',cases),('checks',scans),('size',dimensions),('wrap',wraps),('trials',trial)]:
    save(name+'-'+tag,data)
fig,(ax,bx)=figure(name,'A quiet forward test counts levels but can miss a driven reset',(10.6,4.05))
ns=np.arange(2,14)
ax.semilogy(ns,floor(ns,.025),'o-',color=blue,ms=4,label='Best possible failure rate')
ax.axhline(-np.expm1(np.log(.001)/100000)+.00002,color=orange,ls='--',
           label='Upper limit after 100,000 quiet trials')
ax.set_xlabel('Longest chain (number of levels)')
ax.set_ylabel('Forward failure probability')
ax.set_ylim(1e-9,5)
ax.legend(fontsize=9)
for j,(c,label) in enumerate([(blue,'Stop at top'),(orange,'Driven return to bottom')]):
    v=[u for u in wraps if u['wrap']==j and u['d']==12][0]
    bars=bx.bar(np.arange(2)+(2*j-1)*.19,[v['flag'],v['reverse_first']],.36,
           color=c,label=label)
bx.set_yscale('log')
bx.set_ylim(1e-8,60)
bx.set_ylabel('Probability on a logarithmic scale')
bx.set_xticks([0,1],['Forward flag','Reverse extraction'])
bx.legend(fontsize=9)
finish(fig,name)
