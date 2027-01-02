"""Exact time / absence comparison with common controls and charged endpoint pulses."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import solve_ivp,quad
from scipy.special import ellipj,ellipk,ellipkinc
from scipy.optimize import brentq
rng=np.random.default_rng(630401)
def duration(U,k):
    return 2*(ellipk(k*k)-ellipkinc(np.pi/2-U,k*k))
def costs(U,k):
    def f(a):
        x=np.cos(a)**2
        return (1-k*x)/np.sqrt(1-k*k*x)
    return quad(f,0,U,epsabs=3.e-13,epsrel=3.e-13)[0]
def best(U,s):
    if abs(2*U-s)<1.e-10:return 0.,U
    assert s>2*U
    k=brentq(lambda t:duration(U,t)-s,0,1-1.e-14,xtol=5.e-15)
    return k,costs(U,k)
def schedule(s,k):
    return k/2*ellipj(ellipk(k*k)-s/2,k*k)[1]
# basis marked r, unmarked e, marked b
Y=np.array([[0,-1j,0],[1j,0,0],[0,0,0]])
R=np.array([[0,0,0],[0,0,-1j],[0,1j,0]])
P=np.diag([0.,1.,0.])
target=np.array([1,0,1j])/np.sqrt(2)
def launch(S,k,sign,reverse=False,edge=0,profile=False):
    H=sign*.5*P
    angle=np.arccos(k)/2
    z=np.array([1.,0,0,0],complex)
    def evolve(t,f,z,dense=False):
        def ode(t,u):
            return np.r_[-1j*(H+f(t))@u[:3],abs(u[1])**2]
        r=solve_ivp(ode,[0,t],z,method='DOP853',atol=1.e-14,rtol=5.e-13,dense_output=dense)
        assert r.success
        return r.y[:,-1],r.sol
    if edge:
        z,_=evolve(edge,lambda _:angle*Y/edge,z)
    else:
        z[:3]=expm(-1j*angle*Y)@z[:3]
    z,path=evolve(S,lambda x:schedule(S-x if reverse else x,k)*Y,z,profile)
    if edge:
        z,_=evolve(edge,lambda _:np.pi/2*R/edge,z)
    else:
        z[:3]=expm(-1j*np.pi/2*R)@z[:3]
    return z,abs(np.vdot(target,z[:3]))**2,path
def midpoint(S,k,n):
    ds=S/n;g=schedule(ds*(np.arange(n)+.5),k)
    a,b=np.sqrt([(1+k)/2,(1-k)/2]);w=0.
    rate=np.hypot(.25,g)
    c=np.cos(rate*ds);m=np.sin(rate*ds)/rate
    # high gap. Remove scalar phase in this block.
    for x,y,h in zip(c-.25j*m,c+.25j*m,g*m):
        w+=abs(b)**2
        a,b=x*a-h*b,h*a+y*b
    return abs(a-1j*b)**2/2,(w+(abs(b)**2-(1-k)/2)/2)*ds
def randcase(i):
    # Propagate two six-state systems, with exact segment integrals.
    P=np.diag([0.]*3+[1.]*3)
    u=np.eye(6,dtype=complex)[0]
    z=[u,u];w=np.zeros(2)
    S=rng.uniform(.25,9.5)
    t=S/8
    for j in range(8):
        x=rng.normal(size=(6,6))+1j*rng.normal(size=(6,6))
        for b in range(2):
            h=(x+x.conj().T)/4+(.5-b)*P
            e,V=np.linalg.eigh(h);y=V.conj().T@z[b]
            a=t*(e[:,None]-e[None,:])/2
            w[b]+=t*np.vdot(y,(V.conj().T@P@V*np.sinc(a/np.pi)*np.exp(1j*a))@y).real
            z[b]=expm(-1j*t*h)@z[b]
    U=np.arccos(abs(np.vdot(*z)))
    k,low=best(U,S)
    assert low<=w.mean()+1.e-8
    return dict(case=i,S=S,angle=U,actual=w.mean(),minimum=low,k=k)
rows=[];broken=[];steps=[];paths=[]
for D in [.3,.8,1.]:
    U=np.arcsin(D)
    for S in [2*U,2*U+.4,4.,2*np.pi,9.,12.]:
        k,C=best(U,S)
        check=quad(lambda x:2/np.sqrt(1-(k*np.cos(x))**2),0,U,epsabs=1.e-12)[0]
        assert abs(check-S)<1.e-8
        z,p,l=launch(S,k,1,profile=True)
        x,q,h=launch(S,k,-1,profile=True)
        achieved=(z[-1]+x[-1]).real/2
        err=max(abs(achieved-C),abs(q-p-D),abs(q+p-1),abs(z[1]),abs(x[1]))
        assert err<1.e-8
        rows.append(dict(D=D,S=S,k=k,integral=C,propagated=achieved,low=p,high=q,
                         loss=abs(z[1])**2,initial=(1-k)/2,check=err))
        if S==2*np.pi and D==1.:
            K=k
            for n in [512,2048,8192,32768,131072]:
                prob,area=midpoint(S,k,n)
                steps.append(dict(n=n,prob=prob,area=area,error=max(abs(prob-q),abs(area-achieved))))
            assert steps[-1]['error']<1.e-8
            for s in np.linspace(0,S,301):
                a,b=l(s),h(s)
                c=np.vdot(a[:3],b[:3])
                assert abs(c-ellipj(ellipk(k*k)-s/2,k*k)[0]*np.exp(1j*(1-k)*s/2))<1.e-8
                paths.append(dict(t=s,x=c.real,y=c.imag,p=abs(b[1])**2,field=schedule(s,k)))
            for rev,edge in [(True,0),(False,.5),(False,.1),(False,.02),(False,.004),(False,.0008)]:
                a,p,_=launch(S,k,1,rev,edge)
                b,q,_=launch(S,k,-1,rev,edge)
                actual=(a[3]+b[3]).real/2
                lower=best(np.arcsin(min(1.,abs(p-q))),S+2*edge)[1]
                assert actual>=lower-1.e-8
                broken.append(dict(reverse=int(rev),edge=edge,time=S+2*edge,
                                  signal=q-p,cost=actual,minimum=lower,down=abs(b[1])**2))
save('arc-data',rows);save('arc-controls',broken);save('arc-steps',steps)
save('arc-tests',[randcase(i) for i in range(64)]);save('arc-series',paths)
fig,(a,b)=figure('arc','The shortest overlap path depends on the time allowed',size=(10.25,3.9))
for k,label,col in [(0.,'Fastest',gray),(K,'Time 2π',blue),(.9999,'More time',green)]:
    S=2*ellipk(k*k)
    t=np.linspace(0,S,501)
    c=ellipj(ellipk(k*k)-t/2,k*k)[0]*np.exp(1j*(1-k)*t/2)
    a.plot(c.real,c.imag,color=col,label=label)
a.scatter([p['x'] for p in paths[::30]],[p['y'] for p in paths[::30]],c=orange,s=14,zorder=4,label='Direct evolution')
a.set(xlabel='Real overlap',ylabel='Imaginary overlap',ylim=(-.05,.61),xlim=(-.05,1.05))
a.legend(loc='upper center',bbox_to_anchor=(.5,.53),fontsize=8,ncol=2)
ks=np.tanh(np.linspace(0,5.4,220))
b.plot(2*ellipk(ks**2),[costs(np.pi/2,k) for k in ks],color=blue,label='Lower limit')
b.scatter([2*np.pi],[costs(np.pi/2,K)],color=blue)
b.scatter([2*np.pi],[3*np.pi/8],color=orange,marker='s',label='Square pulse')
b.axhline(1,ls='--',color=green,label='Unlimited time')
b.set(xlabel='Duration × frequency difference',ylabel='Cost for perfect contrast',ylim=(.97,1.6))
b.legend(loc='upper right',fontsize=8)
finish(fig,'arc')
print(rows[-3],steps[-1])
