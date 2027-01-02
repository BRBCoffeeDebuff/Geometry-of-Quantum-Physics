"""Randomly chosen meridians, tested by signed interference at independently chosen stops."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.linalg import expm
from scipy.optimize import linprog

name='freeazimuth'
rng=np.random.default_rng(75010)
pi=np.pi
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])


def unit(t):
    return np.stack((np.cos(t),np.sin(t)),axis=-1)


def read(w):
    return np.array([(w.conj()@op@w).real for op in (X,Y)])


def drive(theta,azimuth):
    g=Y*np.cos(azimuth)-X*np.sin(azimuth)
    return expm(-.5j*theta*g)


def arc(angles,p):
    w=np.array([1.,0.],complex)
    t=0.
    out=[]
    for q in np.r_[angles,pi]:
        assert q>=t
        w=drive(q-t,p)@w
        out.append(read(w))
        t=q
    assert abs(w[0])<1.e-10
    return np.array(out[:-1])


def variation(z):
    return np.linalg.norm(np.diff(np.pad(z,((1,1),(0,0))),axis=0),axis=1).sum()


def net(z,n):
    # A dictionary of all rectangular pulses on an offset polygon of directions.
    k=len(z)
    lines=[]
    for i in range(k):
        for j in range(i+1,k+1):
            a=np.zeros(k)
            a[i:j]=1
            lines.append(a)
    mask=np.array(lines)
    u=unit((np.arange(n)+.37)*2*pi/n)
    M=np.einsum('ab,cd->bdac',mask,u).reshape((2*k,-1))
    result=linprog(np.ones(M.shape[1]),A_eq=M,b_eq=z.ravel(),method='highs',
                   options={'dual_feasibility_tolerance':1.e-9,'primal_feasibility_tolerance':1.e-9})
    assert result.success
    assert max(abs(M@result.x-z.ravel()))<1.e-7
    w=result.eqlin.marginals.reshape((-1,2))
    scale=max(np.linalg.norm(mask@w,axis=1))
    top=result.fun
    bottom=np.sum(z*w)/max(scale,1.)
    assert bottom>=top*np.cos(pi/n)-1.e-7 and top+1.e-7>=bottom
    return bottom,top


def triangle(z):
    u,v=z
    l=np.array([np.linalg.norm(u),np.linalg.norm(v),np.linalg.norm(v-u)])
    a,b,c=sorted(l)
    if c*c>=a*a+b*b+a*b-1.e-14:
        return a+b
    area=abs(np.linalg.det(z))/2
    return np.sqrt(.5*(l@l+4*np.sqrt(3)*area))


def case(n):
    angles=np.sort(rng.uniform(0,pi,(6,n)),axis=1)
    p=rng.uniform(-pi,pi,6)
    return sum(q*arc(t,h) for q,t,h in zip(rng.dirichlet(np.ones(6)),angles,p))


w=unit(np.array([-pi/3,pi/3]))
z=.65*unit(np.array([-pi/6,pi/6]))
# Optical rotation, relative phase plate, then a further rotation to the south pole.
theta=np.arcsin(.65)
v=drive(theta,-pi/6)@np.array([1.,0.])
u=expm(-1j*pi/6*Z)@v
final=drive(pi-theta,pi/6)@u
assert abs(final[0])<1.e-10 and np.linalg.norm(z-[read(v),read(u)])<1.e-10
signal=np.sum(z*w)
assert abs(signal-np.sqrt(3)*.65)<1.e-10
# Three equally likely intervals realize the exact boundary.
saturated=(arc([pi/2,pi],-pi/3)+arc([0,pi/2],pi/3)+arc([pi/2,pi/2],0.))/3
assert np.linalg.norm(saturated-z/signal)<1.e-10
tests=[('registered',z),('boundary',saturated),('constant',np.array([[1.,0],[1.,0]])),
       ('zero',np.zeros((2,2))),('opposed',np.array([[.5,0],[-.5,0]])),
       ('three stops',np.outer([12/13,2/3,12/13],[1.,0.])),
       ('turning',unit(np.linspace(0,pi,6))*.5)]
for k in range(2,9):
    tests.append(('mixture '+str(k),case(k)))
    tests.append(('irregular '+str(k),rng.random((k,1))*unit(rng.uniform(0,2*pi,k))))
data=[]
for label,target in tests:
    T=variation(target)
    for n in [12,32,96,256]:
        lo,hi=net(target,n)
        if len(target)==2:
            exact=triangle(target)
            assert lo-1.e-7<=exact<=hi+1.e-7
        if label.startswith('mixture'):
            assert lo<1+1.e-7
        assert T/2<=hi+1.e-7 and T/np.sqrt(3)>=lo-1.e-7
        data.append(dict(case=label,stops=len(target),directions=n,variation=T,
                         lower=lo,upper=hi,triangle=triangle(target) if len(target)==2 else '',
                         discretization=hi*(1-np.cos(pi/n))))
save(name+'-data',data)

probes=[]
for a in np.linspace(0,pi,241):
    b=z@unit(a)
    s=abs(np.diff(np.r_[0,b,0])).sum()/2
    assert s<=.65+1.e-10
    probes.append(dict(axis=a,first=b[0],last=b[1],mass=s))
save(name+'-axes',probes)

# Common and differential analyzer rotation on the physical wave.
offsets=[]
for d in [0.,.003,.05,.2,.45]:
    for which in ['same','opposite']:
        f=np.array([-pi/3,pi/3])+d*np.array([1,1 if which=='same' else -1])
        score=(z*unit(f)).sum()
        cap=max(1.,np.linalg.norm(unit(f).sum(axis=0)))
        offsets.append(dict(error=d,law=which,pulse=score,true_null=cap,
                            nominal_null=1.,boundary_score=(saturated*unit(f)).sum()))
save(name+'-axeserror',offsets)
trials=[]
n=8192
cut=1+.012+np.sqrt(4*np.log(1000)/n)
for lab,point,bias in [('saturated',saturated,0.),('boundary adverse',saturated,.003),
                       ('twist',z,0.),('twist adverse',z,-.003),('fixed arc',arc([theta,pi-theta],0.),0.)]:
    means=(w*point).sum(axis=1)
    obs=(2*rng.binomial(n,(1+means)/2+bias,size=(20000,2))/n-1).sum(axis=1)
    trials.append(dict(law=lab,n=n,score=means.sum(),mean=obs.mean(),cut=cut,
                       reject=(obs>cut).sum(),repeats=len(obs)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'One fixed view misses a turn between two readings',(11.4,4.25))
t=np.linspace(0,2*pi,401)
a.plot(np.cos(t),np.sin(t),color=gray,lw=1)
for q,color,label in [(z,orange,'Turning phase'),(saturated,green,'Shortest boundary')]:
    path=np.vstack(([0.,0.],q,[0.,0.]))
    a.plot(*path.T,'-o',color=color,label=label,ms=5,lw=2.1)
a.set_aspect('equal')
a.set(xlabel='Mean X',ylabel='Mean Y',title='Transverse components')
a.legend(loc='upper left',fontsize=8)
b.plot([u['axis']/pi for u in probes],[u['mass'] for u in probes],color=blue,lw=2.4,
       label='Any one fixed analyzer')
b.axhline(1.,color=gray,ls='--',label='Available probability mass')
b.axhline(signal,color=orange,lw=2.2,label='Two chosen analyzer angles')
b.set(xlim=(0,1),ylim=(.42,1.19),xlabel='Fixed analyzer angle / π',ylabel='Required probability mass',
      title='Only the joint test exceeds one')
b.legend(loc='center right',fontsize=8.5)
finish(fig,name)
