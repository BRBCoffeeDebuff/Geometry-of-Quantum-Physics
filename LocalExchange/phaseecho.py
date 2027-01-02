"""91M. A continuous-time certificate with four reference times."""
from common import np, save, figure, finish, blue, green, orange, gray
from math import factorial, ceil, log
from fractions import Fraction as Q
from scipy.linalg import hadamard
from scipy.stats import binom
from scipy.optimize import root
name='phaseecho'
rng=np.random.default_rng(91013)
R=[547,1550,1750,2753]  # units of 1/2000
W=[2,1,1,2]
S=[(1200,1300),(1000,1100),(2200,2300)]
ref=np.array(R)/2000
wt=np.array(W)/sum(W)


def k(x):
    return np.cos(np.pi*np.minimum(.5,abs(x)))**2


def balance(z):
    r,u=z
    return np.diff(k(np.array([.15,.5,.65])[:,None]-[r,.775,.875,1.65-r])@[1,u,u,1])


proposal=root(balance,[.28,.49],tol=1e-12).x
assert max(abs(balance(proposal)))<1e-8
save(name+'-design',[dict(trial_r=proposal[0],trial_u=proposal[1],r=ref[0],u=.5)])


# Directed lower bounds on K. On [0,pi], cos decreases.
scale=10**11
pi_hi=Q(314159265359,10**11)
pi_lo=Q(314159265358,10**11)


def series(x,odd):
    return sum((-1)**i*x**(2*i+odd)/factorial(2*i+odd) for i in range(10))


def kernel(u):
    x=2*pi_hi*u
    return 0 if x>=pi_lo else max(0,int(scale*(1+series(x,0))/2))


assert series(pi_hi*Q(753,2000),0)>Q(37,100)
assert series(pi_lo*Q(293,1000),1)>Q(79,100)
for step,w in [(16,2),(32,1)]:
    assert Q(w,6)*Q(37,100)*Q(79,100)*series(pi_lo*Q(step,1000),1)>Q(45,10000)
assert series(pi_hi*Q(347,2000),0)-2*pi_hi*Q(8,100)>Q(34,100)


def certify(n):
    # Subdivide every 1/2000 unit into n pieces. Keep two endpoint
    # copies per cell so the price need not be continuous at a window.
    den=2000*n
    tab=[kernel(Q(i,den)) for i in range(den//2+1)]
    vv=[sum(w*tab[min(abs(i-n*r),den//2)] for r,w in zip(R,W))
        for i in range(3304*n+1)]
    prices=[]
    need=2400*n
    error=pi_hi**2/(4*den**2)
    for j,(a,b) in enumerate([(0,0)]+S):
        costs=[]
        for i in range(3304*n):
            extra=(6*scale*45//10000) if a*n<=i<b*n else 0
            costs.extend([vv[i]+extra,vv[i+1]+extra])
        for stop in [3300,3301,3302,3304]:
            cheap=sorted(costs[:2*stop*n])[:need]
            cert=Q(sum(cheap),need*scale*6)-error
            if stop==3300 and j:
                assert cert>Q(1001,4000)
            prices.append(dict(cells_per_cycle=den,duration=stop/2000,window=j,
                               guaranteed=float(cert),error=float(error),
                               numerator=cert.numerator,denominator=cert.denominator))
    return prices


proof=[r for n in (1,2,4) for r in certify(n)]
save(name+'-data',proof)
g=.00025
N=ceil(8*log(200)/g**2)
limit=.25+.75*g-np.sqrt(log(200)/(2*N))
count=ceil(limit*N)-1
power=[]
for val in [.25,.25+g]:
    for eta in [1,.99995,.9999,.999,.99]:
        scored=1-(1-val)*eta
        power.append(dict(ideal=val,eta=eta,scored=scored,n=N,critical=count,
                          boundary=limit,power=binom.cdf(count,N,scored)))
save(name+'-power',power)


def check(z,qs,p,kind,j):
    B=(qs.T*p)@qs.conj()
    v=np.einsum('ij,jk,ik->i',z.conj(),B,z).real@wt
    direct=abs(qs@z.conj().T)**2@wt
    err=abs(p@direct-v)
    assert err<1e-8
    if kind!='jump':
        assert v>=.25+g
    return dict(kind=kind,trial=j,probability=v,gram_error=np.max(abs(4*B-np.eye(4))),
                numerical_error=err)


rows=[]
nodes,w=np.polynomial.legendre.leggauss(16)
edges=np.linspace(0,1.65,34)
t=np.ravel(edges[:-1,None]+.025*(1+nodes))
for j in range(300):
    rates=rng.uniform(-.5,.5,(33,4))
    rates/=np.ptp(rates,axis=1)[:,None]
    lifts=np.vstack([np.zeros(4),np.cumsum(.05*rates,axis=0)])
    p=rng.uniform(0,1,33)
    p/=p.sum()
    p=.8*p+.2/33
    assert max(p)<=.05/.6

    def signals(x):
        return np.exp(2j*np.pi*np.column_stack([np.interp(x,edges,row) for row in lifts.T]))/2

    rows.append(check(signals(ref),signals(t),np.kron(p,w/2),'ramp',j))
t=np.ravel(np.arange(4)[:,None]/2+.075*(1+nodes))
p=np.tile(w/8,4)
z=lambda x: np.exp(2j*np.pi*np.outer(x,[-.5,-.5,.5,.5]))/2
rows.append(check(z(ref),z(t),p,'two_groups',300))
rows.append(check(hadamard(4)/2,np.repeat(hadamard(4)/2,len(w),axis=0),p,'jump',301))
assert abs(rows[-2]['probability']-.5)<1e-8 and abs(rows[-1]['probability']-.25)<1e-8
save(name+'-checks',rows)

fig,(ax,bx)=figure(name,'A short turn can force a later return',(10.6,3.9))
for j,(r,(a,b),col) in enumerate(zip(ref[[0,2,1]],S,[blue,green,orange])):
    a,b=a/2000,b/2000
    ax.plot([r,(a+b)/2],[3-j]*2,c=col,lw=3)
    ax.plot([a,b],[3-j]*2,c=col,lw=12,solid_capstyle='butt')
    ax.scatter(r,3-j,color=col,s=55)
ax.plot([ref[0],1.125],[0,0],ls='--',color=gray)
ax.set(yticks=[0,1,2,3],yticklabels=['Long return','Third','Second','First'],
       ylim=(-.6,3.6),xlabel='Time in cycles',title='Each dot tests one window',xlim=(.2,1.21))
for j,col in enumerate([blue,green,orange],1):
    rr=[r for r in proof if r['cells_per_cycle']==8000 and r['window']==j]
    bx.plot([(r['duration']-1.65)*1e3 for r in rr],[(r['guaranteed']-.25)*1e6 for r in rr],
            'o-',color=col,label='Window '+str(j))
bx.axhline(0,color=gray,lw=1)
bx.set(xlabel='Extra time beyond 1.65 (thousandths of a cycle)',
       ylabel='Extra returns per million',title='Take the lowest of the three bounds')
bx.legend(fontsize=8)
finish(fig,name)
