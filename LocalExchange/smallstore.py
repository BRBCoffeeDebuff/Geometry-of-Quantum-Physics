"""Finite-store thresholds and a full-record angular sweep for two launches."""
from scipy.optimize import milp,Bounds,LinearConstraint
from common import np,save,figure,finish,blue,green,orange,gray

name="smallstore"
rng=np.random.default_rng(81020)


def circle(s,n):
    x=np.sort((np.arange(n+1)*s)%1)
    gaps=np.diff(np.r_[x,x[0]+1])
    k=np.argmax(gaps)
    start=x[(k+1)%len(x)]
    return max(0.,1-gaps[k]), (-start+1e-11)%1


def inventory(s,n,initial):
    store=initial
    results=[(0,0,store)]
    for j in range(1,n+1):
        level = store+s
        paid = int(np.floor(level))
        store = level-paid
        results.append((j,paid,store))
    return np.array(results)


def solve(s,n):
    # Nonnegative integer gate payments and free nonnegative continuous width, fill
    # 0 <= fill + j*s - prefix payments <= width
    block = np.tril(np.ones((n+1,n)),-1)
    cash = np.column_stack([-block,np.ones(n+1),np.zeros(n+1)])
    width = np.zeros(n+2)
    width[-1] = 1.
    y = np.arange(n+1)*s
    result=milp(width,integrality=np.r_[np.ones(n),0,0],
                bounds=Bounds(0,np.inf),options={"mip_rel_gap":0},
                constraints=[LinearConstraint(cash,-y,np.inf),
                             LinearConstraint(cash-width,-np.inf,-y)])
    assert result.success
    # Re-evaluate the integer optimizer's discrete schedule without LP slacks.
    return np.ptp(np.r_[0,np.cumsum(s-np.rint(result.x[:n]))])


data,stocks,horizon=[],[],[]
for s in [1.5,1.,1.4,4/3,np.sqrt(2),.125,1.005]:
    for n in [1,2,3,4,7,13,24]:
        w,f=circle(s,n)
        _,amount,levels=inventory(s,n,f).T
        opt=solve(s,n)
        assert abs(opt-w)<1e-8 and abs(np.ptp(levels)-w)<1e-8
        data.append(dict(supply=s,length=n,arc_width=w,integer_optimum=opt,
                         direct_width=np.ptp(levels),fits_049=int(w<=.49+1e-10),
                         fits_050=int(w<=.50+1e-10)))
        if n==24:
            for j,(pay,charge) in enumerate(zip(amount,levels)):
                stocks.append(dict(supply=s,stop=j,payment=pay,inventory=charge))
    for n in range(1,241):
        horizon.append(dict(supply=s,n=n,minimum=circle(s,n)[0]))
save(name+"-data",data)
save(name+"-stocks",stocks)
save(name+"-length",horizon)


def table(p,r,rho):
    # Smooth copula: no conditional independence is assumed in speed estimation.
    x,y = np.indices((2,2))
    return (np.where(x,p,1-p)*np.where(y,r,1-r)*(1+rho*(x-p)*(y-r))).ravel()


# Diagnostic added after finding that marginal calibration alone was insufficient.
def late(p,r,rho):
    a,b=.7,.3
    assert p==a or r==b
    x,y=np.indices((2,2))
    return (table(a,b,rho).reshape(2,2)*np.where(x,p/a,(1-p)/(1-a))*
            np.where(y,r/b,(1-r)/(1-b))).ravel()


def angle_cost(other,rho,n,h,law=table):
    # Derivative w.r.t. theta, with p=sin(theta)^2. Tensor table is differentiated
    # in a fixed label order. Use interior Gauss nodes in p.
    x=np.array([0,0,1,1])
    y,w=np.polynomial.legendre.leggauss(n)
    total = np.zeros(5)
    for p,weight in zip((y+1)/2,w/2):
        angle = np.arcsin(np.sqrt(p))
        assert h<min(angle,np.pi/2-angle)
        def root(z):
            return np.sqrt(law(np.sin(z)**2,other,rho))
        def marginal(z):
            return np.sqrt(law(np.sin(z)**2,other,rho).reshape(2,2).sum(axis=1))
        d=(root(angle+h)-root(angle-h))/(2*h)
        m=(marginal(angle+h)-marginal(angle-h))/(2*h)
        v=law(p,other,rho)
        assert abs(v.sum()-1)<1e-10 and v.min()>=0
        # Verify the separate-coin means independently.
        assert abs(v@x-p)<1e-10
        if law is table:
            assert abs(v@np.array([0,1,0,1])-other)<1e-10
        z=(x-p)/np.sqrt(p*(1-p))
        total += weight*np.array([d@d,m@m,v@(z*z),np.sum(v),
                                  np.linalg.norm(d-z*np.sqrt(v))**2])
    return total


