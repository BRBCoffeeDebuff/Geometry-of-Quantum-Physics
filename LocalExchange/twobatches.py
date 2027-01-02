"""64N. Deterministic compatibility of one energy record with two hypotheses."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.optimize import linprog

N, n = 128*8192, 8192
rng = np.random.default_rng(64013)
# Reconstruct the registered sign sequence of 64M through the eighth case.
for name in ['primary','other','stores','fluctuate','fixed_energy','lost','octaves','third']:
    sign = 2*rng.integers(2,size=N)-1
    if name=='fluctuate':
        rng.choice([.6,1.4],N)
    if name=='lost':
        rng.random(N)
w = np.resize([1.,2.,np.sqrt(2.)],N)
t = .83*w*(1+.15*(1-np.cos(2*np.pi*np.log2(w))))
total = t.sum()
fit = total/w.sum()
h = np.cumsum(t-fit*w)
check = sign*(t-w*np.r_[0,np.cumsum(t)[:-1]/np.cumsum(w)[:-1]])
check[0]=0.
walk = np.cumsum(check.reshape(-1,n),axis=1)
prefix = np.max(abs(walk[:,:-1]))+2.8192
rowcost = ((abs(walk[:,-1])+2.8192)**2).sum()
assert np.max(abs(np.array([fit,prefix,rowcost])/
    [.9097738813066,43.02529452457,37501.97653617]-1)) < 1.e-7
assert np.ptp(np.r_[0,h]) < 1
bounds=[]
for side in [1,-1]:
    wt = (w*(sign==side)).reshape(-1,128).sum(axis=1)
    energy = (t*(sign==side)).reshape(-1,128).sum(axis=1)
    assert np.min(wt)>0
    lo,hi = (energy-1.8192)/wt,(energy+1.8192)/wt
    for j in np.unique([lo.argmax(),hi.argmin()]):
        bounds.append(dict(side=side,window_from_zero=j,weight=wt[j],energy=energy[j],
                           lower=lo[j],upper=hi[j]))
save('twobatches-windows',bounds)
data = [dict(fit=fit,matched_prefix=prefix,matched_cost=rowcost,
             range_of_summed_stock=np.ptp(np.r_[0,h]),
             separate_meter_gap=max(r['lower'] for r in bounds)-min(r['upper'] for r in bounds))]
save('twobatches-record',data)


def radius(a,b,store,err):
    return store*(1/a+1/b)+err/min(a,b)


def common_record(k,m,cap,fee):
    # Unknown slope, two common meter totals, then (3 stocks, 4 signed error
    # parts) for each hypothesis. Minimize stock cap at fixed error allowance.
    goal=np.zeros(18)
    goal[-1]=1
    eq, rhs, le, lim = [],[],[],[]
    for model, offset in enumerate([3,10]):
        for group,weight in enumerate([k,m*np.sqrt(2.)]):
            r=np.zeros(18)
            r[group+1]=1
            r[offset+group:offset+group+2]=[-1,1]
            r[offset+3+2*group:offset+5+2*group]=[-1,1]
            if model==0:
                r[0]=-weight
            eq.append(r)
            rhs.append(0 if model==0 else weight*[.83,1.079][group])
        r=np.zeros(18)
        r[offset+3:offset+7]=1
        le.append(r)
        lim.append(fee*(k+m))
        for j in range(3):
            r=np.zeros(18)
            r[offset+j]=1
            r[-1]=-1
            le.append(r)
            lim.append(0.)
    out=linprog(goal,A_ub=le,b_ub=lim,A_eq=eq,b_eq=rhs,method='highs')
    assert out.success
    analytic=max(0.,(.249/2-fee*(k+m)/min(k,np.sqrt(2.)*m))/(1/k+1/(np.sqrt(2.)*m)))
    assert abs(analytic-out.fun)<1.e-8
    return dict(k=k,m=m,min_stock=out.fun,slope=out.x[0],
                y1=out.x[1],y2=out.x[2],common_possible=bool(out.fun<=cap+1.e-8))


cases,lp=[],[]
for cap,fee in [(1,.0001),(2,.0001),(1,.01)]:
    for size in range(2,65):
        k=min(range(1,size),key=lambda j:radius(j,(size-j)*np.sqrt(2.),cap,size*fee))
        m=size-k
        r=radius(k,m*np.sqrt(2.),cap,size*fee)
        cases.append(dict(cap=cap,fee=fee,total=size,k=k,m=m,radius=r,
                          guaranteed=.249>2*r))
        # Independent linear program at each best allocation.
        trial=common_record(k,m,cap,fee)
        assert trial['common_possible'] == (.249<=2*r)
        lp.append(dict(cap=cap,fee=fee,**trial))
save('twobatches-data',cases)
save('twobatches-lp',lp)
ctrl=[]
for j in [0.,.83,1.42]:
    for k,m in [(10,21),(15,13),(22,1)]:
        u,v=k,m*np.sqrt(2.)
        y=np.array([j*u,j*v])
        r=radius(u,v,1,.0001*(k+m))
        ctrl.append(dict(action=j,k=k,m=m,difference=y[1]/v-y[0]/u,radius=r))
        assert abs(ctrl[-1]['difference'])<=r
save('twobatches-constant',ctrl)

fig,(a,b)=figure("twobatches","Why the order of the colors matters")
for label,ww,cc in [('Interleaved',w[:60],blue),
                     ('Grouped',np.sort(w[:60]),orange)]:
    tt = .83*ww*(1+.15*(1-np.cos(2*np.pi*np.log2(ww))))
    a.plot(np.r_[0,np.cumsum(tt-ww*tt.sum()/ww.sum())],color=cc,label=label)
a.set(xlabel="Launch",ylabel="Cumulative excess over one action")
a.legend(fontsize=9)
for k,col in [(1,blue),(2,orange)]:
    sub=[x for x in cases if x['cap']==k and x['fee']==.0001]
    b.plot([x['total'] for x in sub],[2*x['radius'] for x in sub],
           color=col,label=f"Capacity {k}")
b.axhline(.249,ls='--',color=green,label="Action difference")
b.set(xlim=(10,64),ylim=(0,.8),xlabel="Total launches in two groups",
      ylabel="Separation needed for a guarantee")
b.legend(fontsize=9)
finish(fig,"twobatches")
