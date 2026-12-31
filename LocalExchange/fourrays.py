"""Maxwell-type local normalization. Two transverse modes and a hidden slow component."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import pi,sqrt
from scipy.linalg import null_space,expm
from scipy.stats import binom
rng=np.random.default_rng(70017)
I=np.eye(3)
A=np.diag([1.,-1.,0.])
T=pi/2
v=.5
def unit(x):
    return x/np.linalg.norm(x,axis=-1,keepdims=True)
def weights(k,A):
    r=k@k
    L=np.cross(k,A@k)
    D=np.outer(L,L)/r
    return r*I-np.outer(k,k)-D,D
def response(k,t,A):
    H,D=weights(k,A)
    return H*np.cos(t*np.linalg.norm(k))+D*np.cos(v*t*np.linalg.norm(k))
def basis(k):
    return null_space(k[None,:])
def measure(k,A):
    U=basis(k)
    H,D=weights(k,A)
    assert min(np.linalg.eigvalsh(H))>-1e-9 and min(np.linalg.eigvalsh(D))>-1e-9
    assert np.linalg.norm((H+D)@k)<1e-9
    # Realize a matched filter via an isometry to two independent oscillator banks.
    def root(M):
        w,g=np.linalg.eigh(U.T@M@U)
        return (g*np.sqrt(np.maximum(0,w)))@g.T
    V=np.vstack((root(H),root(D)))
    assert np.linalg.norm(V.T@V-np.eye(2))<1e-9
    op=expm(1j*T*np.diag([1.,1.,v,v]))
    R=(V.T@op@V).real
    assert np.linalg.norm(R-U.T@response(k,T,A)@U)<1e-9
    ans=np.trace(R)/2
    assert abs(ans-np.cos(v*T)*np.linalg.norm(np.cross(k,A@k))**2/2)<1e-9
    return ans,np.linalg.eigvalsh(R)
diag=unit(np.ones(3))
data=[]
for key,u in zip(('x','y','z','diagonal','edge'),[*I,diag,unit(np.array([1.,1.,0.]))]):
    C,e=measure(u,A)
    data.append(dict(direction=key,mean=C,low=e[0],high=e[-1],ideal=(1+C)/2))
save('fourrays-data',data)
# Independent scalar kernel from angular integration over physical shells.
grid=[]
for k in (.001,.8,3.,10.):
    for n in (6,12,24,48):
        z,h=np.polynomial.legendre.leggauss(n)
        speeds=(1+v)/2+(1-v)*z/2
        for m in (6,12,24,48):
            x,g=np.polynomial.legendre.leggauss(m)
            angular=np.cos(T*k*np.outer(speeds,x))@(g/2)
            val=T*T*(1-v)/2*((h*speeds)@angular)
            exact=2*np.sin((1+v)*T*k/2)*np.sin((1-v)*T*k/2)/k**2
            grid.append(dict(k=k,shells=n,angles=m,value=val,exact=exact,error=abs(val-exact)))
    assert abs(val-exact)<1e-9
save('fourrays-shells',grid)
# A fourth direction in a coordinate plane can still fail with a repeated eigenvalue.
B=np.diag([1.,1.,-1.])
assert all(measure(u,B)[0]<1e-9 for u in [*I,unit(I[0]+I[1])])
assert measure(diag,B)[0]>.1
random=[]
for j in range(300):
    U=unit(rng.normal(size=(3,3))).T
    while np.linalg.cond(U)>35:
        U=unit(rng.normal(size=(3,3))).T
    M=U@A@np.linalg.inv(U)
    M/=np.linalg.norm(M,ord=2)
    base=max(measure(u,M)[0] for u in U.T)
    n=unit(U@rng.choice([-1,1],3))
    extra=measure(n,M)[0]
    assert base<1e-9 and extra>1e-9
    k=unit(rng.normal(size=3))
    L=np.cross(k,M@k)
    # Verify the predicted quartic curvature for a random orientation.
    t=.83
    h=.008
    expected=(1-v*v)*np.outer(L,L)
    def difference(h):
        P=I-np.outer(k,k)
        return 2*(response(h*k,t,M)/(h*h)-P*np.cos(h*t))/(h*t)**2
    refined=(4*difference(h)-difference(2*h))/3
    assert np.max(abs(refined-expected))<1e-9
    random.append(dict(index=j,condition=np.linalg.cond(U),axes=base,extra=extra,
                       finite_difference=max(abs(refined-expected).ravel())))
save('fourrays-random',random)
def sphere(n):
    i=np.arange(n)
    z=1-2*(i+.5)/n
    phi=pi*(3-sqrt(5))*i
    return np.column_stack((np.sqrt(1-z*z)*np.cos(phi),np.sqrt(1-z*z)*np.sin(phi),z))
sky=[]
for n in (32,128,512,2048,8192,32768):
    V=sphere(n)
    L=np.cross(V,V@A)
    f=np.sum(L*L,axis=1)
    sky.append(dict(n=n,mean=f.mean(),peak=max(f),limit=.4))
assert abs(f.mean()-.4)<1e-9
save('fourrays-sky',sky)
trials=[]
for name,w,err in [('free',np.zeros(2),.005),('slow',measure(diag,A)[1],-.005)]:
    rate=.4*(1+np.mean(w))+err
    risk=binom.sf(2219,5000,rate) if err>0 else binom.cdf(2219,5000,rate)
    assert risk<.001
    for n in (50000,500000):
        hit=rng.random(n)<.4*(1+rng.choice(w,n))+err
        se=sqrt(rate*(1-rate)/n)
        assert abs(hit.mean()-rate)<5*se
        trials.append(dict(case=name,N=5000,cut=2220,rate=rate,risk=risk,n=n,observed=hit.mean(),se=se))
save('fourrays-trials',trials)
fig,(a,b)=figure('fourrays','A transverse wave can hide a slower component from all three axes',(11.6,4.4))
phi,th=np.meshgrid(np.linspace(0,2*pi,361),np.linspace(-pi/2,pi/2,181))
s=np.cos(th)**2
color=a.pcolormesh(phi*180/pi,th*180/pi,.5*(s-(s*np.cos(2*phi))**2),cmap='YlGnBu',shading='auto',vmin=0,vmax=.5)
a.scatter([0,90,0],[0,0,90],s=45,facecolor='white',edgecolor=gray,clip_on=False,zorder=5,label='axes')
a.scatter([45],[np.arcsin(1/sqrt(3))*180/pi],color=orange,s=55,label='diagonal',zorder=5)
a.set(xlabel='azimuth (degrees)',ylabel='elevation (degrees)',title='Slow fraction averaged over both polarizations')
a.legend(loc='lower right',ncol=2,fontsize=9,frameon=True)
fig.colorbar(color,ax=a,shrink=.82)
t=np.linspace(0,pi,200)
b.plot(t/pi,np.cos(t),color=blue,label='all axes')
b.plot(t/pi,(2*np.cos(t)+np.cos(v*t))/3,color=orange,label='diagonal')
b.axvline(.5,color=gray,ls=':')
b.set(xlabel='time in units of π',ylabel='mean amplitude',title='The fourth direction reveals the split')
b.legend()
finish(fig,'fourrays')
