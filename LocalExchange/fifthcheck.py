"""Extra angular coefficient. The design search only uses rational bounds, not random outcomes."""
from common import np,save,figure,finish,blue,green,orange,gray
from fractions import Fraction as Q
from math import exp,ceil,pi,sqrt
from scipy.special import roots_legendre,eval_legendre
name='fifthcheck'
def f(a):return a*(5*a*a-3)/2
def p(a):return a*(63*a**4-70*a*a+15)/8
def g(b):return 7*b*(5*b-4)/8
def q(b):return 11*b*(8-28*b+21*b*b)/16
def bound(a,l,k):
    b=2*l/(3*a)
    return f(a)*g(b)+k*p(a)*q(b)
# Exact box checks, rational constants. The derivatives of these polynomials have fixed sign here.
a0,a1=Q(794,1000),Q(806,1000)
l0,l1=Q(991,1000),Q(1009,1000)
b0,b1=2*l0/(3*a1),2*l1/(3*a0)
k=Q(3,100)
assert b0>Q(819,1000) and b1<Q(848,1000)
assert f(a0)>Q(60,1000) and g(b0)>Q(70,1000)
assert p(a1)<0 and p(a0)>-Q(41,100) and q(b1)<0 and q(b0)>-Q(48,100)
assert 63*(1+3*a1*a1-2*a0**3/(1+2*a1))/20-Q(7,2)<Q(46,10)
assert 11*(42*b0-28)/70>0 and 11*(42*b1-7)/70<Q(45,10)
assert g(b0)>k*Q(48,100)*Q(46,10)
assert f(a0)>k*Q(41,100)*Q(45,10)
# Confirm p',q' positive and the score derivative in b positive via endpoint bounds.
assert 315*a0**4-210*a1**2+15>0
assert 8-56*b0+63*b0*b0>0 and 11*(8-56*b1+63*b1*b1)/16<5
assert f(a0)*7*(10*b0-4)/8>k*Q(41,100)*5
assert 43659*Q(1,6400)+6237/(1280*a0**4)<20
assert 43659*a0/1600+4893/(320*a1**3)>50
assert 6237*a1**2/400- Q(1631,80)<-10
cert=[]
for weight in [Q(0),k]:
    for a in [a0,Q(4,5),a1]:
        for l in [l0,Q(1),l1]:
            x=bound(a,l,weight)
            cert.append(dict(k=float(weight),A=float(a),L=float(l),score=float(x),fraction=str(x)))
save(name+'-data',cert)
# Same planning rules for both coefficients. Lower and upper tails each charged exp(-7).
def bernstein(var,cap,r):
    return ceil(14*(var+2*cap*r/3)/r**2)
plan=[];pick=[]
for weight in [Q(0),k]:
    options=[]
    for i in range(1,7):
        for j in range(3,10):
            da=Q(i,1000);dl=Q(j,1000)
            low=min(bound(Q(4,5)+s*da,1-dl,weight) for s in [-1,1])
            rA=da/2-Q(15,100000);rL=dl/2-Q(35,100000)
            rS=low/2-Q(75,100000)-weight/600
            assert min(rA,rL,rS)>0
            nA=ceil(14/rA**2)
            nL=bernstein(Q(3),Q(3),rL)
            nS=bernstein(7+11*weight**2,7+11*weight,rS)
            size=nA+max(nL,nS)
            options.append(dict(k=float(weight),boxA=float(da),boxL=float(dl),threshold=float(low/2),
                      radius_A=float(rA),radius_L=float(rL),radius_S=float(rS),
                      nA=nA,nL=nL,nS=nS,nY=max(nL,nS),total=size,alpha=5*exp(-7)))
    pick.append(min(options,key=lambda row:row['total']))
    plan+=options
save(name+'-plans',plan)
save(name+'-chosen',pick)
# Independently chosen pairs of input and threshold laws. Each is a two-point mean-preserving spread.
rng=np.random.default_rng(79014)
m=80000
a=rng.uniform(.794,.806,m);l=rng.uniform(.991,1.009,m)
b=2*l/(3*a)
def mix(mean,lo):
    left=rng.uniform(lo,mean)
    right=rng.uniform(mean,1.)
    w=(right-mean)/(right-left)
    return lambda fn:w*fn(left)+(1-w)*fn(right)
