"""65G. Repeated energy conserving instrument with one two-level phase reference."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import minimize
rng=np.random.default_rng(65007)
pi=np.pi
start=np.ones((2,2))/2


def plan(n):
    value,angles=0.,[]
    for j in range(n):
        u=4/(np.sqrt(value*value+32)+value)
        angles.append(np.arcsin(u))
        value=np.sqrt(1-u*u)*(value+2*u)
    return value/2,np.array(angles[::-1])


def receiver(x,y):
    # Index order is retained band, pointer, output level, signal, input level.
    a=np.zeros((2,2,2,2,2))
    for band in (0,1):
        for level in (0,1):
            theta=(x,y)[band] if band+level==1 else 0.
            sign=np.array([1,(-1)**band])/np.sqrt(2)
            a[band,:,level,band,level]=np.cos(theta)*sign
            if level+band==1:
                a[1-band,:,band,band,level]=np.sin(theta)*sign
    u=a.reshape(-1,4)
    assert np.max(abs(u.T@u-np.eye(4)))<1.e-12
    for b,m,k,j,l in zip(*np.nonzero(a)):
        assert b+k==j+l
    return np.stack([(a[:,:,:,0,:]+s*a[:,:,:,1,:])/np.sqrt(2)
                     for s in [1,-1]]).reshape(2,4,2,2)


def propagate(angles,mode='scheduled',log=None):
    rho=start.copy()
    value=0.
    for i,xy in enumerate(angles):
        x,y=xy if np.ndim(xy) else (xy,xy)
        if mode=='fresh':
            rho=start.copy()
        k=receiver(x,y)
        branches=(k@rho@k.swapaxes(-1,-2))/2
        prob=branches.trace(axis1=-2,axis2=-1)
        beat=(prob[0]-prob[1])@np.array([1,-1,1,-1])
        value+=beat
        rho=branches.sum(axis=(0,1))
        if mode=='inspect':
            rho=np.diag(np.diag(rho))
        assert abs(rho.trace()-1)<1.e-11
        if log is not None:
            log.append(dict(case=mode,slot=i+1,exchange=np.sin(x)**2,beat=beat,
                            running=value,p1=rho[1,1],coherence=rho[0,1],
                            high_receipt=prob[:,2:].sum()))
    return value


def simulate(angles,mode,count):
    # The receiver never gets the true sign as feedback. Condition the simulated
    # clock on each generated input and on both components of its measured output.
    rho=np.repeat(start[None,:,:],count,axis=0)
    total=np.zeros(count)
    for x in angles:
        if mode=='fresh':
            rho[:]=start
        s=rng.integers(2,size=count)
        m=receiver(x,x)[s]
        z=m@rho[:,None,:,:]@m.swapaxes(-1,-2)
        p=z.trace(axis1=-2,axis2=-1)
        assert np.max(abs(p.sum(axis=1)-1))<1.e-10
        out=(rng.random(count)[:,None]>p.cumsum(axis=1)).sum(axis=1)
        ix=(np.arange(count),out)
        total+=1-2*(s^(out%2))
        rho=z[ix]/p[ix][:,None,None]
        if mode=='inspect':
            rho[:,0,1]=rho[:,1,0]=0
    return total/len(angles)


def trace_norm(x):
    return np.linalg.svd(x,compute_uv=False).sum()


def memory(m,remaining):
    # Random mixed two-level clock with degeneracy m. The resolved outcomes
    # (receipt, pointer) can stay available in an orthogonal history register.
    def noise(r,c):
        return rng.normal(size=(r,c))+1j*rng.normal(size=(r,c))
    z=noise(2*m,3*m)
    rho=z@z.conj().T
    rho/=np.trace(rho)
    a=np.zeros((2,2,2,m,2,2,m),complex)
    for s in range(3):
        js=[j for j in range(2) if 0<=s-j<2]
        size=m*len(js)
        q=np.linalg.qr(noise(size*2,size))[0].reshape(len(js),2,m,len(js),m)
        for i,b in enumerate(js):
            for k,j in enumerate(js):
                a[b,:,s-b,:,j,s-j,:]=q[i,:,:,k,:]
    u=a.reshape(-1,4*m)
    assert np.max(abs(u.conj().T@u-np.eye(4*m)))<1.e-11
    a=a.reshape(4,2*m,2,2*m)
    post=[]
    for sign in (1,-1):
        k=(a[:,:,0,:]+sign*a[:,:,1,:])/np.sqrt(2)
        post.append(k@rho@k.conj().swapaxes(-1,-2))
    v=(post[0]-post[1]).trace(axis1=-2,axis2=-1).real@np.array([1,-1,1,-1])/2
    now=trace_norm(rho[:m,m:])
    later=sum(trace_norm(mat[:m,m:]) for mat in (post[0]+post[1])/2)
    cost=abs(v)+2*plan(remaining)[0]*later
    allowed=2*plan(remaining+1)[0]*now
    assert cost<=allowed+1.e-10
    return dict(degeneracy=m,remaining=remaining,initial=now,after=later,beat=v,
                measured=cost,limit=allowed)


n=16
opt,a=plan(n)
limit=opt/n
log=[]
trials=[]
for name,theta in [('scheduled',a),('greedy',np.full(n,pi/4)),
                   ('inspect',np.full(n,pi/4)),('fresh',np.full(n,pi/4))]:
    expected=propagate(theta,name,log)/n
    draws=simulate(theta,name,20000)
    trials.append(dict(case=name,expected=expected,measured=draws.mean(),
                       error=draws.std(ddof=1)/np.sqrt(len(draws)),limit=limit,
                       reject=int(draws.mean()>limit+.075)))
assert [r['reject'] for r in trials]==[0,0,0,1]
assert max(abs(r['p1']-.5) for r in log)<1.e-10
assert abs(trials[0]['expected']-limit)<1.e-10
save('clockreuse-trials',trials)
save('clockreuse-steps',log)
direct=[]
for size in (1,2,3,5,8):
    best,ang=plan(size)
    loss=lambda z:-propagate(z.reshape(-1,2))
    res=minimize(loss,rng.uniform(.01,1,size*2),bounds=[(0,pi/2)]*(2*size),
                 method='L-BFGS-B',options={'gtol':1.e-9,'ftol':1.e-13})
    assert abs(res.fun+best)<1.e-7
    direct.append(dict(length=size,optimized=-res.fun,bound=best,success=int(res.success),
                       residual=abs(res.fun+best)))
save('clockreuse-solve',direct)
save('clockreuse-memory',[memory(m,j) for m in (1,2,4,6) for j in (0,1,4,15) for _ in range(8)])
rows=[]
for size in [1,2,3,4,8,16,32,64,128,256,512,1024,4096,16384,65536]:
    best,ang=plan(size)
    greedy=.5*(1-2.**(-size/2))/(1-1/np.sqrt(2))
    if size<=128:
        assert abs(propagate(ang)-best)<1.e-9
        assert abs(propagate(np.full(size,pi/4))-greedy)<1.e-9
    rows.append(dict(slots=size,sum=best,per_slot=best/size,ratio=best/np.sqrt(size),
                     greedy=greedy,first_angle=ang[0]))
assert abs(rows[-1]['ratio']-1)<.001
save('clockreuse-data',rows)
fig,(a,b)=figure('clockreuse','One phase reference, sixteen successive pulses')
for kind,c in [('scheduled',blue),('greedy',orange),('inspect',gray),('fresh',green)]:
    sel=[r for r in log if r['case']==kind]
    a.plot([r['slot'] for r in sel],[r['beat'] for r in sel],'.-',color=c,
           label={'scheduled':'Planned','greedy':'Greedy','inspect':'Read energy','fresh':'Fresh clock'}[kind])
a.set(xlabel='Pulse',ylabel='Expected sign contrast',xticks=[1,4,8,12,16],ylim=(-.03,.64))
a.legend(fontsize=8,ncol=2,loc='upper right')
for field,c,label in [('p1',gray,'Upper level probability'),('coherence',blue,'Coherence after pulse')]:
    for kind in (['scheduled'] if field=='p1' else ['scheduled','greedy']):
        z=[r for r in log if r['case']==kind]
        b.plot(range(17),[.5]+[r[field] for r in z],'.-',color=orange if kind=='greedy' else c,
               label=label if field=='p1' else ('Planned coherence' if kind=='scheduled' else 'Greedy coherence'))
b.set(xlabel='Pulses already used',ylabel='Clock state',xticks=[0,4,8,12,16],ylim=(-.03,.68))
b.legend(fontsize=8,loc='upper right',ncol=2)
finish(fig,'clockreuse')
