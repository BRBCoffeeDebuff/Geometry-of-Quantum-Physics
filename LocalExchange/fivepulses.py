"""Paired optical lists with a fixed phase reference bank and one chosen test pulse."""
from common import np,save,figure,finish,blue,orange,gray,green
from math import pi,sqrt,ceil,log
from scipy.special import roots_legendre
name='fivepulses'
rng=np.random.default_rng(79004)
a=1/sqrt(2)
def spin(u):
    t=u[...,0].conj()*u[...,1]
    return np.stack([2*t.real,2*t.imag,abs(u[...,0])**2-abs(u[...,1])**2],axis=-1)
def lift(n):
    x,y,z=n.T
    return np.c_[np.sqrt(.5*(1+z)),np.sqrt(.5*(1-z))*np.exp(1j*np.arctan2(y,x))]
def project(u):return u[...,None]*u.conj()[...,None,:]
H=np.array([[1,1],[1,-1]])/sqrt(2)
def wait(turn):
    return np.diag(np.exp(-2j*pi*np.array([101.,100.])*turn))
def ref(k,h):
    eq=np.array([wait(i/k)@np.array([a,a]) for i in range(k)])
    base=np.array([1.,0.])
    v=np.array([H@wait(sign*np.arcsin(h)/(2*pi))@H@(np.array([a,1j*a])) for sign in [1,-1]])
    # A turn about x of arcsin(h) gives a positive latitude from +y.
    pulses=np.vstack([eq,v])
    n=spin(pulses)
    assert max(abs(n[-2:,-1]-[h,-h]))<1e-12
    assert np.max(abs(n[-2:,:2]-[[0,sqrt(1-h*h)]]))<1e-12
    if h==a:
        assert np.max(abs(project(H@wait(.25)@H@v[1])-project(v[0])))<1e-12
    return pulses,n
def weights(targets,refs,k,h):
    x,y,z=targets.T
    return np.c_[(1+2*targets[:,:2]@refs[:k,:2].T)/k,z/(2*h),-z/(2*h)]
def signed(w):
    neg=np.maximum(-w,0)
    pos=np.maximum(w,0)
    cost=neg.sum(axis=1)
    return np.c_[np.ones(len(w)),neg]/(1+cost[:,None]),np.c_[np.zeros(len(w)),pos]/(1+cost[:,None]),cost
def law(n):return .42+n@np.array([.17,-.1,.21])
def third(n):
    x,y,z=n.T
    return .5+.3*np.real((x+1j*y)**3)
def pole(n):return .5+.5*n[:,2]
cloud=rng.normal(size=(20000,3))
cloud/=np.linalg.norm(cloud,axis=1,keepdims=True)
targets=np.vstack([np.eye(3),-np.eye(3),cloud])
mat=project(lift(targets))
data=[]
for k in (2,3,4):
    for h in [a,1.,.49]:
        pulses,R=ref(k,h)
        w=weights(targets,R,k,h)
        A,B,t=signed(w)
        err=np.max(abs(mat-np.einsum('ij,jkl->ikl',w,project(pulses))))
        me=np.max(abs(w@law(R)-law(targets)))
        assert max(abs(A.sum(axis=1)-1))<1e-12 and max(abs(B.sum(axis=1)-1))<1e-12
        if k>=3:
            assert max(err,me)<1e-10 and abs(t.max()-1/(2*h))<1e-12
        else:assert err>.1
        data.append(dict(phases=k,height=h,points=len(targets),matrix_error=err,
                 affine_error=me,peak_negative=t.max(),max_auxiliary_fraction=max(t/(1+t)),
                 equatorial_third_mean=third(R[:k]).mean()))
save(name+'-data',data)
pulse,R=ref(3,a)
save(name+'-bank',[dict(reference=j+1,x=x,y=y,z=z,one=complex(u),two=complex(v)) for j,((x,y,z),(u,v)) in enumerate(zip(R,pulse))])

# Direct average over waits. Compare an affine law and a law with a third harmonic.
# The second term is the average over both height rings, not two individual reference pulses.
def points(z,phi):
    return np.c_[np.sqrt(1-z*z)*np.cos(phi),np.sqrt(1-z*z)*np.sin(phi),np.full_like(phi,z)]
def weighted(th):
    q,w=roots_legendre(th)
    return pi*(1+q),w/2
def continuous(z,phi,f,N):
    t,w=weighted(N)
    n=points(z,np.array([phi]))[0]
    other=points(z,phi+t)
    d=n-other
    s=np.linalg.norm(d,axis=1)/2
    e=d/(2*s[:,None])
    first=w@(f(n[None,:])[0]-f(other)-s*(f(e)-f(-e)))
    h=abs(z)/sqrt(2)
    second=w@(f(points(z,t))-f(points(0,t))-
               h*np.sign(z)*(f(points(a,t))-f(points(-a,t))))
    model=w@((1+2*np.sqrt(1-z*z)*np.cos(t-phi))*f(points(0,t))+
             z/(2*a)*(f(points(a,t))-f(points(-a,t))))
    return first+second,float(f(n[None,:])[0]-model)
