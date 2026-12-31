"""32D. Energy retained in one arm versus two integrated output energies."""
from math import comb
import numpy as np
from scipy.optimize import linprog
from scipy.stats import poisson
from common import save


def envelope(b,d):
    return (np.sqrt(b)+np.sqrt(d))**2/2


def transport(m,p,r,q):
    # Threshold integral, ordered coupling and unconstrained transportation LP.
    knots=np.unique(np.r_[0,m,r])
    excess=sum((v-u)*max(0.,p[m>u].sum()-q[r>u].sum()) for u,v in zip(knots,knots[1:]))
    i,j=np.argsort(m),np.argsort(r)
    f,g=np.cumsum(p[i]),np.cumsum(q[j])
    grid=np.unique(np.r_[0.,f,g])
    mid=(grid[1:]+grid[:-1])/2
    a=i[np.minimum(np.searchsorted(f,mid),len(i)-1)]
    b=j[np.minimum(np.searchsorted(g,mid),len(j)-1)]
    ordered=np.diff(grid)@np.maximum(m[a]-r[b],0.)
    constr=np.vstack((np.kron(np.eye(len(m)),np.ones((1,len(r)))),
                      np.kron(np.ones((1,len(m))),np.eye(len(r)))))
    sol=linprog(np.maximum(m[:,None]-r,0.).ravel(),A_eq=constr,b_eq=np.r_[p,q],method="highs")
    assert sol.success and max(abs(excess-ordered),abs(sol.fun-excess))<1e-7
    return dict(threshold=excess,ordered=ordered,lp=sol.fun,mean=max(0.,p@m-q@r))


def check():
    rng=np.random.default_rng(3204000)
    rows=[]
    for h in (1,2,8,3):
        for trial in range(64):
            field=(rng.normal(size=(2,h))+1j*rng.normal(size=(2,h)))*rng.lognormal()/np.sqrt(2*h)
            if trial==0:
                field*=0
            if trial==1:
                field[1]=field[0]
            if trial==2:
                field[1]=-field[0]
            a,b=field
            power=lambda v: np.vdot(v,v).real
            v,w=(a+b)/np.sqrt(2),(a-b)/np.sqrt(2)
            bright,dark=power(v),power(w)
            cap=envelope(bright,dark)
            actual=max(power(a),power(b))
            rebuilt=(np.sqrt(bright)+np.sqrt(dark))/np.sqrt(2)
            err=max(abs(bright+dark-power(a)-power(b)),abs(cap-rebuilt**2),
                    abs(actual-(bright+dark)/2-abs(np.vdot(v,w).real)))
            assert err<1e-9 and actual<=cap+1e-9
            rows.append(dict(dim=h,trial=trial,bright=bright,dark=dark,larger=actual,
                             cap=cap,slack=cap-actual,err=err))
    save("budget-fields",rows)
    rows=[]
    for j in range(50):
        x,y=rng.integers(2,11,2)
        p,q=rng.dirichlet(np.ones(x)),rng.dirichlet(np.ones(y))
        m,r=rng.random(x)*3,rng.random(y)*3
        if j==0:
            m,p,r,q=np.array([0.,2.]),np.array([.5,.5]),np.array([1.]),np.array([1.])
        rows.append(dict(case=j,hold=int(j>=40),**transport(m,p,r,q)))
    save("budget-check",rows)


def law(eta=.9,dark=.005):
    pn=[sum(w*comb(j,n)*eta**n*(1-eta)**(j-n)
            for j,w in enumerate([.02,.97,.01]) if j>=n) for n in range(3)]
    # Construct the symmetric product state in distinguishable tensor coordinates for n<=2.
    phase=2*np.arcsin(np.sqrt(dark))
    arm=np.array([1,np.exp(1j*phase)])/np.sqrt(2)
    bs=np.array([[1,1],[1,-1]])/np.sqrt(2)
    rows=[]
    for mode,op,u in (("pad",np.eye(2),.5),("mix",bs,dark)):
        for n,p in enumerate(pn):
            phi=np.array([1.])
            for _ in range(n):
                phi=np.kron(phi,arm)
            transform=np.array([[1.]])
            for _ in range(n):
                transform=np.kron(transform,op)
            amplitudes=transform@phi
            for k in range(n+1):
                f=p*comb(n,k)*u**k*(1-u)**(n-k)
                test=p*sum(abs(v)**2 for l,v in enumerate(amplitudes) if l.bit_count()==k)
                assert abs(test-f)<1e-9
                x,y=n-k,k
                value=(n if min(x,y)==0 else 0.) if mode=="pad" else envelope(x,y)
                rows.append(dict(setting=mode,a=x,b=y,mass=f,state=test,value=value))
    return rows


