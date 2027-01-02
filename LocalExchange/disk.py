"""Local Bloch disk speeds from a wave with hidden modes, and a scalar-spin lift."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
from scipy.linalg import expm
rng=np.random.default_rng(621236)
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
B=np.diag([0.,1.])
plus=np.ones(2,complex)/np.sqrt(2)
T=1/8
def herm(n):
    a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    a=a+a.conj().T
    return a/np.linalg.norm(a,2)
def interaction(n):
    V=np.kron(X,herm(n))+np.kron(Y,herm(n))
    return V/np.linalg.norm(V,2)
def point(t,z,dz,d):
    a,b=z.reshape(2,-1)
    u,v=dz.reshape(2,-1)
    k=2*np.vdot(a,b)
    q=2*(np.vdot(u,b)+np.vdot(a,v))
    return np.exp(1j*d*t)*k,np.exp(1j*d*t)*(q+1j*d*k)
def values(z):
    return 2*z[0].conjugate()*z[1]
checks=[];curves=[];lift=[]
for k in range(36):
    n=2+k%4
    d=[.25,1.25][k%2]
    init=np.kron(plus,np.eye(n)[0])
    H0=np.kron(I,8*herm(n))+np.kron(d*B,np.eye(n))
    V,W=interaction(n),interaction(n)
    def H(t):
        w=.5+.5*np.sin(7*t)
        return H0+w*V+(1-w)*W
    sol=solve_ivp(lambda t,z:-1j*(H(t)@z),(0,.75),init,method='DOP853',dense_output=True,atol=1.e-14,rtol=1.e-12)
    def frame(t):
        z=sol.sol(t)
        return point(t,z,-1j*(H(t)@z),d)
    slack=[];speed=[]
    for t in np.linspace(0.,.75,151):
        r,v=frame(t)
        slack.append(1-np.cos(2*t)-abs(r-1))
        speed.append(4*(1-abs(r)**2)-abs(v)**2)
        if k<8:curves.append(dict(case=k,t=t,x=r.real,y=r.imag,speed=abs(v),limit=2*np.sqrt(max(0.,1-abs(r)**2))))
    assert min(speed+slack)>-1.e-8
    r,v=frame(T)
    obs=(r*np.exp(-1j*(d-.75)*T)).imag
    checks.append(dict(case=k,frequency=d,margin=min(slack),speed_slack=min(speed),reading=obs))
    assert obs*(1 if d<.75 else -1)>=np.sin(.5*T)-(1-np.cos(2*T))-1.e-8
    if k<3:
        # Lift the independently computed interior trajectory to a single pure spin.
        # Start just inside to avoid the removable ratio 0/0 on the rim.
        t0=.01
        r0=frame(t0)[0]
        z0=np.sqrt(1-abs(r0)**2)
        initial=np.array([np.sqrt((1+z0)/2),r0/np.sqrt(2*(1+z0))])
        def spin(t,z):
            r,v=frame(t)
            zz=np.sqrt(1-abs(r)**2)
            return -1j*((-v.imag*X+v.real*Y)@z)/(2*zz)
        for tol in [1.e-5,1.e-8,1.e-11]:
            grid=np.linspace(t0,.55,91)
            q=solve_ivp(spin,(t0,.55),initial,t_eval=grid,rtol=tol,atol=tol*.01,method='DOP853')
            err=max(abs(values(q.y[:,j])-frame(t)[0]) for j,t in enumerate(grid))
            lift.append(dict(case=k,tol=tol,error=err))
        assert err<1.e-8
        for N in (10,40,160,640,2560,5120):
            z=init
            for j in range(N):
                z=expm(-1j*T/N*H(T*(j+.5)/N))@z
            lift.append(dict(case=k,tol='steps_'+str(N),error=np.linalg.norm(z-sol.sol(T))))
        assert lift[-1]['error']<1.e-8
save('disk-tests',checks)
save('disk-steps',lift)
save('disk-data',curves)
controls=[]
for t in np.linspace(.001,.75,100):
    radius=1-np.cos(2*t)
    r=values(expm(-1j*t*Y)@plus)
    wrong=values(expm(-2j*t*B)@plus)
    assert abs(abs(r-1)-radius)<1.e-9 and abs(wrong-1)>radius
    controls.append(dict(t=t,radius=radius,motion=abs(r-1),longitudinal=abs(wrong-1)))
save('disk-controls',controls)
fig,(a,b)=figure('disk','A hidden transverse interaction has to move inward first',size=(10.4,3.85))
ang=np.linspace(-np.pi/2,np.pi/2,300)
a.plot(np.cos(ang),np.sin(ang),color=gray,ls='--',lw=1)
for k in range(8):
    r=[v for v in curves if v['case']==k]
    a.plot([v['x'] for v in r],[v['y'] for v in r],color=blue,alpha=.7)
a.plot([1],[0],'o',color=orange)
a.set(xlim=(.48,1.04),ylim=(-.22,.22),aspect='equal',xlabel='X in rotating frame',ylabel='Y in rotating frame',title='Eight hidden systems')
t=np.linspace(.001,.32,151)
b.plot(t,np.sin(.5*t),color=blue,label='Free signal')
b.plot(t,1-np.cos(2*t),color=orange,label='Error ceiling')
b.axvline(T,color=gray,ls=':',label='Test time')
b.set(xlabel='Time',ylabel='Signed mean magnitude',title='One final spin reading')
b.legend(fontsize=8)
finish(fig,"disk")
print(np.ceil(2*np.log(1000)/(np.sin(.5*T)-(1-np.cos(2*T))-.003)**2),max(r['error'] for r in lift if r['tol']==1.e-11))
