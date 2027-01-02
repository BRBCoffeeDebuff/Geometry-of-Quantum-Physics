"""91T. Exact costs of a load and a retained label."""
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.stats import beta
from scipy.optimize import linprog
name='lastlabel'
rng=np.random.default_rng(91020)


def solve(P,c,gamma):
    r=1-P
    z=P*c
    g=np.sqrt(gamma)
    S=r+P*c*c
    assert z<=r+1e-12 and g>=1
    if g*c>=S:
        a=S/(S+gamma)
        t,b=c*c,1.
        mu=max(0,c*c*(1-a)**2-gamma*a*a)
    else:
        a=(r-g*z)/(r*(1+gamma)-2*g*z)
        t,b=c*g*a/(1-a),c*(1-a)/(g*a)
        mu=0.
    assert 0<=a<=1 and max(t,b)<=1+1e-8
    high=r+P*t
    low=r+P*b
    assert abs(a-high/(high+gamma*low))<1e-8
    R=(high*(1-a)**2+low*a*a)/2
    F=low*a*a/2
    J=R+(gamma-1)*F
    def dual(x):
        return (r*((1-x)**2+gamma*x*x)+2*z*(1-x)*np.sqrt(gamma*x*x+mu)-P*mu)/2
    assert abs(dual(a)-J)<1e-8 and min(dual(np.linspace(0,1,801)))>J-1e-8
    retained=np.array([[np.sqrt(P*t),np.sqrt(P*b)],[np.sqrt(r),-z/np.sqrt(r)],
                       [0,np.sqrt(max(0,r-z*z/r))]])
    assert np.max(abs(retained.T@retained-np.diag([high,low])))<1e-8
    return dict(P=P,c=c,penalty=gamma-1,a=a,t=t,b=b,mu=mu,R=R,F=F,J=J,
                sensitivity=2*np.sqrt(gamma/16+mu),relaxed=S*gamma/(2*(1+gamma)))


def grid(P,c,gamma,n):
    # Failure probability per unit vacuum mass, allowed to exceed one
    # at individual nodes. The mean constraints enforce normalization.
    d=np.linspace(-2,2,n+1)*(-np.log(c)+.8)
    x,y=c*np.exp(d),c*np.exp(-d)
    h=1-P+P*x
    l=1-P+P*y
    cost=gamma*h*l/(2*(h+gamma*l))
    p=linprog(cost,A_ub=np.array([x,y]),b_ub=[1,1],A_eq=[np.ones(len(x))],b_eq=[1],
              options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
    assert p.success and max(x@p.x,y@p.x)<1+1e-8
    return p.fun


cases=[(.5,.5),(.2,.65),(.25,1.),(.5,0.),(.5,1.),(.75,1/3),(.61,.44),(.9,.08)]
rows=[]
mesh=[]
for P,c in cases:
    for g in [1,1.01,1.1,1.2,1.25,1.5,2,3,5,10]:
        q=solve(P,c,g*g)
        rows.append(q)
        if 0<c<1:
            for n in [64,256,1024,4096,16384]:
                cost=grid(P,c,g*g,n)
                assert cost>=q['J']-1e-8
                if n==16384:
                    assert abs(cost-q['J'])<1.e-8
                mesh.append(dict(P=P,c=c,g=g,n=n,value=cost,exact=q['J'],gap=cost-q['J']))
save(name+'-data',rows)
save(name+'-mesh',mesh)
q=solve(.5,.5,4)
N=200000
eps=.003+4*np.sqrt(np.log(400)/(2*N))
power=[]
for lab,prob,score in [('refund',[.75,.25,0],[.25,0,0]),
                       ('keep',[.3125,.5,.1875],[(1-q['a'])**2,4*q['a']**2,0])]:
    for error in [0,.0001,.0005,.001,.002,.005,.01]:
        vals=rng.multinomial(N,np.r_[np.array(prob)*(1-error),error],size=20000)
        recorded=(vals@np.r_[score,4])/N
        counts,inv=np.unique(vals[:,-1],return_inverse=True)
        upper=beta.ppf(.9975,counts+1,N-counts)[inv]+1e-5
        lower=q['J']-.002-q['sensitivity']*np.sqrt(upper)
        hit=(recorded+eps<lower)
        power.append(dict(mode=lab,corrupt=error,n=N,score_upper=(recorded+eps).mean(),
                          lower=lower.mean(),power=hit.mean(),se=hit.std()/np.sqrt(len(hit))))
save(name+'-power',power)

fig,(ax,bx)=figure(name,'One unresolved optical mode can keep the final answer intact',(11,4.05))
g=np.linspace(1,2.5,201)
s=[solve(.5,.5,k*k) for k in g]
for col,key,lab in [(blue,'t','High'),(orange,'b','Low'),(green,'a','Early amount if unresolved')]:
    ax.plot(g*g-1,[x[key] for x in s],label=lab,color=col)
ax.axvline(.5625,color=gray,ls='--')
ax.set(xlabel='Penalty on final error',ylabel='Fraction of one',title='Early waves retained, by input',ylim=(0,1.04))
ax.legend(fontsize=8)
u=[solve(.5,.5,k*k) for k in np.geomspace(1,500,500)]
bx.plot([x['F'] for x in u],[x['R'] for x in u],label='Exact label retained',color=blue,lw=2)
f=np.linspace(0,.625/8,400)
bx.plot(f,((np.sqrt(.625)-np.sqrt(2*f))**2+2*f)/2,ls='--',color=gray,label='Estimate only bound')
bx.scatter(q['F'],q['R'],s=35,color=orange,label='Final error costs triple')
bx.set(xlabel='Final squared error',ylabel='Early squared error',title='The two payments compete')
bx.legend(fontsize=8)
finish(fig,name)
