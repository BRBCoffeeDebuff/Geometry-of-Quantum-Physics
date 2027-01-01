"""Two actual time slots, one-sided thermodynamic calibration and false controls."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.stats import beta,binom
name='pairprediction'
rng=np.random.default_rng(73004)
s0=np.log(4.)
h=.025
err=.00002
alpha=.0005
rows,channels,trial,power,filters=[],[],[],[],[]
def cost(s):
    k=np.exp(s+h)
    return 1+k+np.hypot(1,k)
def lower(p,s=s0):
    return np.maximum(0.,1-cost(s)*p)
def upper(k,n):
    return 1. if k==n else beta.ppf(1-alpha,k+1,n-k)
def action(kind,L,phase=0.):
    if kind=='symmetric':
        states=[(j,k-j) for k in range(L+1) for j in range(k+1)]
        N=np.array([sum(z) for z in states])
    else:
        states=[tuple(map(int,format(z,'b')[1:])) for z in range(1,2**(L+1))]
        N=np.array([len(z) for z in states])
    d=len(N)
    G=np.zeros((3*d,3*d),complex)
    for i,z in enumerate(states):
        if N[i]==L:
            continue
        for j in range(2):
            if kind=='symmetric':
                dest=list(z)
                dest[j]+=1
                out=states.index(tuple(dest))
                c=np.sqrt((z[j]+1)/(N[i]+1))*np.exp(1j*phase*z[0]*j)
            else:
                out=states.index((j,)+z)
                c=1.
            G[out,i+(j+1)*d]=c
    return expm(-.5j*np.pi*(G+G.conj().T)),N

def pair_direct(U,p):
    # Start in two labelled time slots and a purification of the thermal state.
    d=len(p)
    A=np.diag(np.sqrt(p))
    def play(i,j):
        labels=np.zeros((3,3))
        labels[i,j]=1.
        state=labels[:,:,None,None]*A
        a=np.einsum('cxiy,ijyz->cjxz',U.reshape(3,d,3,d),state)
        b=np.einsum('dxjy,cjyz->cdxz',U.reshape(3,d,3,d),a)
        assert abs(np.linalg.norm(b)-1)<1e-9
        return b[0,0]
    first,second=play(1,2),play(2,1)
    return np.array([np.linalg.norm(first-second)**2/2,np.linalg.norm(first+second)**2/2,
                     np.linalg.norm(first)**2,np.linalg.norm(second)**2])

def inspect(key,U,E,s,commuting=False):
    d=len(E)
    p=np.exp(-E)
    p/=p.sum()
    tau=np.sqrt(p)
    B,C=U[:d,d:2*d],U[:d,2*d:]
    F=np.hstack([B,C])
    x=E[:,None]-E[None,:]-s
    weights=(abs(B)**2+abs(C)**2)*p[None,:]/2
    a=weights.sum()
    delta=max(0.,1-a)
    bad=weights[x>h+1e-12].sum()
    flag=delta+bad
    # Smooth kernel and a broken sharp truncation on the same energy pairs.
    kernel=np.exp(-abs(x-h)/2)
    V=F*np.tile(kernel,2)
    k=np.exp(s+h)
    residual=F*np.tile(tau,2)-np.sqrt(k)*tau[:,None]*V
    residual2=np.linalg.norm(residual)**2/2
    assert np.linalg.norm(V,2)<=1+1e-9 and residual2<=bad+1e-9
    c=np.exp(-s-h)
    comm_bound=(1-c/2)*(1+4*c*np.sqrt(a*bad))
    if commuting:
        assert np.linalg.norm(B@C-C@B)<1e-9 and a<=comm_bound+1e-9
    W1=C@B*tau[None,:]
    W2=B@C*tau[None,:]
    direct=pair_direct(U,p)
    theory=np.array([np.linalg.norm(W1-W2)**2/2,np.linalg.norm(W1+W2)**2/2,
                       np.linalg.norm(W1)**2,np.linalg.norm(W2)**2])
    assert np.max(abs(theory-direct))<1e-9
    floor=max(0,a-(np.sqrt(bad)+np.sqrt(2*k*delta))**2)
    assert floor>=lower(flag,s)-1e-9 and min(direct[:2])>=floor-1e-9
    rows.append(dict(case=key,d=d,s=s,success=a,nonblank=delta,high=bad,flag=flag,
                     one_bit=lower(flag,s),separate=floor,minus=direct[0],plus=direct[1],
                     order12=direct[2],order21=direct[3],commuting_limit=comm_bound,
                     matrix_error=max(abs(theory-direct)),smooth_norm=np.linalg.norm(V,2),
                     filter_error=residual2,sharp_norm=np.linalg.norm(F*np.tile(x<=h,2),2)))
    return rows[-1]

def sectors(kind,L,s):
    n=np.arange(L+1)
    r=np.exp(-s)
    if kind=='ordered':
        p=(2*r)**n
        p/=p.sum()
        a=1-p[-1]
        pair=p[:-2].sum()
        return a,pair,pair,pair
    p=(n+1)*r**n
    p/=p.sum()
    a=(p[:-1]*(n[:-1]+2)/(2*(n[:-1]+1))).sum()
    # Uniform allocation between the two modes at each total occupation.
    pair=sum(p[k]*np.mean([(j+1)*(k-j+1)/((k+1)*(k+2)) for j in range(k+1)])
             for k in range(L-1))
    return a,0.,2*pair,pair

for kind in ('ordered','symmetric'):
    for L in (2,3,4):
        U,N=action(kind,L)
        for s in (s0,4.):
            item=inspect(kind,U,s*N,s,kind=='symmetric')
            theory=sectors(kind,L,s)
            assert max(abs(np.array(theory)-[item[x] for x in ('success','minus','plus','order12')]))<1e-9
        d=len(N)
        V=np.eye(d)
        V[0,0]=V[-1,-1]=np.cos(.16)
        V[0,-1]=-np.sin(.16)
        V[-1,0]=np.sin(.16)
        M=np.kron(np.eye(3),V)
        inspect(kind+'_rotated',M.T@U@M,s0*N,s0,kind=='symmetric')
        if L==3:
            for e in (.025,.2,3.,-.45):
                inspect(kind+'_offset_'+str(e),U,(s0+e)*N,s0,kind=='symmetric')
    for cap in (4,6,8,10,12,16):
        a,minus,plus,incoherent=sectors(kind,cap,s0)
        channels.append(dict(kind=kind,L=cap,flag=1-a,one_bit=lower(1-a),minus=minus,plus=plus,
                       mixed=incoherent,reset_independently=a*a))
U,N=action('symmetric',3,phase=np.pi)
inspect('phase_pi',U,s0*N,s0)
inspect('idle',np.eye(len(U)),s0*N,s0,True)
# All excited probes are transferred into more expensive receiver steps.
# A large gap suppresses occupancy of any already-filled state.
U,N=action('symmetric',3)
inspect('cold_trap',U,13*N,s0,True)
for i in range(30):
    d=5
    U,_=np.linalg.qr(rng.normal(size=(3*d,3*d))+1j*rng.normal(size=(3*d,3*d)))
    inspect('random'+str(i),U,np.sort(rng.uniform(0,6,d)),s0)
# A sharp triangular mask need not preserve norm even for a unitary.
for d in (2,4,8,16):
    I=np.arange(d)
    gap=2*(s0+h)*(I[:,None]-I[None,:])-s0
    V=np.exp(2j*np.pi*I[:,None]*I[None,:]/d)/np.sqrt(d)
    sharp=np.linalg.norm(V*(gap<=h),2)
    smooth=np.linalg.norm(V*np.exp(-abs(gap-h)/2),2)
    assert smooth<=1+1e-10
    if d==2:
        assert sharp>1
    filters.append(dict(d=d,original=np.linalg.norm(V,2),hard=sharp,cauchy=smooth))

for n in (5000,100000):
    for kind in ('ordered','symmetric'):
        a,minus,plus,incoherent=sectors(kind,8,s0)
        flags=rng.binomial(n,1-a)
        obs=rng.binomial(n,minus)
        for value,expected in [(flags,1-a),(obs,minus)]:
            assert abs(value/n-expected)<5*np.sqrt(expected*(1-expected)/n)+.0001
        hi=upper(flags,n)+err
        low=lower(hi)
        pair_high=min(1.,upper(obs,n)+.001)
        trial.append(dict(kind=kind,N=n,expected_flags=1-a,observed_flags=flags,upper=hi,
                    prediction=low,expected_minus=minus,both=obs,measured_upper=pair_high,
                    reject=int(low>pair_high),reset=a*a))
    a,minus,_,_=sectors('ordered',8,s0)
    # A prechosen sufficient event, not threshold selection from sampled counts.
    cap=int(binom.ppf(.999,n,1-a+err))
    predicted=lower(upper(cap,n)+err)
    # Largest passing count against that conservative calibration limit.
    kmax=int(binom.ppf(alpha,n,max(0.,predicted-.001)))-1
    while kmax>=0 and upper(kmax,n)+.001>=predicted:
        kmax-=1
    for idle in (0,.05,.1,.2,1):
        altered=min(1.,minus*(1-idle)+.001)
        power.append(dict(N=n,idle=idle,cal_cap=cap,guarantee=predicted,
                 pair_count_at_most=kmax,actual=minus*(1-idle),
                 conservative_joint_power=binom.cdf(cap,n,1-a+err)*binom.cdf(kmax,n,altered)))
for tag,table in [('data',rows),('sectors',channels),('filter',filters),('power',power),('trials',trial)]:
    save(name+'-'+tag,table)
fig,(ax,bx)=figure(name,'Can a single-input calibration predict what happens to a pair?',(10.7,4.15))
x=np.linspace(0,.13,400)
ax.plot(x,lower(x),lw=2,color=blue,label='Guaranteed minimum')
for kind,c,label in [('ordered',green,'Ordered memory'),('symmetric',orange,'Symmetric storage')]:
    item=next(u for u in channels if u['kind']==kind and u['L']==8)
    ax.scatter(item['flag'],item['minus'],s=52,color=c,label=label,zorder=3)
ax.set_xlabel('Single-input flag probability')
ax.set_ylabel('Probability of two blanks, minus pair')
ax.set_ylim(-.05,1.08)
ax.legend(fontsize=9)
z=[u for u in rows if u['s']==s0 and ((u['case']=='symmetric' and u['d']==10)
                     or u['case']=='phase_pi' or (u['case']=='ordered' and u['d']==15))]
for j,(tag,c,label) in enumerate([('minus',blue,'Minus pair'),('plus',orange,'Plus pair')]):
    bx.bar(np.arange(3)+(j-.5)*.31,[u[tag] for u in z],.31,label=label,color=c)
bx.set_xticks(np.arange(3),['Ordered','Symmetric','Phase flipped'])
bx.set_ylim(0,1.08)
bx.set_ylabel('Two blanks at depth three')
bx.legend(fontsize=9,ncol=2)
finish(fig,name)
