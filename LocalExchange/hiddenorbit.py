"""Minimum-traffic histories, exact joint measurements and independent overlap LP."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog,brentq

name='hiddenorbit'
pi=np.pi
rng=np.random.default_rng(74023)
N=120000


def loss(w):
    a=np.arcsin(2*w/pi)
    return np.cos(a)-w*(1-2*a/pi)


bell=np.sqrt(2)-1
w0=brentq(lambda w:loss(w)-bell,0.,1.)


def operator(t):
    return np.array([[np.cos(t),np.sin(t)],[np.sin(t),-np.cos(t)]])


def quantum(b,t):
    source=np.array([1.,0.,0.,1.])/np.sqrt(2)
    eye=np.eye(2)
    remote=operator(b) if b is not None else np.array([[0,-1j],[1j,0]])
    return np.array([np.linalg.norm(np.kron((eye+i*operator(t))/2,(eye+j*remote)/2)
                                    @source)**2 for i in [-1,1] for j in [-1,1]])


def spin(n):
    return rng.choice([-1,1],n)


def orbit(t,u):
    return 1-2*(np.floor((t-u)/pi).astype(int)%2)


data=[]
for b in [0.,.147,.5*pi,2.501,None]:
    for w in ([0.,w0,1.] if b is None else [1.]):
        # Generate explicit paths with random switch phase, then set remote
        # sign at a pole (or independently). No current formula in evolution.
        if b is None:
            u=rng.uniform(0,pi,N)
            moving=rng.random(N)<w
        else:
            u=(b+np.arccos(1-2*rng.random(N)))%pi
            moving=np.ones(N,dtype=bool)
        direction=spin(N)
        def at(t):
            return np.where(moving,orbit(t,u),1)*direction
        y=spin(N) if b is None else at(b)
        worst=0.
        for t in np.linspace(0,4.25*pi,25):
            x=at(t)
            freq=np.bincount(2*(x==1)+(y==1),minlength=4)/N
            err=max(abs(freq-quantum(b,t)))
            worst=max(worst,err)
        assert worst<.007
        data.append(dict(remote='normal' if b is None else b,w=w,n=N,
                         joint_error=worst,arm0=(at(0)==1).mean(),
                         arm_pi=(at(pi)==1).mean(),change=(at(0)!=at(pi)).mean(),
                         two_half_turns=(at(0)!=at(2*pi)).mean()))
save(name+'-data',data)


def best(n,w):
    # Rows are exact folded time-bin probabilities for distinct axes.
    # Maximize the least common mass with an arbitrary subprobability.
    s=(1-np.cos(pi*np.arange(n+1)/n))/2
    F=np.array([np.roll(np.diff(s),k) for k in range(n)])
    # Variables q_j, z_ij bounded by F_ij and q_j, and the least overlap.
    from scipy.sparse import eye,kron,hstack,vstack,csr_matrix
    A=hstack((-kron(np.ones((n,1)),eye(n)),eye(n*n),csr_matrix((n*n,1))))
    B=hstack((csr_matrix((n,n)),-kron(eye(n),np.ones((1,n))),np.ones((n,1))))
    C=hstack((np.ones((1,n)),csr_matrix((1,n*n+1))))
    c=np.zeros(n+n*n+1)
    c[-1]=-1
    bounds=[(0.,None)]*n+[(0.,v) for v in F.ravel()]+[(0.,1.)]
    result=linprog(c,A_ub=vstack((A,B,C)),b_ub=np.r_[np.zeros(n*n+n),w],
                   bounds=bounds,method='highs')
    assert result.success
    direct=1-np.minimum(F[0],w/n).sum()
    diam=.5*abs(F-F[0]).sum(axis=1).max()
    assert abs(1+result.fun-direct)<1.e-8 and abs(diam-bell)<1.e-8
    return direct,diam


tests=[]
for n in [8,16,32,64]:
    for w in [0.,.25,.5,w0,1.]:
        val,d=best(n,w)
        tests.append(dict(bins=n,w=w,normal_lp=val,normal_limit=loss(w),plane_diameter=d,
                          worst=max(d,val),bound=max(bell,loss(w)),threshold_w=w0))
save(name+'-lp',tests)

# Verify the local sequential instrument, including the disturbance of Bob correlations.
seq=[]
for b in [0.,pi/2,None]:
    ket=np.array([1.,0.,0.,1.])/np.sqrt(2)
    remote=operator(b) if b is not None else np.array([[0,-1j],[1j,0]])
    for t in [0.,pi/2,pi]:
        flip=mean=corr=0.
        for i in [-1,1]:
            for j in [-1,1]:
                for k in [-1,1]:
                    m=(np.eye(2)+j*operator(t))@(np.eye(2)+i*operator(0.))/4
                    z=(np.eye(2)+k*remote)/2
                    p=np.linalg.norm(np.kron(m,z)@ket)**2
                    flip+=p*(i!=j)
                    mean+=p*j
                    corr+=p*j*k
        assert abs(flip-np.sin(t/2)**2)<1.e-12 and abs(mean)<1.e-12
        seq.append(dict(axis='normal' if b is None else b,t=t,change=flip,
                        local_mean=mean,observed_corr=corr,
                        undisturbed_corr=0. if b is None else np.cos(t-b)))
save(name+'-sequential',seq)

trials=[]
for n in [32,512]:
    cut=.010+np.sqrt(np.log(2000)/n)
    for kind,p in [('equal',(.505,.495)),('minimum',(.995,.005)),
                   ('moving',(.995,w0+.005)),('instrument',(.995,.995))]:
        x,y=rng.binomial(n,p,size=(20000,2)).T/n
        trials.append(dict(n=n,kind=kind,cut=cut,mean=(x-y).mean(),
                           rejects=(abs(x-y)>cut).sum(),repeats=len(x)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'A fair reading at every time can conceal very different histories',(11.2,4.1))
s=np.linspace(0,pi,500)
a.plot(s/pi,.5*np.sin(s),color=blue,lw=2.5,label='Parallel')
a.plot(s/pi,.5*abs(np.cos(s)),color=orange,lw=2.5,label='Quarter turn away')
a.axhline(w0/pi,color=green,ls='--',lw=2,label='Extra movement')
a.fill_between(s/pi,0,np.minimum(w0/pi,.5*np.sin(s)),color=green,alpha=.12)
a.set(xlim=(0,1),ylim=(0,.7),xlabel='Fraction of a half turn',ylabel='Changes per radian',
      title='Where the location changes')
a.legend(fontsize=8,ncol=2,loc='upper center')
w=np.linspace(0,1,500)
b.plot(w,np.maximum(bell,loss(w)),color=blue,lw=2.6)
b.axhline(bell,ls='--',color=gray)
b.axvline(w0,ls=':',color=green)
b.text(.05,bell-.059,'Bell limit',color=gray)
b.text(w0+.02,.87,f'{w0:.3f}',color=green)
for row in tests:
    if row['bins']==32:
        b.scatter(row['w'],row['worst'],s=38,edgecolor=orange,color='white',zorder=4)
b.set(xlim=(-.025,1.025),ylim=(.29,1.04),xlabel='Changes per half turn for the perpendicular setting',
      ylabel='Largest total variation distance',title='Least possible difference between path laws')
finish(fig,name)
