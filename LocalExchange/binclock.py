"""91E. A receiver with a coarse timestamp and a cap on absorption rate."""
from itertools import product
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.integrate import quad
from scipy.optimize import linprog
from scipy.stats import norm

name='binclock'
rng=np.random.default_rng(91005)


def limits(h,a,g):
    h=np.asarray(h)
    d=1-a
    if g==0:
        return np.zeros(3)
    k=g*h/d
    r=g*h*h/(d+np.hypot(d,g*h))
    return np.array([np.sum(h*d**2*(k-np.expm1(-k)/k-1)),
                     np.sum(d*d*r+g*g*(h**3-r**3)/3),
                     d*g*np.max(h)])


# Finite cell LP. Mark at end of cell i. Enumerate all choices of jump
# and all schedules of on/off uptake in subsequent cells.
def discrete(n,h,a,g):
    columns=[]
    for i in range(n):
        for path in product((0.,1.),repeat=n-i):
            p=np.zeros(2*n)
            p[i]=1
            p[n+i]=a+(1-a)*path[0]
            p[n+i+1:]=g*h/n*np.array(path[1:])
            columns.append(p)
    A=np.array(columns).T
    y=A[n:].sum(axis=0)
    c=-(y-1)**2
    full=linprog(c,A_eq=A,b_eq=np.ones(2*n)/n)
    edge=linprog(c,A_eq=np.vstack((A[:n],y)),b_eq=np.r_[np.ones(n)/n,1])
    assert full.success and edge.success
    l=g*h/n
    prob=(1-l/(1-a))**np.arange(n)
    v=((l*np.arange(n-1,-1,-1))**2*prob+(1-a)**2*(1-prob)).mean()
    excess=l*np.arange(n-1,-1,-1)
    cap=excess+1-a
    take=np.clip((n*(1-a)-cap.cumsum()+cap)/cap,0,1)
    w=(excess**2*take+(1-a)**2*(1-take)).mean()
    assert abs(v+full.fun)<1e-8 and abs(w+edge.fun)<1e-8
    return -full.fun,-edge.fun,len(c)


mesh=[]
for a,g in [(.5,1),(.35,.8),(.5,0)]:
    for h in [1,.25,.125]:
        v,w,_=limits([h],a,g)/h
        for n in [3,5,7,9,11]:
            f,e,m=discrete(n,h,a,g)
            mesh.append(dict(a=a,g=g,width=h,cells=n,paths=m,lp_every=f,lp_edges=e,
                             limit_every=v,limit_edges=w,every_error=v-f,edge_error=w-e))
save(name+'-mesh',mesh)

rows=[]
for a,g in [(.5,1),(.35,.8),(.5,0)]:
    for bins in [1,2,4,8,16,32]:
        for part in ['equal','unequal']:
            cuts=np.linspace(0,1,bins+1)**(1 if part=='equal' else 2)
            h=np.diff(cuts)
            v,w,loose=limits(h,a,g)
            d=1-a
            assert v<=w+1e-10 and w<=loose+1e-10
            assert np.all(limits(np.full(bins,1/bins),a,g)<=np.array([v,w,loose])+1e-10)
            moments=np.zeros(4)
            for L in h:
                r0=g*L*L/(d+np.hypot(d,g*L))
                for j in [1,2]:
                    def moment(r):
                        return a**j+np.exp(-g*(L-r)/d)*((1+g*r)**j-a**j)
                    moments[2*j-2]+=quad(moment,0,L)[0]
                    moments[2*j-1]+=a**j*r0+quad(lambda r:(1+g*r)**j,r0,L)[0]
            assert np.max(np.abs(moments-[1,1,1+v,1+w]))<1e-8
            t=rng.random(150000)
            idx=np.searchsorted(cuts,t,side='right')-1
            r=cuts[idx+1]-t
            live=rng.random(len(t))<np.exp(-g*(t-cuts[idx])/d)
            yf=np.where(live,1+g*r,a)
            ye=np.where(g*r*r+2*d*r>=g*h[idx]**2,1+g*r,a)
            yl=np.where(rng.random(len(t))<d/(d+g*h.max()),1+g*h.max(),a)
            row=dict(a=a,g=g,bins=bins,partition=part,every=v,edges=w,weak=loose)
            for tag,y in zip(('every','edges','weak'),(yf,ye,yl)):
                loss=(y-1)**2
                row[tag+'_mc']=loss.mean()
                row[tag+'_se']=loss.std()/np.sqrt(len(y))
            rows.append(row)
save(name+'-data',rows)