def summary(rows):
    def values(side,key):
        return np.array([r[key] for r in rows if r["setting"]==side])
    p,q=values("pad","mass"),values("mix","mass")
    m,r=values("pad","value"),values("mix","value")
    B,D=q@values("mix","a"),q@values("mix","b")
    return dict(direct=p@m,bright=B,dark=D,cap=q@r,from_means=envelope(B,D),
                weak=max(0.,p@m-envelope(B,D)),clipped=p@np.minimum(1,m)-q@np.minimum(1,r),
                **transport(m,p,r,q))


def assistance():
    # Coincident occupations are assigned to equal-energy arms. Pair events in
    # different mixer outputs first pay two units in a single direct arm.
    rows=law()
    t=[]
    for row in rows[6:]:
        b,d,mass=row["a"],row["b"],row["mass"]
        n=b+d
        prob_equal=0. if n<2 or b*d else .5/((1-.005)**2+.005**2)
        for equal,weight in ((True,prob_equal),(False,1-prob_equal)):
            if weight==0.:
                continue
            for flip in (0,1):
                mixed=np.array([np.sqrt(b),(-1)**flip*np.sqrt(d)])
                x,y=(np.array([[1.,1.],[1.,-1.]])@mixed/np.sqrt(2))**2
                direct=(1,1) if equal else ((0,n) if flip else (n,0))
                transfer=(abs(direct[0]-x)+abs(direct[1]-y))/2
                assert abs(x+y-n)<1e-9
                t.append(dict(bright=b,dark=d,prior_a=x,prior_b=y,a=direct[0],b=direct[1],
                              weight=.5*weight*mass,moved=transfer))
    for row in rows:
        side=("bright","dark") if row["setting"]=="mix" else ("a","b")
        matched=sum(v["weight"] for v in t if (v[side[0]],v[side[1]])==(row["a"],row["b"]))
        assert abs(row["mass"]-matched)<1e-9
    save("budget-assisted",t)
    return sum(v["weight"]*v["moved"] for v in t)


def controls():
    data=law()
    save("budget-data",data)
    tests=[]
    for eta in (0.,.3,.6,.9,1.):
        for d in (0.,.005,.02,.05,.1,.25,.50,1.):
            tests.append(dict(eta=eta,leak=d,**summary(law(eta,d))))
    save("budget-scan",tests)
    moved=assistance()
    reduced=summary(data)
    larger=sum(x["mass"]*max(x["a"],x["b"]) for x in data[:6])
    assert abs(larger-reduced["cap"]-moved)<1e-9
    save("budget-model",[dict(assisted=moved,full_max=larger,**reduced)])
    # Controls where the nominal .5 mixer reduction is wrong.
    rows=[]
    for mode,m,b,d in (("balanced",.5,1.,0.),("incomplete_bright",.5,.2,0.),
                       ("unbalanced_mixer",.9,1.,0.),("setting_dependent_input",1.,1.,0.),
                       ("local_battery",1.,1.,0.),("single_path",1.,.5,.5)):
        rows.append(dict(case=mode,marked=m,bright=b,dark=d,nominal=envelope(b,d),
                         apparent=m-envelope(b,d)))
    save("budget-broken",rows)


def conservative(side,x,y,e,f):
    if side=="pad":
        return np.clip(np.where((x>0)^(y>0),np.where(x>0,x+e,y+f)-.01,0),0,1)
    return np.minimum(1.,envelope(np.maximum(0.,x+e+.01),np.maximum(0.,y+f+.01)))


