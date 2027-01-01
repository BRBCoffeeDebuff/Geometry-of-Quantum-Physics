"""Count the size of a mistake. All trials have four flags."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from scipy.special import rel_entr
from scipy.stats import binom
from fractions import Fraction as F
from itertools import combinations,product
name='threecounts'
rng=np.random.default_rng(78017)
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
def local(mask,double,t=F(2)):
    private=list(mask)
    free=[e for e in E if e not in private]
    opt=F(100)
    for on in sub(private):
        A=[]; c=[]
        for v in V:
            ones=[e for e in on if v in e]
            for S in sub([e for e in free if v in e]):
                reported=ones+list(S)
                c.append([1,0,1,t if v in double else 1][len(reported)])
                A.append([int(v==j) for j in V]+[int(e in S)*(1 if e[0]==v else -1) for e in free])
        b=[1]*7+[0]*len(free)
        mat=np.array(A)
        lp=linprog(np.array(c,float),A_eq=mat.T,b_eq=b)
        assert lp.success
        x=list(map(rat,lp.x))
        y=list(map(rat,lp.eqlin.marginals))
        assert min(x)>=0 and [dot(row,x) for row in zip(*A)]==b
        assert all(dot(row,y)<=a for row,a in zip(A,c)) and dot(b,y)==dot(c,x)
        opt=min(opt,dot(c,x))
    return opt


# Each candidate counterexample is a precomputed table of twice the firing rates.
# Half-rate entries use only the shared random phase, never A's private phase.
example={'1':'2111100011','2':'0111121100','3':'2000201111',
         '4':'0111101120','7':'0020201111','8':'0200021111',
         'common':'1101101002'}
costs=[F(1),F(5,4),F(3,2),F(2),F(7,4)]
rows=[]
for D in sub('123478'):
    q=local(M,D)
    assert q==(1 if len(D)==6 else F(1,2))
    rows.append(dict(double=''.join(D) or '-',min_cost=q/7,
                 worst_site=next((v for v in '123478' if v not in D),'all_equal')))
assert local([],V)==0
save(name+'-data',rows)
weights=[]
for c in costs:
    q=local(M,V,c)
    assert q==c/2
    weights.append(dict(triple=c,mean_wave=q/7,photon_95=.05,required_efficiency=1-q/7))
save(name+'-weights',weights)
def wire(line):
    vacant=iter(sorted(set(ports)-{addr[e] for e in line if e in E}))
    order={(addr[e] if e in E else next(vacant)):e for e in line}
    return [order[k] for k in ports]
names=list(map(wire,L))
B=np.array([[unit((ray|guard)[e]) for e in line] for line in names])
book=E+sorted(guard)
pulse=unit(psi+1e-4*np.array([1,3,13,41]))
power=np.array([(unit((ray|guard)[e])@pulse)**2 for e in book])
assert np.min(np.diff(sorted(power)))>1e-10
K=4096
deck=[set(s.split()) for s in ['25 34 78','25 37 48','15 34 78','15 37 48','15 24 78',
      '17 25 48','13 25 78','15 28 37','13 24 78','13 24 78','15 28 34','15 28 34',
      '17 25 34','17 25 34']]
for e,pr in zip(E,p):
    assert sum(e in r for r in deck)==12*pr
assert all(len(set(''.join(r)))==6 for r in deck)
programs=np.array([[e in r for e in book] for r in deck])
samples,mesh,witness=[],[],[]
for v,line in enumerate(names):
    z=B[v]@pulse
    def idx(a):
        j=np.argmin(abs(abs(a[0])[:,None]**2-power),axis=1)
        assert max(abs(abs(a)**2-power[j]).flat)<1e-12
        return j
    def count(f):
        return np.bincount(f.astype(int)@(1<<np.arange(4)),minlength=16)/len(f)
    def penalty(i):
        k=format(i,'04b')[::-1]
        n=sum(t=='1' and e in E for t,e in zip(k,line))
        g=any(t=='1' and e in guard for t,e in zip(k,line))
        return max(abs(n-1),int(g))
    for goal,digits in list(example.items())+[('deck','')]:
        r=dict(zip(E,map(int,digits)))
        phi=np.zeros(4)
        peak=goal==V[v]
        if digits:
            if goal!='common':assert all(r[e] in (0,2) for e in M)
            half=[k for k,e in enumerate(line) if r.get(e)==1]
            if half:phi[half]=[1,1] if peak else [1,-1]
            target=np.zeros(16)
            for side in (1,-1):
                yes=[r.get(e)==2 or t*side>0 for e,t in zip(line,phi)]
                assert sum(yes)==(3 if peak and side==1 else 1)
                target[sum(2**k for k,t in enumerate(yes) if t)]+=.5
            action=np.array([r.get(e,0) for e in book])
            witness.append(dict(goal=goal,setting=V[v],twice_rates=digits,
                   **dict(zip(ports,line)),**dict(zip(['sign_'+x for x in ports],phi.astype(int)))))
        else:
            target=np.zeros(16)
            target[0]=1/7
            target[1<<np.arange(4)]=(B[v]@psi)**2*6/7
        def shoot(n,random=False):
            t=rng.random(n)*2*np.pi if random else (np.arange(n)+.183)*2*np.pi/(K*n)
            angles=t[:,None]+np.pi*phi/(2*K)
            if goal!='common':angles[:,0]+=rng.random(n)*2*np.pi
            a=np.exp(1j*angles)*z
            ids=idx(a)
            if not digits:
                return count(programs[rng.integers(14,size=n)][:,ids] if random else programs[:,ids])
            step=action[ids]
            return count((step==2)|((step==1)&(np.sin(K*np.angle(a))>0)))
        for n in [16,256,1024]:
            err=max(abs(shoot(n)-target))
            assert err<1e-9
            mesh.append(dict(goal=goal,setting=V[v],cells=n,error=err))
        q=shoot(50000,True)
        assert max(abs(q-target))<.015
        for i in range(16):
            if target[i] or q[i]:
                samples.append(dict(goal=goal,setting=V[v],ABCD=format(i,'04b')[::-1],
                    exact=target[i],frequency=q[i],cost=penalty(i),
                    first_only=0 if i else 1))
save(name+'-samples',samples)
save(name+'-witness',witness)
save(name+'-mesh',mesh)
def div(x,q):
    return rel_entr(x,q)+rel_entr(1-x,1-q)
def trial(n,missing,extra):
    # Normalize cost by 2 before applying the exponential bound.
    low=(2-missing)/28-.005-extra
    high=.025+.005+extra
    assert low>high
    k=max([-1]+[j for j in range(int(2*n*low)+1) if n*div(j/(2*n),low)>=np.log(1000)])
    assert k>=0
    risk=np.exp(-n*div(k/(2*n),low))
    bound=1-np.exp(-n*div((k+1)/(2*n),high)) if k+1>high*2*n else 0
    return dict(n=n,miss=missing,extra_tv=extra,lower=2*low,upper=2*high,
         k=k,risk=risk,power=bound,endpoint_null=binom.cdf(k//2,n,low),
         endpoint_power=binom.cdf(k//2,n,high))
design=[trial(2**i,0,0) for i in range(11,16)]
save(name+'-trials',design)
n=next(r['n'] for r in design if r['power']>=.99)
stress=[trial(n,r,0) for r in [0,.1,.25,.5,.75,1]]+[trial(n,0,r) for r in [.001,.002,.005,.01,.015]]
save(name+'-stress',stress)
fig,(a,b)=figure(name,'What is lost when three reports look like two?',(10.7,4.1))
a.bar([0,1,2,3],[1,0,1,2],color=[blue,green,blue,orange])
a.text(1,.08,'No error',color=green,ha='center')
a.axhline(1,color=gray,ls='--',lw=1)
a.set(xticks=range(4),yticks=[0,1,2],ylim=(0,2.2),xlabel='Supported reports in a gate',ylabel='Cost',
      title='Retain the extra report')
x=np.linspace(0,1,101)
b.plot(x,100*((2-x)/14-.01),lw=2.5,color=blue,label='Wave lower bound')
b.axhline(6,color=orange,lw=2.5,label='Photon upper bound')
b.set(xlim=(0,1),ylim=(0,15),xlabel='Fraction of triples reduced to a double',
      ylabel='Cost per 100 launches',title='With the specified fault allowances')
b.legend(loc='lower left')
finish(fig,name)
