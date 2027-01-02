"""Independent times of arrival at one output and at the other three."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.special import rel_entr,ndtr,roots_legendre
from scipy.integrate import trapezoid
from fractions import Fraction as F
from itertools import combinations,product
name='twotimes'
rng=np.random.default_rng(78018)
# Two digits name the settings from the CEG list. Guard rows in the seven bases.
ray={'15':[0,0,1,0],'13':[1,1,0,0],'17':[1,-1,0,0],
     '25':[0,1,0,0],'28':[1,0,1,0],'24':[1,0,-1,0],
     '34':[1,-1,1,-1],'37':[0,0,1,1],'48':[0,1,0,-1],'78':[1,1,-1,1]}
guard={'12':[0,0,0,1],'36':[1,-1,-1,1],'46':[1,1,1,1],
       '59':[1,0,0,1],'56':[1,0,0,-1],'79':[1,1,1,-1],'89':[-1,1,1,1]}
V='1234578'
psi=np.array([0,1,-1,0])/np.sqrt(2)
def unit(v):return np.array(v)/np.linalg.norm(v)

E=sorted(ray)
L=np.array([s.split() for s in ['13 15 17 12','24 28 25 12','13 34 36 37','24 34 48 46',
       '56 15 25 59','78 79 17 37','78 28 48 89']])
U=np.array([[unit((ray|guard)[e]) for e in line] for line in L])
amp=U@psi
P=amp**2
assert np.max(abs(U@U.transpose(0,2,1)-np.eye(4)))<1e-14

ports='ABCD'
addr=dict(zip(E,'ABCDCABDCB'))
p=[F((ray[e][1]-ray[e][2])**2,2*sum(z*z for z in ray[e])) for e in E]
def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))
def rat(x):
    return F(float(x)).limit_denominator(10000)
def sub(S):
    for k in range(len(S)+1):
        yield from combinations(S,k)

M=['13','28']
free=sorted(set(E)-set(M))
def extrema(d):
    return sorted(set([(0,0),(1,1),(0,d),(d,0),(1,1-d),(1-d,1)]))
def solve(errors):
    # Joint unrotated flags arbitrary at each vertex, biases constrained by raw shifts.
    index=[(v,S) for v in V for S in sub([e for e in free if v in e])]
    A=np.array([[int(s==v) for v,S in index] for s in V])
    T=np.array([[int(e in S)*(1 if e[0]==v else -1) for v,S in index] for e in free])
    B=np.vstack([T,-T])
    b=[errors[e] for e in free]*2
    best=F(7)
    for a,h in product(*[extrema(errors[e]) for e in M]):
        pr=dict(zip('1328',a+h))
        c=[(1-pr.get(v,0))*abs(len(S)-1)+pr.get(v,0)*len(S) for v,S in index]
        lp=linprog(np.array(c,float),A_ub=B,b_ub=np.array(b,float),A_eq=A,b_eq=np.ones(7))
        assert lp.success
        x=list(map(rat,lp.x))
        y=list(map(rat,lp.eqlin.marginals))
        z=list(map(rat,lp.ineqlin.marginals))
        assert min(x)>=0 and max(z)<=0 and all(dot(r,x)==1 for r in A)
        assert all(dot(r,x)<=t for r,t in zip(B,b))
        assert all(dot(r,y)+dot(s,z)<=t for r,s,t in zip(A.T,B.T,c))
        assert sum(y)+dot(b,z)==dot(c,x)
        best=min(best,dot(c,x))
    return best
def analytic(d,r):
    # P(odd number of fixed A answers) <= r. Stress safe region.
    return max(0,min(1-d,1-r,1-d-r+2*d*r))

def wire(line):
    spare=iter(sorted(set(ports)-{addr[e] for e in line if e in E}))
    order={(addr[e] if e in E else next(spare)):e for e in line}
    return [order[k] for k in ports]
names=list(map(wire,L))
B=np.array([[unit((ray|guard)[e]) for e in line] for line in names])
P=(B@psi)**2
G=np.array([[e in guard for e in line] for line in names])
assert np.max(P[G])<1e-15
# Time unit 1 ns. Actual row pairs include one sharp 4 ps difference.
delta={e:[F(i,2500),F(1,250)] for i,e in enumerate(E)}
off=np.array([[float(delta[e][e.index(v)]) if e in E else 0 for e in line] for v,line in zip(V,names)])
cuts=[]
for d in [F(0),F(1,1000),F(1,250),F(1,16),F(1,10),F(1,8),F(1,2),F(1,100),'rows']:
    error={e:abs(x[0]-x[1]) if d=='rows' else d for e,x in delta.items()}
    D=sum(error[e] for e in free)
    r=max(error[e] for e in M)
    lower=analytic(D,r)
    opt=solve(error)
    assert lower<=opt
    cuts.append(dict(model=str(d),public_sum=D,private_max=r,min_cost_bound=lower/7,
                     relaxed=opt/7,bound_decimal=float(lower)/7,relaxed_decimal=float(opt)/7))
save(name+'-bounds',cuts)

sd=.05
jitter=.03
sigma=np.hypot(sd,jitter)
delay=np.array([1,0,0,0])[None,:]+off
def primitive(x):
    return x*ndtr(x/sigma)+sigma/np.sqrt(2*np.pi)*np.exp(-.5*(x/sigma)**2)
def analytic_gate(m):
    def cdf(t):
        return primitive(t-delay)-primitive(t-delay-1)
    return .95*P*(cdf(2+m)-cdf(-m))
def cost(hit):
    return 1-hit[~G].sum()/7
def integrate(m,beat,n):
    # Propagate time domain optical amplitudes. Integrate the known jitter kernel.
    x,w=roots_legendre(n)
    t=.55*x
    env=(2*np.pi*sd**2)**(-.25)*np.exp(-.25*(t/sd)**2)
    wave=(psi[:,None]*env).astype(complex)
    wave[2]*=np.exp(2j*np.pi*beat*t)
    intensity=abs(B@wave)**2
    s=(x[:,None]+1)/2+t
    hit=np.zeros((7,4))
    for v in range(7):
        for j in range(4):
            y=s+delay[v,j]
            gate=ndtr((2+m-y)/jitter)-ndtr((-m-y)/jitter)
            hit[v,j]=.95*.55*(w/2@ gate)@(intensity[v,j]*w)
    return hit
data,mesh,samples=[],[],[]
for m in (-.08,0,.04,.10,.15,.25):
    for beat in (0,2.5):
        ref=analytic_gate(m)
        for n in (32,64,128,256):
            q=integrate(m,beat,n)
            mesh.append(dict(margin_ns=m,beat_GHz=beat,order=n,mean_cost=cost(q),
                      max_error_if_matched=np.max(abs(q-ref)) if beat==0 else 'NA'))
        if beat==0:assert np.max(abs(q-ref))<1e-8
        if m==.25 and beat==0:photon=cost(q)
        for v,key in enumerate(V):
            data.append(dict(margin_ns=m,beat_GHz=beat,setting=key,
                        **dict(zip(ports,q[v])),blank=1-q[v].sum(),guard=q[v,G[v]].sum(),
                        cost=1-q[v,~G[v]].sum()))
        if m==.25 or m==0:
            for v,key in enumerate(V):
                n=60000
                t=rng.normal(0,sd,n)
                # Draw a port conditionally on the actual emission time.
                x=np.exp(2j*np.pi*beat*t)
                weights=abs(B[v,:,1,None]-B[v,:,2,None]*x)**2/2
                assert np.max(abs(weights.sum(0)-1))<1e-12
                loc=(rng.random(n)>np.cumsum(weights,axis=0)).sum(0)
                S=rng.random(n)
                T=1+rng.random(n)
                a=t+S+(loc==0)*(T-S)+off[v,loc]+rng.normal(0,jitter,n)
                good=(a>=-m)&(a<=2+m)&(rng.random(n)<.95)
                freq=np.bincount(np.where(good,loc,4),minlength=5)/n
                err=np.max(abs(freq-np.r_[q[v],1-q[v].sum()]))
                assert err<.015
                samples.append(dict(margin_ns=m,beat_GHz=beat,n=n,setting=key,
                    **dict(zip(ports,freq[:4])),blank=freq[4],max_error=err))
save(name+'-data',data)
save(name+'-mesh',mesh)
save(name+'-samples',samples)

ctrl=[]
def check(key,obs,target,tol=.015):
    assert abs(obs-target)<tol,(key,obs,target)
    ctrl.append(dict(control=key,estimate=obs,reference=target))
n=120000
S=rng.random(n)
T=1+rng.random(n)
check('independent targets, joint early',np.mean((S<.5)&(T<1.5)),.25)
check('independent increments, joint early',np.mean((S<.5)&(S+T-1<1)),.375)
check('first 4 ps interval',np.mean(S<.004),.004)
# A generic time-stamped classical pulse. Distinct energies identify rows locally.
pulse=unit(psi+1e-4*np.array([1,3,13,41]))
book=E+sorted(guard)
powers=np.array([(unit((ray|guard)[e])@pulse)**2 for e in book])
assert np.min(np.diff(sorted(powers)))>1e-10
# Shared clock with an odd cycle plus one fixed edge.
r=dict(zip(E,map(int,'1101101002')))
for kind in ['common_only','independent','grid','disclosed','spectral_tag']:
    cost_sum=0
    for v,line in enumerate(names):
        y=B[v]@pulse
        keys=[book[i] for i in np.argmin(abs(abs(y[:,None])**2-powers),axis=1)]
        assert keys==line
        # Common-only control: two complementary intervals in a .008 ns period.
        eta=np.zeros(4)
        half=[j for j,e in enumerate(line) if r.get(e)==1]
        if half:eta[half]=[0,.004]
        base=np.broadcast_to(S[:,None],(n,4)).copy()
        if kind!='common_only':base[:,0]=T
        if kind=='grid':base=np.floor(100*base)/100
        if kind in ['common_only','independent']:
            arrival=base+eta
            step=np.array([r.get(e,0) for e in keys])
            marks=(step==2)|((step==1)&((arrival%.008)<.004))
        else:
            # Inferring which end of a row is present gives a preassigned
            # decision for each occurrence. Timestamps suffice on the grid.
            tag=np.array([.004 if e in E and e[1]==V[v] else 0 for e in keys])
            if kind=='spectral_tag':estimate=np.broadcast_to(tag,(n,4))
            elif kind=='grid':estimate=base+tag-np.rint((base+tag)*100)/100
            else:estimate=(base+tag)-base
            marks=np.zeros((n,4),bool)
            for j,e in enumerate(keys):
                if e in E:
                    bit=[e==min(x for x in E if u in x) for u in e]
                    marks[:,j]=np.where(estimate[:,j]>.002,bit[1],bit[0])
        assert not marks[:,G[v]].any()
        cost_sum+=np.mean(abs(marks.sum(1)-1))
    check(kind+' cost',cost_sum/7,1/7 if kind=='independent' else 0)
# Mismatch between a translation and a carrier phase alone on a finite pulse.
for dt in [.004,.05,.25]:
    t=np.linspace(-1,1,8193)
    f=lambda x:(2*np.pi*sd**2)**(-.25)*np.exp(-.25*(x/sd)**2)
    check('envelope fidelity '+str(dt),trapezoid(f(t)*f(t-dt),t)**2,np.exp(-.25*(dt/sd)**2),1e-12)
save(name+'-controls',ctrl)
def div(x,q):return rel_entr(x,q)+rel_entr(1-x,1-q)
lower=float(analytic(F(8,250),F(1,250)))/7
trials=[]
for n in (2**i for i in range(11,16)):
    a=lower/2-.005
    b=photon/2+.005
    k=max(j for j in range(int(2*n*a)+1) if n*div(j/(2*n),a)>=np.log(1000))
    risk=np.exp(-n*div(k/(2*n),a))
    power=1-np.exp(-n*div((k+1)/(2*n),b))
    trials.append(dict(n=n,wave_lower=lower,photon=photon,protected_low=2*a,protected_high=2*b,
         cutoff=k,risk=risk,power=power))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Two independent arrival times need coordinated delay lines',(11,4.1))
for t,c,y,label in [(0,blue,1,'B, C, D'),(1,orange,0,'A')]:
    a.plot([t,t+1],[y,y],lw=14,color=c,solid_capstyle='butt')
    a.text(t+.5,y+.13,label,ha='center',color=c,weight='bold')
a.axvspan(-.25,2.25,color=green,alpha=.085)
a.set(xlim=(-.38,2.38),ylim=(-.45,1.58),yticks=[],xticks=[-.25,0,.5,1,1.5,2,2.25],
      title='Arrival ranges before pulse spread',xlabel='Time from nominal launch (ns)')
a.annotate('',xy=(1.7,.32),xytext=(.39,.32),arrowprops={'arrowstyle':'<->','color':gray})
a.text(1.045,.42,'Extra delay to A',ha='center',color=gray)
for beat,c,lab in [(0,blue,'Matched'),(2.5,orange,'2.5 GHz mismatch')]:
    margin=sorted(set(r['margin_ns'] for r in data))
    avg=[np.mean([r['cost'] for r in data if r['margin_ns']==m and r['beat_GHz']==beat]) for m in margin]
    b.plot(np.array(margin)*1000,100*np.array(avg),'.-',color=c,label=lab,lw=2,ms=8)
b.axhline(100*lower,color=gray,ls='--',label='Wave lower bound')
b.set(title='Cost per hundred launches',xlabel='Extra gate time at each end (ps)',ylim=(0,22))
b.legend(fontsize=9)
finish(fig,name)
