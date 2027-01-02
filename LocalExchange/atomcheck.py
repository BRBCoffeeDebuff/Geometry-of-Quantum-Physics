"""Randomized Jaynes-Cummings work and a state-distance certificate."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.special import roots_hermitenorm

name='atomcheck'
rng=np.random.default_rng(72025)
rows, controls, trials, hiding=[],[],[],[]
noise=.1
bias=.005
w1=-np.expm1(-2)/2

def weight(n):
    return -np.expm1(-2*n)/2

def factor(s):
    return (1+np.exp(-s))/(2*w1*(1-np.exp(-s/2))**2)

def thermal(E):
    w=np.exp(-E)
    return w/w.sum()

def sample(key,E,s,mean,variance,mid):
    levels,h=E.shape
    for size in (5000,500000):
        indices=rng.choice(E.size,size,p=thermal(E).ravel())
        n,b=indices//h,indices%h
        a=(rng.random(size)<1/(1+np.exp(s))).astype(int)
        t=rng.normal(size=size)
        flip=(rng.random(size)<np.sin(t*np.sqrt(n+a))**2)&(n+a<levels)
        final=n+flip*(2*a-1)
        records=E[final,b]-E[n,b]+s*(n-final)+rng.normal(scale=noise,size=size)
        se=np.sqrt((variance+noise**2)/size)
        assert abs(records.mean()-mean)<5*se+.0001
        m=abs(mean-mid)-bias if mid is not None else 0
        trials.append(dict(case=key,n=size,mean=mean,estimate=records.mean(),se=se,
            midpoint=mid if m else '',bias=bias,sd_meter=noise,
            risk_bound=(se/m)**2 if m else '',
            required=int((variance+noise**2)/(.001*m*m))+1 if m else ''))

def direct(key,E,s,angle):
    d,h=E.shape
    size=E.size
    I=np.eye(size)
    H0=np.diag(E.ravel())
    change=I.copy()
    if angle:
        for n in range(0,d-2,2):
            a,b=n*h,(n+1)*h+1
            change[np.ix_([a,b],[a,b])]=[[np.cos(angle),-np.sin(angle)],
                                       [np.sin(angle),np.cos(angle)]]
    H=change@H0@change.T
    A=change@np.diag(np.sqrt(thermal(E).ravel()))@change.T
    rho=A@A
    atom=np.diag(thermal(np.array([0.,s])))
    B=np.kron(H,np.eye(2))+np.kron(I,np.diag([0.,s]))
    R=np.kron(rho,atom)
    b=np.kron(np.diag(np.sqrt(np.arange(1,d)),1),np.eye(h))
    C=np.kron(b,[[0.,0.],[1.,0.]])
    V=C+C.T
    v,Q=np.linalg.eigh(V)
    wave=v[:,None]-v[None,:]
    terms=(Q.T@R@Q)*(Q.T@B@Q).T
    exact=(terms*np.expm1(-wave**2/2)).sum()
    probe=.83
    U=expm(-1j*probe*V)
    test=np.trace(B@(U@R@U.conj().T-R)).real
    assert abs(test-(terms*(np.cos(probe*wave)-1)).sum())<1e-10
    fixed=(terms*(np.cos(np.pi*wave)-1)).sum()
    tau=thermal(s*np.arange(d))
    D=np.einsum(
        'n,nanb->ab',np.sqrt(tau),A.reshape(d,h,d,h))
    norm2=(D**2).sum()
    state=np.kron(np.diag(tau),D@D/norm2)
    trace_dist=np.abs(np.linalg.eigvalsh(rho-state)).sum()/2
    residual=1-norm2
    assert trace_dist**2<=residual+1e-9 and residual<=exact*factor(s)+1e-9
    for order in (16,32,64,128):
        t,w=roots_hermitenorm(order)
        avg=sum(p*(terms*(np.cos(x*wave)-1)).sum() for x,p in zip(t,w))/np.sqrt(2*np.pi)
        controls.append(dict(case=key,d=d,h=h,rotation=angle,work=exact,order=order,
            quadrature=avg,quad_error=abs(avg-exact),fixed_pi=fixed,trace_distance=trace_dist,
            squared_projection_error=residual,work_bound_squared=exact*factor(s),
            clock_commutator=np.linalg.norm((np.repeat(np.arange(d),h)[:,None]-
                   np.repeat(np.arange(d),h)[None,:])*rho)))
    if d==48:
        assert abs(avg-exact)<1e-7
    return exact

def sparse(key,E,s,mid):
    d,h=E.shape
    p=thermal(E)
    g=1/(1+np.exp(-s))
    diff=E[1:]-E[:-1]-s
    up=p[:-1]*(1-g)
    down=p[1:]*g
    mix=weight(np.arange(1,d)[:,None])
    flow=(up-down)*mix
    mean=(flow*diff).sum()
    variance=((up+down)*mix*diff**2).sum()-mean**2
    dpi=((up-down)*diff*np.sin(np.pi*np.sqrt(np.arange(1,d)[:,None]))**2).sum()
    check=direct(key,E,s,0)
    assert abs(check-mean)<1e-10
    rows.append(dict(case=key,d=d,h=h,s=s,work=mean,work_sd=np.sqrt(variance),
         fixed_pi=dpi,reference_excitation_change=-flow.sum(),direct=check,
         trace_bound=np.sqrt(max(0,factor(s)*mean)),coefficient=factor(s)))
    if d==48:
        sample(key,E,s,mean,variance,mid)

s=1.
mid=.8*w1*(1-np.exp(-.8))*np.exp(-1)/(1+np.exp(-1))/(1+np.exp(-.8)/np.expm1(1))/2
for d in (12,24,48):
    n=np.arange(d)[:,None]
    sparse('common',s*n,s,mid)
    sparse('step',s*n+.8*(n>0),s,mid)
    sh=np.log(2.)
    E=sh*n+np.log(9.)*((n+np.arange(2))%2)
    sparse('switch',E,sh,None)
    H=s*n+np.log(3.)*np.arange(2)
    direct('coherent',H,s,.19)
    if d==48:
        assert abs(rows[-2]['work']-2*mid)<1e-7

# p_n proportional to exp(-|n-M|). Only n<=M contributes to work.
# Keep the top 64 contributing edges, normalizing against the infinite law.
prev,k=0,1
for _ in range(11):
    M=k*k
    j=np.arange(min(M,64))
    n=M-j
    B=(1+np.exp(-1)-np.exp(-M-1))/(1-np.exp(-1))
    coeff=2*(1-np.exp(-1))*np.exp(-j)/B
    one=np.sin(np.pi*np.sqrt(n))**2
    other=np.sin(np.pi*np.sqrt(2*n))**2
    # Crossing of the two population laws for n<=M.
    threshold=int(np.ceil((M+np.log(B*(1-np.exp(-1))))/2))
    tv=1-np.exp(-threshold)-(np.exp(threshold-M)-np.exp(-M))/np.expm1(1)/B
    hiding.append(dict(k=k,level=M,trace_distance=tv,fixed_pi=one@coeff,
        two_areas=(one+other)@coeff/2,gaussian=weight(n)@coeff))
    prev,k=k,2*k+prev
save(name+'-data',rows)
save(name+'-controls',controls)
save(name+'-trials',trials)
save(name+'-hiding',hiding)
fig,(ax,bx)=figure(name,'An energy defect can hide from a fixed set of pulses',(10.4,4.05))
theta=np.linspace(0,2*np.pi,500)
ax.plot(theta/np.pi,2*mid*np.sin(theta)**2/w1,color=orange,label='Extra cost at the first step')
ax.axhline(2*mid,color=green,ls='--',label='Random pulse average')
ax.axhline(0,color=blue,label='Common scale')
ax.scatter([1],[0],color=orange,zorder=3)
ax.set_xlabel('Pulse area / π')
ax.set_ylabel('Mean total work in thermal units')
ax.set_ylim(-.012,.185)
ax.legend(fontsize=9,loc='upper right')
for tag,label,c in [('two_areas','Two fixed areas',orange),('gaussian','Random area',green)]:
    bx.loglog([p['level'] for p in hiding],[p[tag] for p in hiding],'.-',
              color=c,label=label,lw=2,markersize=8)
bx.set_xlabel('Occupation at the peak of the wrong distribution')
bx.set_ylabel('Mean total work in thermal units')
bx.set_ylim(1e-9,4)
bx.legend(fontsize=9)
finish(fig,name)