def integrate(rows,k):
    # u=t^2 removes the square-root singularity in a quiet output.
    z,w=np.polynomial.legendre.leggauss(k)
    t=(z+1)/2
    p=t*w
    e=.02*t**2-.01
    ans=[]
    for side in ("pad","mix"):
        v=sum(row["mass"]*(p@conservative(side,row["a"],row["b"],e[:,None],e[None,:])@p)
              for row in rows if row["setting"]==side)
        ans.append(v)
    return np.array(ans)


def trials():
    n=4096
    rng=np.random.default_rng(3204001)
    mu=.891
    coherent=[]
    for side,second in (("pad",.5),("mix",.005)):
        for i,j in product2(range(21)):
            prob=poisson.pmf(i,mu*(1-second))*poisson.pmf(j,mu*second)
            coherent.append(dict(setting=side,a=i,b=j,mass=prob))
    assert 2*poisson.sf(20,mu)<1e-18
    pm=sum(row["mass"]*(row["a"]+row["b"]) for row in coherent
           if row["setting"]=="pad" and min(row["a"],row["b"])==0)
    rm=sum(row["mass"]*envelope(row["a"],row["b"]) for row in coherent if row["setting"]=="mix")
    assert abs(pm-mu*np.exp(-mu/2))<1e-9
    save("budget-coherent",[dict(mu=mu,pad=pm,cap=rm,excess=pm-rm)])
    classical=[dict(setting="pad",a=.5,b=0.,mass=1.),dict(setting="mix",a=1.,b=0.,mass=1.)]
    output,checks,samples=[],[],[]
    from common import read
    assisted=float(read('budget-model')[0]['assisted'])
    joint=read("budget-assisted")
    for name,rows in (("source",law()),("coherent",coherent),("saturated",classical),
                      ("assisted",law())):
        for k in (8,16,32):
            vals=integrate(rows,k)
            checks.append(dict(case=name,k=k,pad=vals[0],mix=vals[1],contrast=vals[0]-vals[1]))
        assert abs(checks[-2]["contrast"]-checks[-1]["contrast"])<1e-9
        means=[]
        for i,side in enumerate(("pad","mix")):
            if name in ("source","coherent"):
                if name=="source":
                    count=rng.binomial(rng.choice(3,n,p=[.02,.97,.01]),.90)
                else:
                    count=rng.poisson(mu,n)
                y=rng.binomial(count,.5 if i==0 else .005)
                x=count-y
            elif name=="saturated":
                x,y=np.full(n,.5 if i==0 else 1.),np.zeros(n)
            else:
                index=rng.choice(len(joint),n,p=np.array([float(r["weight"]) for r in joint]))
                def col(field):
                    return np.array([float(r[field]) for r in joint])[index]
                x,y=(col("a"),col("b")) if i==0 else (col("bright"),col("dark"))
            e,f=rng.uniform(-.01,.01,(2,n))
            v=conservative(side,x,y,e,f)
            means.append(v.mean())
            tol=np.sqrt(np.log(2*8/.01)/(2*n))
            assert abs(v.mean()-vals[i])<tol
            cells,ids=np.unique(np.column_stack((x,y)),axis=0,return_inverse=True)
            for j,(a,b) in enumerate(cells):
                keep=ids==j
                samples.append(dict(model=name,side=side,a=a,b=b,count=keep.sum(),
                                    mean_a=(x+e)[keep].mean(),mean_b=(y+f)[keep].mean(),
                                    capped=int(np.count_nonzero(v[keep]>=1)),score_sum=v[keep].sum()))
        score=means[0]-means[1]
        output.append(dict(case=name,n=n,pad=means[0],mix=means[1],contrast=score,
                           target=vals[0]-vals[1],range99=tol,
                           reject=int(score>.20) if name=="source" else ""))
    save("budget-test",output)
    save("budget-cells",samples)
    save("budget-quad",checks)
    truth=output[0]["target"]
    size=np.exp(-n*(.20-.10-.020)**2)
    miss=np.exp(-n*(truth-.20-.020)**2)
    assert truth>.22 and size<.01 and miss<.05
    save("budget-design",[dict(n=n,seed=3204001,size=size,miss=miss,target=truth,
              lower99=output[0]["contrast"]-.020-np.sqrt(np.log(100)/n),transfer=assisted)])


def product2(seq):
    return ((i,j) for i in seq for j in seq)


if __name__=="__main__":
    check()
    controls()
    trials()
