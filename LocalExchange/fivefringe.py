"""66L. Rational verification independent of the search for the witness."""
from fractions import Fraction as F
from math import factorial
from common import np,save,figure,finish,orange,blue,gray,green
from scipy.optimize import linprog
rng=np.random.default_rng(66012)


def basis(x):
    arg=2*np.pi*np.outer(x,np.arange(1,5))
    return np.column_stack((np.ones(len(x)),np.cos(arg),np.sin(arg)))


def opt(n):
    x=np.arange(n)/n
    G=basis(x).T
    H=np.vstack([np.hstack([G,G]),np.r_[np.ones(n),np.zeros(n)]])
    a=np.r_[x,np.zeros(n)]
    target=np.r_[np.cos(2*np.pi*(x-.2)),np.zeros(n)]
    r=linprog(target,A_ub=a[None,:],b_ub=[.13],A_eq=H,b_eq=np.r_[1.,np.zeros(8),.6],
              method='highs',options={'dual_feasibility_tolerance':1.e-10})
    assert r.success
    return r.fun,r.eqlin.marginals,-r.ineqlin.marginals[0]

coeff=[-56,-83,-51,-26,-13,-19,-20,-9,-2]
Q=[F(v,100) for v in coeff]
lam,rho=F(258,100),F(569,100)


def trig(a,parity):
    t=(a+F(1,2))%1-F(1,2)
    z=2*F(314159265359,10**11)*t
    return sum((-1)**(j//2)*z**j/factorial(j) for j in range(parity,21,2))


def verify(n):
    # Exact rational arithmetic through the last comparison at all nodes.
    M=[F(-100),F(-100)]
    for j in range(n+1):
        x=F(j,n)
        val=Q[0]+sum(Q[k+4*r]*trig(k*x,r) for k in range(1,5) for r in (0,1))
        M[0]=max(M[0],val)
        M[1]=max(M[1],val+lam-rho*x-trig(x-F(1,5),0))
    curv=40*(1+sum(k*k*abs(Q[k+4*r]) for k in range(1,5) for r in (0,1)))
    eps=F(1,10**7)+curv/(8*n*n)
    return dict(nodes=n+1,failure_grid=float(M[0]),success_grid=float(M[1]),
                allowance=float(eps),passed=int(max(M)+eps<0))


checks=[verify(n) for n in [32,64,128]]
assert checks[-1]['passed']
save('fivefringe-check',checks)
floor=2*(Q[0]+lam*F(598,1000)-rho*F(13,100)-F(1,500)*(sum(abs(w) for w in Q[1:])+F(602,1000)))
assert floor==F(474952,1000000)
data=[]
for n in (50,100,200,400,800,1600):
    val,coef,slope=opt(n)
    data.append(dict(n=n,contrast=2*val,lambda_grid=coef[-1],rho_grid=slope,certified=float(floor)))
save('fivefringe-data',data)

trials=[]
j=np.repeat(np.arange(5),4000)
x=j/5+np.tile((np.arange(4000)+.5)/200000,5)
for label,q in [('low bands',(j<3).astype(float)),('uniform',np.full(len(j),.60))]:
    rates=[]
    for sign in (1,-1):
        f=1+sign*np.exp(2j*np.pi*(x-.20))
        f/=np.linalg.norm(f)
        rates.append(np.linalg.norm(f*np.sqrt(q))**2)
    a,b=rng.binomial(12000,rates)
    analytic=.4*(1+2*np.cos(2*np.pi/5))*np.sinc(.02)*np.cos(.02*np.pi) if label=='low bands' else 0.
    assert abs(rates[0]-rates[1]-analytic)<1.e-9
    trials.append(dict(case=label,p=np.mean(q),energy=np.mean(q*x),plus=rates[0],minus=rates[1],
                       expected=analytic,plus_count=a,minus_count=b,observed=(int(a)-int(b))/12000))
save('fivefringe-trials',trials)
fig,(a,b)=figure('fivefringe','Four calibrated delays force a phase response when little energy escapes')
u=np.linspace(0,1,1001)
v=basis(u)@(np.array(coeff)/100)
a.plot(u,-v,color=blue,label='No mark')
a.plot(u,np.cos(2*np.pi*(u-.2))-v-2.58+5.69*u,color=orange,label='Mark')
a.axhline(0,lw=.8,c=gray)
a.set(xlabel='Wrapped phase in turns',ylabel='Margin in each pointwise bound')
a.legend(fontsize=8)
b.bar([0,1],[r['expected'] for r in trials],color=[blue,orange],width=.54)
b.axhline(float(floor),c=green,ls='--',label='Certified lower limit')
b.axhline(.25,c=gray,ls=':',label='Rejection threshold')
b.set(xlim=(-.6,1.6),xticks=[0,1],xticklabels=['Low bands','Excess energy'],ylim=(-.025,.87),
      ylabel='Difference in mark probabilities')
b.legend(fontsize=8)
finish(fig,'fivefringe')
