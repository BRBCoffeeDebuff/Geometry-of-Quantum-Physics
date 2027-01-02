"""Shortest path to a longitude, compared with explicit laboratory spin fields."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad,solve_ivp
from scipy.linalg import expm
from scipy.optimize import minimize_scalar
I=np.eye(2)
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
Z=np.diag([1.,-1.])
B=(I-Z)/2
plus=np.ones(2,complex)/np.sqrt(2)
def xyz(z):return np.array([np.vdot(z,P@z).real for P in (X,Y,Z)])
def target(alpha):return np.sqrt(alpha*(np.pi-alpha))
def reach(L):
    if L>=np.pi/2:return np.pi/2
    return np.pi/2-np.sqrt((np.pi/2)**2-L**2)
def critical(D):return 2*np.pi*D/(D**2+16)
def curve(p,s):
    m=np.hypot(1.,p)
    return np.exp(-1j*p*s)*(np.cos(m*s)+1j*p/m*np.sin(m*s)),np.sin(m*s)/m
def path(omega,p,rate,T,k=None):
    def gen(t):
        h=-1j*rate*np.exp(-1j*(omega+2*rate*p)*t)
        return omega*B+h.real*X+h.imag*Y
    if k is None:
        y=solve_ivp(lambda t,z:-1j*gen(t)@z,(0.,T),plus,atol=2.e-14,rtol=2.e-12,method='DOP853')
        assert y.success
        return xyz(y.y[:,-1])
    v=plus.copy()
    for j in range(k):v=expm(-1j*T/k*gen((j+.5)*T/k))@v
    return xyz(v)
def design(D,T):
    diff=np.angle(np.exp(1j*D*T))
    a=abs(diff)/2
    L=target(a)
    if a<1.e-13:return 0.,0.,a
    return np.sign(diff)*(np.pi/2-a)/L,L/(2*T),a
tests=[];rows=[];steps=[];angles=[]
for a in np.linspace(.01,1.56,47):
    def cost(p):
        top=np.arctan2(1.,p)
        return p*a+quad(lambda t:np.sqrt(max(0.,1-(p*np.tan(t))**2)),0,top,epsabs=1.e-11,epsrel=1.e-11)[0]
    q=minimize_scalar(cost,bounds=(0,100),method='bounded',options={'xatol':1.e-12})
    assert abs(q.fun-target(a))<1.e-8
    angles.append(dict(angle=a,length=target(a),quadrature=q.fun,p=q.x,exact=(np.pi/2-a)/target(a)))
save("meridian-angles",angles)
for D in [1.,4.,8.,20.]:
    for T in [.125,.3,critical(D),.5,np.pi/4,1.,2*np.pi/D,3*np.pi/D]:
        p,rate,a=design(D,T)
        possible=rate<=1+1.e-10
        # When impossible, compare the true maximum angle trajectories instead.
        if not possible:
            m=np.pi/(4*T)
            p=np.sign(p or 1)*np.sqrt(m*m-1)
            rate=1.
        pair=[]
        for sign in [-1,1]:
            omega=.25+(1+sign)*D/2
            v=path(omega,sign*p,rate,T)
            w,z=curve(sign*p,2*rate*T)
            w*=np.exp(-1j*omega*T)
            discrepancy=np.linalg.norm(v-[w.real,w.imag,z])
            assert discrepancy<1.e-8
            pair.append(v)
            tests.append(dict(delta=D,T=T,sign=sign,p=sign*p,amplitude=rate,
                              x=v[0],y=v[1],z=v[2],error=discrepancy))
        dist=np.linalg.norm(pair[0]-pair[1])/2
        assert (dist<1.e-8)==possible
        margin=0 if possible else np.cos(2*T)*np.sin(a-reach(2*T))
        N=int(np.ceil(2*np.log(1000)/(margin-.003)**2)) if margin>.003 else ''
        rows.append(dict(delta=D,T=T,halfangle=a,required=target(a),available=2*T,
                         coincide=int(possible),witness_distance=dist,margin=margin,shots=N))
    p,rate,a=design(D,critical(D))
    # Explicit convergence of a second propagation scheme on the critical design.
    ref=path(.25+D,p,rate,critical(D))
    for k in [16,64,256,1024,4096,8192,16384,32768]:
        val=path(.25+D,p,rate,critical(D),k)
        steps.append(dict(delta=D,k=k,defect=np.linalg.norm(val-ref)))
        if steps[-1]['defect']<1.e-9:break
    assert steps[-1]['defect']<1.e-8
save('meridian-tests',tests)
save('meridian-data',rows)
save('meridian-steps',steps)
# A commuting longitudinal perturbation can cancel the gap difference outright.
for t in [.125,.3]:
    assert np.linalg.norm(expm(-1j*.25*B*t)@plus-expm(-1j*(1.25*B-B)*t)@plus)<1.e-12
    c=expm(-1j*Y*t)@plus
    assert abs(xyz(c)[1])<1.e-12 and abs(xyz(c)[0]-np.cos(2*t))<1.e-12
fig,(a,b)=figure('meridian','How long can two possible frequencies stay distinct?',size=(10.6,4.1))
T=critical(1.)
p,rate,angle=design(1.,T)
for sign,col,label in [(-1,blue,'Lower frequency'),(1,orange,'Higher frequency')]:
    w,z=curve(sign*p,np.linspace(0,2*T,201))
    w*=np.exp(-1j*sign*angle)
    a.plot(w.real,w.imag,color=col,label=label)
    a.plot(w.real[0],w.imag[0],'.',color=col,ms=12)
a.plot(w.real[-1],w.imag[-1],'o',color=green,label='Same final spin')
th=np.linspace(-.35,.35,151)
a.plot(np.cos(th),np.sin(th),':',color=gray)
a.set(xlim=(.83,1.025),ylim=(-.245,.245),aspect='equal',title='First meeting',xlabel='X',ylabel='Y')
a.legend(fontsize=8,loc='center right',bbox_to_anchor=(-.5,.5))
t=np.linspace(0.,.7,301)
b.plot(t,target(t/2),color=blue,label='Required length')
b.plot(t,2*t,color=orange,label='Available length')
b.axvline(T,color=gray,ls=':')
b.plot(T,2*T,'o',color=green,label=f'First meeting at {T:.3f}')
b.legend(fontsize=8)
b.set(title='Frequency difference 1, interaction ceiling 1',xlabel='Wait',ylabel='Length in the disk metric')
finish(fig,'meridian')
print(rows[1:3])
