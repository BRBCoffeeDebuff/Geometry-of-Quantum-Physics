"""Phase of a controlled optical cycle, in the tutorial conventions of Note 68I."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
from math import factorial,exp
rng=np.random.default_rng(68009)
I=np.eye(2)
S=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
def z(t,s):
    return np.stack([np.sqrt(1-t)+0j*s,np.sqrt(t)*np.exp(-1j*s)],axis=-1)
def lift(t,R,sign):
    def equation(s,y):
        v=R@z(t,sign*s)
        w=R@np.array([0,-1j*sign*np.sqrt(t)*np.exp(-1j*sign*s)])
        P=np.outer(v,v.conj())
        dP=np.outer(w,v.conj())+np.outer(v,w.conj())
        return (dP@P-P@dP)@y
    start=R@z(t,0.)
    sol=solve_ivp(equation,(0,2*np.pi),start,rtol=1e-12,atol=2e-14,method="DOP853")
    assert sol.success
    v=sol.y[:,-1]
    a=np.vdot(start,v)
    assert np.linalg.norm(v-start*a)<1e-9
    return a
def polygon(t,n):
    v=z(t,np.linspace(0,2*np.pi,n+1))
    a=(v[:-1]*v[1:].conj()).sum(axis=1)
    return np.prod(a/abs(a))
def series(y,nu,theta):
    # Direct matrix element, both with and without inter-number coherence.
    a=np.array([np.sqrt(exp(-nu)*nu**k/factorial(k))*np.exp(1j*k*theta) for k in range(32)])
    d=np.diag(y**np.arange(len(a)))
    rho=np.outer(a,a.conj())
    v=np.trace(rho@d)
    assert abs(v-np.trace(np.diag(np.diag(rho))@d))<1e-11
    return v
rows=[]
for t in [0,.127,.25,.369,.5,.835,1]:
    target=np.exp(2j*np.pi*t)
    y=lift(t,I,1)
    assert max(abs(y-target),abs(lift(t,S,1)-y),abs(lift(t,S,-1)-y.conjugate()))<1e-9
    cc=series(y,1,.73)
    assert abs(cc-np.exp(target-1))<1e-9
    err=[abs(polygon(t,k)-y) for k in [32,128,512,2048]]
    if t not in (0,.5,1):
        assert all(14<u/v<18 for u,v in zip(err,err[1:]))
    assert err[-1]<1.1e-6
    rows.append(dict(cap=t,fock_re=y.real,fock_im=y.imag,coherent_re=cc.real,coherent_im=cc.imag,
        lift_error=abs(y-target),**{'error_'+str(n):e for n,e in zip([32,128,512,2048],err)}))
save("twocaps-data",rows)
# A controlled unitary on an open path need not give a unit-modulus fringe.
a=abs(np.vdot(z(.5,0.),z(.5,np.pi)))
assert a<1e-10
caps=[]
for nu in [0,.5,1,1.25,2]:
    for t in [.127,.5,.835]:
        north=np.exp(2j*np.pi*t*nu)
        south=np.exp(2j*np.pi*(t-1)*nu)
        assert abs(abs(north-south)-2*abs(np.sin(np.pi*nu)))<1e-10
        caps.append(dict(action=nu,t=t,gap=abs(north-south),open_equator=a,
            coherent_abs=abs(series(lift(t,I,1),nu,.45))))
save("twocaps-caps",caps)
trials=[]
N=2000
for case in ["one","Glauber"]:
    for eta in [1.,.975,.8,.5]:
        n=np.ones(N,int) if case=="one" else rng.poisson(1.,N)
        arrived=rng.binomial(n,eta)
        v=1-2*(arrived%2)
        expected=1-2*eta if case=="one" else exp(-2*eta)
        se=np.sqrt((1-expected**2)/N)
        assert abs(v.mean()-expected)<=5*se+1e-10
        trials.append(dict(case=case,eta=eta,count=N,minus=(v<0).sum(),measured=v.mean(),
                           theory=expected,se=se,reject_one=bool(v.mean()>-.5)))
save("twocaps-trials",trials)
t=np.linspace(0,1,501)
fig,(ax,bx)=figure("twocaps","What phase does the same circuit return?",(9.6,3.7))
for n,color in [(1,blue),(.5,orange)]:
    for u,ls,tag in [(t,'-','north'),(t-1,'--','south')]:
        ax.plot(t,np.cos(2*np.pi*n*u),ls,color=color,label=f"{n:g} unit, {tag}")
ax.set(xlabel="fraction of sphere inside loop",ylabel="real fringe from each disk",xlim=(0,1))
ax.legend(ncol=2,fontsize=8,loc="lower center",bbox_to_anchor=(.5,1.))
y=np.exp(2j*np.pi*t)
for a,c,label in [(y,blue,"exactly one"),(np.exp(y-1),green,"mean one, coherent")]:
    bx.plot(t,a.real,color=c,label=label)
    bx.scatter([.5],[a[250].real],color=c,zorder=4)
bx.set(xlabel="fraction of sphere inside loop",ylabel="real control fringe",xlim=(0,1))
bx.legend(fontsize=8,loc="lower center",bbox_to_anchor=(.5,1.),ncol=2)
finish(fig,"twocaps")