averages=[]
for tag,f in [('linear',law),('third',third)]:
    for z in (-.87,0.,.34,.76):
        for N in [8,24,72]:
            raw,formula=continuous(z,.42,f,N)
            if N>=24:assert abs(raw-formula)<1e-10
            w=weights(points(z,np.array([.42])),R,3,a)
            delta=(f(points(z,np.array([.42])))-w@f(R))[0]
            averages.append(dict(event=tag,z=z,order=N,raw=raw,formula=formula,
                              three_phases=delta,change=delta-formula))
save(name+'-average',averages)

test=np.vstack([np.array([[-1.,0,0],[0.,0,1],[0.,0,-1],[0,1.,0]]),cloud[15:17]])
w=weights(test,R,3,a)
A,B,t=signed(w)
draws=100000
sim=[]
for j,target in enumerate(test):
    for tag,f in [('effect',law),('third',third)]:
        field=f(np.vstack([target,R]))
        def run(q):
            idx=rng.choice(len(q),draws,p=q)
            return (rng.random(draws)<field[idx]).mean()
        obs=run(A[j])-run(B[j])
        pred=(field[0]-w[j]@field[1:])/(1+t[j])
        assert abs(obs-pred)<.01
        sim.append(dict(target=j,x=target[0],y=target[1],z=target[2],law=tag,n=draws,
                   negative=t[j],predicted=pred,observed=obs,error=abs(obs-pred)))
save(name+'-samples',sim)
checks=[]
for eps in np.geomspace(1e-6,.02,41):
    k=sqrt(eps*(1+eps))
    def clip(n):return np.clip(pole(n)+k*n[:,0],0,1)
    direction=np.array([k,0,.5])/(.5+eps)
    pts=np.vstack([targets,direction,-direction])
    w=weights(pts,R,3,a)
    A,B,t=signed(w)
    err=abs(clip(pts)-w@clip(R))
    assert abs(err.max()-eps)<1e-10 and max(abs(clip(pts[[2,5]])-[1,0]))<1e-12
    # A true affine law for slightly tilted axis. No mixture defect is visible.
    tilt=np.array([2*sqrt(eps*(1-eps)),0,1-2*eps])
    assert abs(np.linalg.norm(tilt)-1)<1e-12
    checks.append(dict(epsilon=eps,clipped_max=err.max(),clipped_list_gap=max(err/(1+t)),
                 clipped_equator=k,tilt_pole_error=eps,tilted_equator=tilt[0]/2))
save(name+'-controls',checks)
# One untested input. Change only it, leaving every tested input and the bank intact.
exception=cloud[11]
assert min(np.linalg.norm(np.vstack([test,R])-exception,axis=1))>1e-4
before=law(exception[None,:])[0]
after=1 if before<.5 else 0
save(name+'-blind',[dict(tested=6,before=before,after=after,observable_on_test=0,
    gap_if_tested=abs(before-after)/(1+np.maximum(-weights(exception[None,:],R,3,a),0).sum()))])
# A chosen alternative f differs from its five-reference reconstruction by .10 at the target.
# Bound the list difference directly by two sample means, independent launches.
trials=[]
for discrepancy in [.05,.1,.2]:
    for beta in [0,.005]:
        gap=discrepancy/(1+1/(2*a))
        margin=gap/2-beta
        size=ceil(log(2/.001)/margin**2)
        trials.append(dict(departure=discrepancy,probability_gap=gap,systematic=beta,
                two_sided_cut=gap/2,n_per_list=size,total=2*size,
                tail_upper=2*np.exp(-size*margin**2)))
save(name+'-trials',trials)
fig,(p,q)=figure(name,'Five reference pulses and one chosen input',(11.4,4.3))
# Display sphere along a fixed orthographic direction
X=np.array([.78,.625,0.]);X/=np.linalg.norm(X)
Y=np.array([-.625*.48,.78*.48,np.sqrt(1-.48**2)]);Y/=np.linalg.norm(Y)
def draw(pts,*args,**kw):p.plot(pts@X,pts@Y,*args,**kw)
theta=np.linspace(0,2*pi,400)
p.plot(np.cos(theta),np.sin(theta),color=gray,alpha=.35)
draw(points(0.,theta),color=gray,alpha=.55)
draw(R[[0,1,2,0]],color=blue,ls='--',lw=1.1)
draw(R[:3],'o',ms=8,color=blue,label='Three phases')
draw(R[3:],'o-',color=orange,ms=8,label='Quarter-turn pair')
draw(np.array([[-.8,0.,.6]]),'*',color=green,ms=14,label='Test pulse')
p.set(aspect='equal',xlim=(-1.12,1.12),ylim=(-1.08,1.1),title='A fixed bank of wave settings')
p.axis('off')
p.legend(fontsize=8,loc='upper left',bbox_to_anchor=(.87,1))
z=np.linspace(-1,1,1001)
for phi,cl,title in [(0,blue,'Aligned with a reference phase'),(pi,orange,'Between reference phases')]:
    pts=np.c_[np.sqrt(1-z*z)*np.cos(phi),np.sqrt(1-z*z)*np.sin(phi),z]
    t=np.maximum(-weights(pts,R,3,a),0).sum(axis=1)
    q.plot(z,1+t,color=cl,label=title,lw=2)
q.axhline(1+a,color=gray,ls=':',label='Uniform bound')
q.set(xlabel='Imbalance between the two modes',ylabel='Factor converting a list gap to a rate error',
      title='Errors stay within a fixed factor',xlim=(-1,1),ylim=(.94,1.78))
q.legend(fontsize=8,loc='lower right')
finish(fig,name)