angular=[]
for rho in [0.,1.,-1.]:
    for other in [.3,.7,.5]:
        for n in [8,24,64]:
            for h in [.001,.0001,.00001]:
                joint,single,D,mu,defect=angle_cost(other,rho,n,h)
                angular.append(dict(coupling=rho,other=other,nodes=n,angle_step=h,
                                    C_full=joint,C_one=single,D=D,mu=mu,residual=defect))
                if h<.0001:
                    assert max(abs(single-1),abs(D-1),abs(mu-1),abs(joint+D-2*mu-defect))<1e-8
                    if rho==0:
                        assert abs(joint-1)<1e-8
                    else:
                        assert joint>1.01
save(name+"-angles",angular)
print([r for r in angular if r["coupling"]==1 and r["nodes"]==64 and r["angle_step"]<.0001][:1])

control=[]
for varied,other in [("first",.3),("second",.7)]:
    def reweight(p,z,rho):
        if varied=="first":
            return late(p,z,rho)
        return late(z,p,rho).reshape(2,2).T.ravel()
    C,_,D,mu,defect=angle_cost(other,1.,64,1e-5,reweight)
    assert max(abs(C-1),abs(D-1),abs(mu-1),defect)<1e-8
    for p in [0.,.1,.3,.5,.7,.9,1.]:
        v=reweight(p,other,1.)
        control.append(dict(varied=varied,setting=p,unchanged_setting=other,
                            other_plus=v[1]+v[3],both=v[3],C=C,D=D,mean=mu,residual=defect))
save(name+"-late",control)
# Pair comparison at (.7,.3), generated by explicit conditional randomization.
trials=[]
for rho in [0.,1.,-1.]:
    p,r=.7,.3
    for n in [5000,200000]:
        a=(rng.random(n)<p).astype(float)
        b=(rng.random(n)<r*(1+rho*(a-p)*(1-r))).astype(float)
        both=a*b
        target=table(p,r,rho)[3]
        trials.append(dict(control="one_each",coupling=rho,pairs=n,first=a.mean(),
                           second=b.mean(),joint=both.mean(),target=target))
        if n==200000:
            assert max(abs(both.mean()-target),abs(a.mean()-p),abs(b.mean()-r))<.006

# Hidden random initial phase. Totals one and two alternate from then on.
for n in [5000,200000]:
    level=rng.integers(0,2,n)*.5
    first=np.floor(1.5+level)
    second=np.floor(3+level-first)
    assert np.all(first+second==3)
    a=rng.binomial(first.astype(int),.7)
    b=rng.binomial(second.astype(int),.3)
    hit=(a==1)&(b==1)
    target=.5*(.7*2*.3*.7+2*.7*.3*.3)
    trials.append(dict(control="alternating",coupling=0.,pairs=n,first=a.mean(),
                       second=b.mean(),joint=hit.mean(),target=target))
    if n==200000:
        assert abs(hit.mean()-target)<.006
save(name+"-trials",trials)
print(trials[1::2])

fig,(ax,h)=figure(name,"What does a small energy store let a meter hide?",(10.8,4.15))
for s,c in [(1.5,orange),(1.4,blue),(np.sqrt(2),green),(1.005,gray)]:
    rows=[q for q in horizon if q["supply"]==s]
    ax.step([q["n"] for q in rows],[q["minimum"] for q in rows],where="post",
            color=c,label="√2" if s==np.sqrt(2) else str(s))
ax.set(xlabel="Launches",ylabel="Least store width in steps",title="Can every payment be whole?",
       ylim=(-.02,1.04),xlim=(1,240),xscale="log",xticks=[1,2,5,10,30,100,240])
ax.set_xticklabels([1,2,5,10,30,100,240])
ax.legend(title="Supply per launch",ncol=2,fontsize=8,title_fontsize=9,loc="lower right")
a=np.arange(1,11)
h.bar(a,1+(a%2==0),color=[blue if i%2 else orange for i in a],label="Amount paid")
h.axhline(1.5,color=gray,ls="--",label="Supply per launch")
h.step(np.arange(11),.5*(np.arange(11)%2),where="post",color=green,lw=2,label="Stored after payment")
h.set(title="Half a step of storage suffices at 1.5",xlabel="Launch",
      ylabel="Amount in steps",xticks=a,ylim=(-.05,2.62),xlim=(.4,10.6))
h.legend(ncol=2,fontsize=8,loc="upper left")
finish(fig,name)
