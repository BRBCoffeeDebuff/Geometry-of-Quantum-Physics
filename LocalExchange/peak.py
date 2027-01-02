"""Cap the chance of a missing mark. Compile common rotations, then actuate them."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm,eigh
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
rng=np.random.default_rng(630501)
e=np.eye(3,dtype=complex)
Y=np.array([[0.,0.,-1j],[0,0,0],[1j,0,0]])
P=np.diag([0.,0.,1.])
def gramvec(z):
    a,b=z.T
    u=a/np.linalg.norm(a)
    v=b-u*np.vdot(u,b)
    v/=np.linalg.norm(v)
    return np.stack([u,v,np.cross(u,v).conj()],axis=1)
def direction(U):
    # Hermitian generator from the spectral angles of a fixed kick.
    from scipy.linalg import schur
    D,V=schur(U,output='complex')
    H=(V*(-np.angle(np.diag(D))))@V.conj().T
    assert np.linalg.norm(expm(-1j*H)-U)<1.e-9
    return H
def advance(t,z):
    q=z.copy()
    q[2,:]*=np.exp(1j*t*np.array([-.5,.5]))
    return q
def minimum(a):
    x=np.sqrt(1-2*a)
    t=np.arccos(-a/(1-a))
    return t+x/a
def numeric(a):
    # For a trial changeover radius find the fastest straight radial step
    # with the cap and the earlier free turn. Check feasibility of the switch.
    def turn(r):
        return 2*np.arcsin(np.sqrt((1-r*r)/(4*a*(1-a))))
    x=np.sqrt(1-2*a)
    fit=minimize_scalar(lambda r:turn(r)+r/a,bounds=(1-2*a,x),method='bounded',options={'xatol':1.e-11}) if x else None
    # Independent integral in the variable u=arccos(r).
    time=quad(lambda u: 2*np.cos(u)/np.sqrt(np.cos(u)**2-(1-2*a)**2),
              0,np.arccos(x),epsabs=1.e-11)[0]+quad(lambda u:np.sin(u)/a,np.arccos(x),np.pi/2)[0]
    if x: assert fit.success and np.isfinite(fit.fun)
    return time,fit.fun if x else np.pi
def program(a,n,steer=True):
    # Evolve a design pair in the compiler only. Store one unitary per update.
    start=np.arcsin(np.sqrt(a))*Y
    z=expm(-1j*start)@np.stack([e[0],e[0]],axis=1)
    x=np.sqrt(1-2*a)
    t0=np.arccos(-a/(1-a))
    h=2*np.arcsin(x/(2*a*n)) if x else 0.
    ops=[(start,t0 if steer else t0+n*h)]
    z=advance(ops[0][1],z)
    if x and steer:
        for j in range(n):
            c=np.vdot(z[:,0],z[:,1])
            phase=1j*np.exp(-.5j*h)*c/abs(c)
            b=(c-a*phase)/(1-a)
            assert abs(b)<1+1.e-9
            y=np.array([[1,b],[0,np.sqrt(max(0.,1-abs(b)**2))],[0,0]],complex)*np.sqrt(1-a)
            y[2,:]=np.sqrt(a)*np.array([1,phase])
            U=gramvec(y)@gramvec(z).conj().T
            assert np.linalg.norm(U@z-y)<1.e-8
            ops.append((direction(U),h))
            z=advance(h,U@z)
    c=np.vdot(z[:,0],z[:,1])
    D=np.sqrt(1-abs(c)**2)
    l=np.sqrt((1+D)/2);r=abs(c)/(2*l)
    y=np.array([[l,r],[r,l],[0,0]],complex)
    y[:,1]*=np.exp(1j*np.angle(c))
    ops.append((direction(gramvec(y)@gramvec(z).conj().T),0.))
    return ops
def play(ops,b,dt=0.,sample=1):
    # No access to design states or expected readout.
    z=e[0].copy()
    t=0.;peak=0.;area=0.;history=[];speed=0.
    drift=b*.5*P
    for angle,free in ops:
        H=angle+dt*drift
        if dt:
            speed=max(speed,np.linalg.norm(angle[2,:2])/dt)
            es,V=eigh(H)
            u=V.conj().T@z
            R=V.conj().T@P@V
            A=(es[:,None]-es[None,:])/2
            area+=dt*np.vdot(u,(R*np.sinc(A/np.pi)*np.exp(1j*A))@u).real
            ts=np.linspace(0,1,sample+1)
            zs=V@(u[:,None]*np.exp(-1j*es[:,None]*ts))
            ps=abs(zs[2])**2
            peak=max(peak,max(ps))
            history.extend(zip(t+ts*dt,ps))
        z=expm(-1j*H)@z
        t+=dt
        p=abs(z[2])**2
        history.extend([(t,p),(t+free,p)])
        peak=max(peak,p)
        area+=free*p
        z=expm(-1j*drift*free)@z
        t+=free
    return dict(time=t,yes=abs(z[0])**2,down=abs(z[2])**2,peak=peak,mean=area/t,rate=speed),history
data=[];checks=[];paths=[];finite=[]
for a in [.01,.05,.1,.25,.375,.49,.5]:
    S=minimum(a)
    q,r=numeric(a)
    assert max(abs(q-S),abs(r-S))<1.e-8
    for n in [8,32,128,512]:
        if 2*a*n<np.sqrt(1-2*a):continue
        for steer in [True,False]:
            ops=program(a,n,steer)
            x,h=play(ops,1)
            y,_=play(ops,-1)
            if steer:
                assert abs(x['yes']-y['yes']-1)<1.e-8
            assert max(abs(x['peak']-a),abs(y['peak']-a),x['down'],y['down'],abs(x['mean']-a))<1.e-8
            data.append(dict(cap=a,n=n,steer=int(steer),minimum=S,quadrature=q,search=r,time=x['time'],
                             low=x['yes'],high=y['yes'],peak=x['peak'],mean=x['mean'],loss=x['down']))
            if a==.25 and n==8 and steer:
                for dt in [.1,.01,.001]:
                    for count in [32,128,512]:
                        l,trace=play(ops,1,dt,count)
                        m,trace2=play(ops,-1,dt,count)
                        finite.append(dict(width=dt,count=count,**l,signal=l['yes']-m['yes'],other_peak=m['peak']))
                        if count==512 and dt==.01:
                            paths=[dict(t=t,p=v,high=y) for (t,v),(_,y) in zip(trace,trace2)]
for i in range(256):
    w=rng.normal(size=(3,2))+1j*rng.normal(size=(3,2))
    w/=np.linalg.norm(w,axis=0)
    a=max(abs(w[2])**2)
    c=np.vdot(w[:,0],w[:,1]);r=abs(c)
    v=abs((c.conjugate()*np.vdot(w[:,0],P@w[:,1])).imag/r)
    b=min(.5,a)
    ceiling=b if r*r<=1-2*b else np.sqrt((1-r*r)*(r*r-(1-2*b)**2))/(2*r)
    assert v<=ceiling+1.e-8
    checks.append(dict(case=i,cap=a,r=r,speed=v,bound=ceiling))
save('peak-data',data);save('peak-tests',checks);save('peak-finite',finite);save('peak-series',paths)
fig,(a,b)=figure('peak','Limiting temporary erasure takes more time',size=(10,3.8))
t=np.linspace(.045,.5,301)
a.plot(t,minimum(t),color=blue,label='Peak constraint')
a.plot(t,np.maximum(np.pi,1/t),ls='--',color=gray,label='Time and area separately')
a.set(xlabel='Maximum missing probability',ylabel='Least duration × gap separation')
a.legend(fontsize=8)
b.plot([x['t'] for x in paths],[x['p'] for x in paths],color=blue,label='Low gap')
b.plot([x['t'] for x in paths],[x['high'] for x in paths],color=green,label='High gap')
b.axhline(.25,ls='--',color=orange,label='Intended limit')
b.set(xlabel='Time with rotations included',ylabel='Missing probability',ylim=(-.03,1.06))
b.legend(fontsize=8,loc='upper left')
finish(fig,'peak')
print(finite[-1])