src=mix(a,-1)
det=mix(b,0)
checks=[]
for c in [0.,.03,.1,-.03]:
    values=src(f)*det(g)+c*src(p)*det(q)
    slack=values-bound(a,l,c)
    i=slack.argmin()
    if c in [0.,.03]:assert min(slack)>-1.e-12
    if c==.1:assert min(slack)<-.001
    checks.append(dict(k=c,number=m,minimum_slack=slack[i],fail_count=int((slack<0).sum()),
           A=a[i],L=l[i],score=values[i],ring=bound(a[i],l[i],c)))
save(name+'-mixtures',checks)
# A direct ring with fixed threshold magnitude. No moment formula used to obtain angular rates.
rows=[]
for n in [80,300,1100,3000]:
    z,w=roots_legendre(n)
    for A,L in [(.794,.991),(.806,.991),(.8,1.),(.79641,1.0016)]:
        t=sqrt(1-2*L/(3*A))
        d=np.sqrt((1-A*A)*(1-z*z))
        signed=sum(np.arccos(np.clip((T-A*z)/d,-1,1))/pi for T in [t,-t])-1
        Y=0.5*w*signed
        h=Y@(-7*eval_legendre(3,z)+.33*eval_legendre(5,z))
        x=bound(A,L,.03)
        if n==3000:assert abs(h-x)<.001
        rows.append(dict(order=n,A=A,L=L,score=h,ring=x,gap=abs(h-x)))
save(name+'-angular',rows)
n=700000;trials=[]
for case in ['ring','correlated flag','partial degree','projective']:
    z=rng.uniform(-1,1,n)
    u=np.full(n,.8)
    threshold=rng.choice([-1,1],n)*sqrt(1/6)
    rho=1.
    if case=='correlated flag':
        m1=rng.random(n)<.6
        u=np.where(m1,np.sqrt(rng.random(n)),1.)
        threshold=np.where(m1,0.,rng.uniform(-1,1,n))
    if case=='partial degree':
        rho=.8;u[:]=1.;threshold=rng.uniform(-rho,rho,n)
    t=rho*(u*z+np.sqrt((1-u*u)*(1-z*z))*np.cos(rng.uniform(-pi,pi,n)))
    yes=t>threshold if case!='projective' else z>rng.uniform(-1,1,n)
    y=yes.astype(float)*2-1
    D=7*eval_legendre(3,z)*y
    D5=11*eval_legendre(5,z)*y
    S=-D+.03*D5
    val=bound(.8,1.,.03) if case=='ring' else 0.
    assert abs(np.mean(3*z*y)-1)<.025 and abs(S.mean()-val)<.025
    trials.append(dict(case=case,n=n,slope=np.mean(3*z*y),D=D.mean(),D5=D5.mean(),S=S.mean(),
              theory=val,se=S.std(ddof=1)/sqrt(n)))
save(name+'-trials',trials)
fig,(ax,bx)=figure(name,'One more angular term costs no extra reading',(11.6,4.2))
u=np.linspace(.794,.806,501)
for c,col,t in [(0,gray,'Cubic only'),(.03,blue,'Cubic and fifth')]:
    ax.plot(u,bound(u,1,c),color=col,lw=2,label=t)
    ax.fill_between(u,bound(u,.991,c),bound(u,1.009,c),color=col,alpha=.15)
ax.set(title='Lower bound across the slope tolerance',xlabel='Mean forward polarization',
      ylabel='Required score',ylim=(0,.021))
ax.legend(fontsize=8.5,loc='lower center',ncol=2)
N1=np.array([r['nA'] for r in pick])/1e6
N2=np.array([r['nY'] for r in pick])/1e6
bx.barh([1,0],N1,color=green,height=.52,label='Polarization')
bx.barh([1,0],N2,left=N1,color=blue,height=.52,label='Binary records')
for i,n in enumerate(N1+N2):bx.text(n+.2,1-i,'%.2f M'%n,va='center',fontsize=9)
bx.set(title='Same confidence rule for both scores',yticks=[1,0],yticklabels=['Cubic','With fifth'],
       xlim=(0,1.23*max(N1+N2)),ylim=(-.8,1.5),xlabel='Planned launches (millions)')
bx.legend(loc='lower right',fontsize=8.5,ncol=2)
finish(fig,name)
