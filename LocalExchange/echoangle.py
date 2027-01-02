"""Sharp spectral bounds for a finite return and coherent auxiliary controls."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm,block_diag
from itertools import product
name='echoangle'
rng=np.random.default_rng(73026)
eps=1e-9
def wedge(x,y):
    t=np.outer(x,y.conj())
    return t-t.conj().T
def bounds(q,h,w):
    assert h>0 and 0<h*w<=np.pi+eps
    lo=(np.arcsin(np.sqrt(np.clip(q,0,1)))/h)**2
    hi=q*(w/2/np.sin(w*h/2))**2
    return lo,hi
sigma,tau=np.array(list(product([1.,-1.],repeat=2))).T
f=np.ones(4)/2
a,b,c=f*sigma,f*tau,f*sigma*tau
rot=wedge(a,f)+wedge(c,b)
change=wedge(c,f)+wedge(b,a)
def signs(memory):
    q,H,K,A,B,C=[],[],[],[],[],[]
    for t,p in [(.5,.75),(1.5,.25)]:
        for sign in [1,-1]:
            e=sign*np.sqrt(.5) if t==.5 and memory else 0
            q.extend(np.sqrt(p/2)*f)
            H.append((t+e)*rot/2)
            K.append((t-e)*change/2)
            A.extend(t*sigma)
            B.extend(t*tau)
            C.extend(t*sigma*tau)
    return np.array(q),block_diag(*H),block_diag(*K),np.array(A),np.array(B),np.array(C)
def side(t,g):
    z=np.zeros(4)
    p=np.r_[f,z]
    H=block_diag(rot,rot)/2+t*np.kron(np.array([[0,-1],[1,0]]),np.eye(4))
    K=block_diag(change,change)/2+g*(wedge(np.r_[b,z],np.r_[z,f])+wedge(np.r_[c,z],np.r_[z,a]))
    return p,H,K,np.tile(sigma,2),np.tile(tau,2),np.tile(sigma*tau,2)
def stats(m,h):
    p,H,K,A,B,C=m
    q=expm(h*H)@p
    miss=np.linalg.norm(q-p*np.vdot(p,q))**2  # avoid subtracting two nearly equal numbers
    assert abs(miss-(1-abs(np.vdot(p,q))**2))<eps
    partial=1-np.linalg.norm(q.reshape(-1,4)@f)**2
    speed=np.linalg.norm(H@p)**2-abs(np.vdot(p,H@p))**2
    sec=(abs(p)**2)@(A*A)
    slope=2*np.vdot(A*p,H@p).real
    error=np.linalg.norm(2*H@p-A*p)**2
    mix=2*np.vdot(K@p,B*(H@p)).real+2*np.vdot(B*p,K@H@p).real
    assert abs(error-4*speed-sec+2*slope)<eps
    assert np.linalg.norm(K@np.diag(A)-np.diag(A)@K)<eps
    width=np.ptp(np.linalg.eigvalsh(1j*H))
    lo,hi=bounds(miss,h,width)
    assert lo-eps<=speed<=hi+eps
    return dict(h=h,full_loss=miss,path_loss=partial,width=width,speed2=speed,second=sec,slope=slope,
                error2=error,low=max(0,4*lo+sec-2*slope),high=4*hi+sec-2*slope,mixed=mix)
models=dict(separate=signs(False),memory=signs(True),reference=side(0.,0.),
            stored=side(.4,.75),unused=side(.4,0.))
data,intervals,grid,steps,checks,trials,power=[],[],[],[],[],[],[]
h=.8
for key,m in models.items():
    p,H,K,A,B,C=m
    info=stats(m,h)
    data.append(dict(model=key,**info))
    if key=='stored':
        assert abs(info['mixed']-1.6)<eps
    for t in np.linspace(.05,1.7,120):
        v=stats(m,t)
        if key in ['reference','unused','stored']:
            assert abs(v['path_loss']-np.sin(t/2)**2)<eps
        grid.append(dict(model=key,**v))
    for step in [.1,.02,.004,.0005,.0001]:
        vec=[expm(j*step*H)@p for j in [-1,1]]
        slope=(abs(vec[1])**2-abs(vec[0])**2)@A/(2*step)
        speed=stats(m,step)['full_loss']/step**2
        mix=sum(i*j*(abs(expm(j*step*K)@expm(i*step*H)@p)**2@B)
                for i,j in product([-1,1],repeat=2))/(4*step**2)
        if step==.0001:
            assert max(abs(slope-info['slope']),abs(speed-info['speed2']),abs(mix-info['mixed']))<1e-6
        steps.append(dict(model=key,h=step,slope=slope,speed2=speed,mixed=mix))
# Independent pure-state matrix exponentials versus the spectral calculation.
for j in range(125):
    n=rng.integers(3,14)
    x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    g=(x+x.conj().T)/2
    d,v=np.linalg.eigh(g)
    w=np.ptp(d)
    u=rng.uniform(.06,np.pi)/w
    p=rng.normal(size=n)+1j*rng.normal(size=n)
    p/=np.linalg.norm(p)
    prob=abs(v.conj().T@p)**2
    loss=1-abs(np.vdot(p,expm(-1j*u*g)@p))**2
    assert abs(loss-(1-abs(prob@np.exp(-1j*u*d))**2))<eps
    var=np.linalg.norm(g@p)**2-abs(np.vdot(p,g@p))**2
    lo,hi=bounds(loss,u,w)
    assert lo-eps<=var<=hi+eps
    checks.append(dict(case=j,hw=u*w,q=loss,lower=lo,actual=var,upper=hi))
# Extremal distributions share one return, including the endpoints.
def law(x,p):
    weights=np.array([p,1-p])
    d=np.array([-x,x])
    return 1-abs(weights@np.exp(-1j*d))**2,weights@d**2-(weights@d)**2
for W in [.25,1.,2.,np.pi]:
    for v in np.linspace(0,1,101):
        loss=v*np.sin(W/2)**2
        lo,hi=bounds(loss,1,W)
        x=np.arcsin(np.sqrt(loss))
        p=(1-np.sqrt(1-v))/2
        q1,v1=law(x,.5)
        q2,v2=law(W/2,p)
        assert max(abs(q1-loss),abs(q2-loss),abs(v1-lo),abs(v2-hi))<eps
        intervals.append(dict(width=W,loss=loss,low=lo,high=hi,inner_radius=x,endpoint_weight=p))
# Replacing the pure return by the normalized trace overlap fails for mixed states.
g=np.diag([-1.,1.])
rho=np.eye(2)/2
u=expm(-1j*h*g)
overlap=np.trace(rho@u@rho@u.conj().T).real/np.trace(rho@rho).real
assert abs(overlap-1)<eps and abs(np.trace(rho@g@g)-1)<eps
fast,var=law(np.pi,.5)
assert abs(fast)<eps and abs(var-np.pi**2)<eps
baseline=np.sin(h*np.sqrt(.75)/2)**2
for n in [512,2048,4096,8192,16000]:
    bound=baseline+.002+np.sqrt(np.log(1000)/(2*n))
    power.append(dict(n=n,max_null=baseline,threshold=bound,
                      min_for_power=2*bound-baseline,sufficient=int(2*bound-baseline<data[1]['full_loss'])))
    if n in (512,8192):
        for item in data[:2]:
            rate=item['full_loss']
            obs=np.mean(rng.random(n)<rate)
            assert abs(obs-rate)<5*np.sqrt(rate*(1-rate)/n)+.0001
            trials.append(dict(model=item['model'],n=n,expected=rate,observed=obs,cut=bound,
                               reject=int(obs>bound)))
for tag,rows in zip(('data','bounds','angle','refine','random','power','trials'),
                    (data,intervals,grid,steps,checks,power,trials)):
    save(name+'-'+tag,rows)
fig,(ax,bx)=figure(name,'Which part of the apparatus comes back?',(10.6,4.2))
for key,color,lab in [('separate',blue,'Separate dividers'),('memory',orange,'Shared sign')]:
    rows=[v for v in grid if v['model']==key]
    u=np.array([v['h'] for v in rows])
    ax.fill_between(u,[v['low'] for v in rows],[v['high'] for v in rows],color=color,alpha=.27,label=lab)
    ax.plot(u,[v['error2'] for v in rows],color=color,lw=1.5)
ax.axvline(h,ls=':',color=gray,lw=1.2)
ax.set(xlabel='First control angle',ylabel='Allowed squared tangent error',title='One full return and a known speed range')
ax.legend(fontsize=9)
for key,color,lab,style in [('full_loss',orange,'Entire preparation','-'),('path_loss',blue,'Visible path only','--')]:
    rows=[v for v in grid if v['model']=='stored']
    bx.plot([v['h'] for v in rows],[v[key] for v in rows],color=color,label=lab,ls=style,lw=2)
bx.set(xlabel='First control angle',ylabel='Failure probability',title='An extra register holds a rotation')
bx.legend(fontsize=9)
finish(fig,name)
