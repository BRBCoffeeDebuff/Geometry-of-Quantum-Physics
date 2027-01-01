"""Traffic between local stores. The next commanded fraction is sampled independently."""
from common import np,save,blue,orange,green,gray,figure,finish
from math import exp
from scipy.optimize import linprog
name='resetprice'
rng=np.random.default_rng(79021)
# Discrete optimal transport. Conditional old balances are sampled on midpoint grids.
prices=[]
for n in [4,9,24,47]:
    grid=(np.arange(n)+.5)/n
    rows=np.kron(np.eye(n),np.ones((1,n)))
    cols=np.kron(np.ones((1,n)),np.eye(n))
    for p in [0,.012,.1,.25,.5,.7,.98,1]:
        cost=0.;fresh=0.
        for gate,weight in [(True,p),(False,1-p)]:
            if not weight:continue
            old=p*grid if gate else p+(1-p)*grid
            priceset=abs(old[:,None]-grid)
            sol=linprog(priceset.ravel(),A_eq=np.vstack((rows,cols)),b_eq=np.ones(2*n)/n,bounds=(0,None))
            assert sol.success
            cost+=weight*sol.fun;fresh+=weight*priceset.mean()
        assert abs(cost-p*(1-p))<1e-8
        prices.append(dict(n=n,q=p,minimum=cost,candidate=p*(1-p),independent_fill=fresh))
save(name+'-data',prices)
# Independent direct samples. Recover the initial interval coordinate from r and
# the first choice, then implement exchanges before observing the next fraction.
N=480000
trials=[];cal=[]
for rule in ['none','scaled','independent','biased no move','next known','limited']:
    r=rng.random(N) if rule!='biased no move' else np.full(N,.15)
    p=rng.random(N);A=r+p>=1
    post=r+p-A
    rank=np.where(A,post/p,(post-p)/(1-p))
    if rule in ('none','biased no move'):new=post.copy()
    if rule in ('scaled','next known'):new=rank
    if rule=='independent':new=rng.random(N)
    if rule=='limited':new=post+np.clip(rank-post,-.1,.1)
    t=rng.random(N)
    if rule=='next known':
        desired=(new+t>=1)
        new=np.where(desired,np.maximum(post,1-t),np.minimum(post,1-t))
        # Direction of intended payment resolves an exact tie.
        B=desired
        assert (np.where(B,new+t,2-new-t)>=1-1.e-12).all()
    else:B=(new+t>=1)
    share=np.where(A,p,1-p)
    repeat=(A==B)
    score=share+repeat
    motion=abs(new-post)
    assert np.min(new)>-1e-11 and np.max(new)<1+1e-11
    if rule!='next known':assert score.mean()<=1+motion.mean()+.005
    if rule in ('scaled','independent','next known'):
        assert abs(score.mean()-7/6)<.005 and abs(repeat.mean()-.5)<.005
    if rule=='scaled':assert abs(motion.mean()-1/6)<.005
    if rule=='independent':assert abs(motion.mean()-1/3)<.005
    if rule in ('none','biased no move'):assert abs(score.mean()-1)<.005
    if rule=='next known':assert score.mean()>1+motion.mean()+.1
    trials.append(dict(rule=rule,n=N,repeat=repeat.mean(),mean_share=share.mean(),score=score.mean(),
                   score_se=score.std(ddof=1)/np.sqrt(N),crossing=motion.mean(),crossing_se=motion.std(ddof=1)/np.sqrt(N),
                   mean_change=(new-post).mean(),excess=score.mean()-1-motion.mean()))
    for x in [False,True]:
        for k in range(5):
            mask=(A==x)&(np.floor(t*5)==k)
            cal.append(dict(rule=rule,first_A=int(x),bin=k,n=int(mask.sum()),command=t[mask].mean(),rate=B[mask].mean()))
save(name+'-trials',trials)
save(name+'-response',cal)
# Maximize the no-move score pointwise for each start and h. Given the first
# payment, integrating over the second split is just a clipped interval length.
# Breakpoints account for eligibility, saturation and branch crossings.
scans=[]
for j in range(8):
    m=7000
    C=rng.uniform(1.,1.5,m)
    h=rng.uniform(.65,1,m)
    A=C*rng.random(m);B=C-A
    # On the overlap the maximum of two affine pieces changes at slope intersections.
    knots=[np.zeros(m),np.ones(m),h-A,1-h+B,2*h-A,1-2*h+B]
    for a,ax in [(A+1-2*h,2),(np.ones(m),1)]:
        for b,bx in [(B+3-2*h,-2),(2*np.ones(m),-1)]:
            knots.append((b-a)/(ax-bx))
    x=np.sort(np.clip(knots,0,1),axis=0)
    q=(x[:-1]+x[1:])/2
    def f(u,r):
        return np.where(r+u>=h,u+np.clip(r+u+1-2*h,0,1),0)
    expected=(np.diff(x,axis=0)*np.maximum(f(q,A),f(1-q,B))).sum(axis=0)
    limit=(2-h)*(C+2-2*h)
    assert (limit-expected).min()>=-1.e-11
    scans.append(dict(batch=j,n=m,min_gap=(limit-expected).min(),mean_gap=(limit-expected).mean(),
                      failures_ignoring_slack=(expected>1+1e-12).sum()))
save(name+'-checks',scans)
# Repeated doubling with an exactly finite 16-bit state.
v=np.arange(65536,dtype=np.int64)
words=[]
for i in range(1,21):
    side=(v>=32768)
    v=(2*v)%65536
    words.append(dict(gate=i,pA=side.mean(),distinct_after=len(np.unique(v))))
assert words[15]['distinct_after']==1 and words[16]['pA']==0
save(name+'-bits',words)
C=1.005;h=.995;t=1.093;n=9000
upper=(2-h)*(C+2-2*h)+.025+.008
lower=.985*2/3+.985**2/2-.008
def tail(d):return exp(-n*d*d/2)
assert lower>t>upper and max(tail(t-upper),tail(lower-t))<.01
save(name+'-test',[dict(n=n,threshold=t,null=upper,alternative=lower,size=tail(t-upper),miss=tail(lower-t))])
fig,(p,b)=figure(name,'Moving energy to make the next answer independent',(11.7,4.25))
for x,y,col,lab in [(0,.3,blue,'A just paid'),(.3,1,orange,'B just paid')]:
    p.plot([x,y],[0,1],lw=2.4,color=col,label=lab)
p.plot([0,1],[0,1],color=gray,ls='--',label='No transfer')
p.set(xlabel='Energy at A immediately after payment',ylabel='Energy at A after redistribution',title='First split sends 30% to A')
p.legend(fontsize=8)
for i,rule in enumerate(['none','limited','scaled','independent','next known']):
    d=next(s for s in trials if s['rule']==rule)
    b.barh(i,d['crossing'],height=.52,color=orange if i==4 else blue)
    b.text(d['crossing']+.004,i,f"{d['crossing']:.3f}",va='center',fontsize=9)
b.set(yticks=range(5),yticklabels=['No reset','At most .10','Rescale the interval','Draw a fresh fill','Next split revealed'],
      xlim=(0,.39),xlabel='Mean energy crossing in pulse units',title='Random splits and different controls')
b.invert_yaxis()
finish(fig,name)