# Negative tests at zero crossing energy. The late burst occurs exactly
# at the right hand edge. All marks are just inside the left edge.
controls=[]
for b in [2,4,8,16]:
    for g in [.2,1.]:
        h=1/b
        f,e,w=limits([h]*b,.5,g)
        r=h-1e-5
        controls.append(dict(bins=b,assumed_rate=g,every=f,edge=e,weak=w,
                             leading_marks=.5*g*r,burst=.5*r,all_crossings=0))
save(name+'-control',controls)

# Mixtures of immediate unit payments and continuing 91B profiles.
n=4000000
bins=8
bias=.001
pad=bias+2*(bins-1)*np.sqrt(np.log(200)/n)
limit=(.10-.5/bins)/1.5
power=[]
for mix in [0,.001,.002,.004,.008,.012,.02,.1,1]:
    data=[]
    for full in [True,False]:
        N=400000
        t=rng.random(N)
        cut=rng.integers(1,bins,size=N)/bins
        x=1. if full else cut
        active=rng.random(N)<np.exp(-2*t)
        cont=np.where(active,1+x-t,.5)
        y=(t<=cut)*np.where(rng.random(N)<mix,cont,1)
        data.append(y)
    c=np.arange(1,bins)/bins
    mean=mix*np.sum((1-c)*(-np.expm1(-2*c))/2)
    se=(bins-1)*np.sqrt(sum(np.var(x) for x in data)/n)
    z=(bins-1)*(data[0].mean()-data[1].mean())
    var=mix*.25*(1-np.expm1(-2)/2)
    assert var<=.5/bins+1.5*mean+1e-9
    power.append(dict(mixture=mix,true_variance=var,sum_crossings=mean,mc=z,
                      mc_se=se*np.sqrt(n/N),trial_se=se,limit=limit,pad=pad,
                      forecast=norm.cdf((limit-pad-mean)/se)-norm.cdf((-pad-mean)/se)))
save(name+'-power',power)

fig,(ax,bx)=figure(name,'What a coarse clock can miss even with perfect averages',(10.7,3.95))
h=.25
a=.5
q=np.linspace(0,h,301)
r=h*h/(a+np.hypot(a,h))
ax.plot(q[q<h-r],1+h-q[q<h-r],label='Early mark, collects to edge',color=blue)
ax.plot(q[q>=h-r],np.full_like(q[q>=h-r],a),label='Late mark, stops at once',color=orange)
ax.axhline(1,color=green,label='Mean in this bin',ls=':')
ax.axvline(h-r,color=gray,ls='--',lw=1)
ax.set(xlabel='Tag location within a bin of width ¼',ylabel='Final deposit with only bin means fixed')
ax.legend(loc='center left',fontsize=8)
bs=np.arange(1,33)
limits_by_n=np.array([limits([1/b]*b,.5,1) for b in bs])
for vals,label,color in zip(limits_by_n.T,['All stops known','Only bin edges known','No tag law'],[blue,orange,green]):
    bx.plot(bs,vals,label=label,color=color)
bx.set(xscale='log',yscale='log',xlabel='Number of equal bins',ylabel='Largest possible final variance')
bx.set_xticks([1,2,4,8,16,32],labels=['1','2','4','8','16','32'])
bx.legend(fontsize=8)
finish(fig,name)

# Exploratory extension. Save post-mark input until the release time c.
buffer=[]
for a,g in [(.5,1),(.35,.8),(0,1)]:
    for h in [1,.25,.125,.03125]:
        d=1-a
        r=g*h*h/(d+np.hypot(d,g*h))
        c=h-r

        def flow(t,s):
            if s<t:
                return 0.
            if t>c:
                return a
            return 1+g*(h-t)*max(0.,s-c)/r

        def integrate(s,j):
            return quad(lambda t:flow(t,s)**j,0,h,points=[c,s])[0]

        err=0.
        t=np.linspace(0,h,601)
        past=np.zeros(len(t))
        for x in np.unique(np.r_[np.linspace(0,h,81),c]):
            err=max(err,abs(integrate(x,1)-x))
            y=np.array([flow(u,x) for u in t])
            assert np.all(y>=past-1e-10) and np.all(y<=1+g*(x-t)+1e-10)
            past=y
        v=integrate(h,2)/h-1
        left=quad(lambda t:flow(t,h)-flow(t,c),0,c)[0]
        assert err<1.e-8 and abs(v-limits([h],a,g)[1]/h)<1.e-8 and abs(left-d*r)<1.e-8
        buffer.append(dict(width=h,floor=a,supply=g,release_at=c,peak_rate=g*h/r,
                           stock=g*c,mean_error=err,variance=v,
                           rate_limited=limits([h],a,g)[0]/h,
                           extra_cut_per_bin=left))
save(name+'-buffer',buffer)
