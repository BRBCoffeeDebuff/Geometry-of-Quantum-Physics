"""A fixed two-mode wait and the price of nearly periodic responses."""
from common import np,save,figure,finish,blue,green,orange,gray
from fractions import Fraction as F
from math import pi,sqrt
from scipy.integrate import quad
from scipy.special import roots_legendre
name='onewait'
rng=np.random.default_rng(79003)
n=20000
base=np.arccos(1/3)
def spin(x):
    c=x[:,0].conj()*x[:,1]
    return np.stack([2*c.real,2*c.imag,abs(x[:,0])**2-abs(x[:,1])**2],axis=1)
def rotate(x,theta,axis):
    c,s=np.cos(theta),np.sin(theta)
    a=np.eye(3)[axis]
    return c*x+s*np.cross(a,x)+(1-c)*(x@a)[:,None]*a
H=np.array([[1,1],[1,-1]])/sqrt(2)
def delay(x,theta,axis):
    # Two tones, angular frequency difference 2pi GHz in inverse ns.
    t=theta/(2*pi)
    U=np.diag(np.exp(-2j*pi*t*np.array([101.,100.])))
    if axis==0:U=H@U@H
    return x@U.T
def unit(x):return x/np.linalg.norm(x,axis=1,keepdims=True)
inp=unit(rng.normal(size=(n,2))+1j*rng.normal(size=(n,2)))
mid=unit(rng.normal(size=(n,2)))*np.exp(2j*pi*rng.random((n,1)))
def linear(x):return (1+x[:,2])/2
def vertical(x):return (1+x[:,2]**3)/2
def bump(z):
    t=(z-.91)/.03
    return np.exp(1-1/np.maximum(1-t*t,1e-250))
def high(x,m):
    return linear(x)+.025*bump(x[:,2])*np.sin(2*m*np.arctan2(x[:,1],x[:,0]))
def diff(x,y,law):
    s=np.linalg.norm(x-y,axis=1)/2
    v=(y-x)/np.where(s[:,None]>0,2*s[:,None],1.)
    return (law(y)-law(x)-s*(law(v)-law(-v)))/(1+s)
data=[]
for tag,theta,m in [('nominal',base,3),('quarter',pi/2,2),('third',2*pi/3,3),('extra',1.0,3)]:
    for a,t in [(2,inp),(0,mid)]:
        x=spin(t)
        y=spin(delay(t,theta,a))
        err=np.max(abs(y-rotate(x,theta,a)))
        f=np.max(abs(diff(x,y,linear)))
        dz=np.max(abs(diff(x,y,vertical)))
        b=np.max(abs(diff(x,y,lambda x:high(x,m))))
        assert max(err,f)<1e-10 and (dz<1e-10 if a==2 else dz>.01)
        if tag in ['quarter','third'] or a==0:assert b<1e-10
        data.append(dict(case=tag,axis=a,wait_ns=theta/(2*pi),peak_order=2*m,
            method_error=err,linear_error=f,vertical_error=dz,high_error=b))
save(name+'-data',data)
# Equatorial Fourier equation. For even k use sin(k alpha)=0 iff cos(k theta)=1.
# For odd k, sin(k alpha)^2=sin(alpha)^2 requires cos(k theta)=cos(theta).
a,b=1,1
orders=[]
for k in range(1,161):
    value=F(b,3**k)
    allowed=value==(1 if k%2==0 else F(1,3))
    assert allowed==(k==1)
    alpha=base/2
    gap=np.sin(k*alpha)-np.sin(alpha)*np.sin(pi*k/2)
    orders.append(dict(k=k,cos_multiple=value,needed='1' if k%2==0 else '1/3',
                       passes_square=int(allowed),signed_sine_gap=gap))
    a,b=b,2*b-9*a
save(name+'-orders',orders)

# Exact RMS nonaffine departure is independent of m by azimuthal integration.
rms=.025*sqrt(quad(lambda z:bump(z)**2,.88,.94)[0]/4)
t,w=roots_legendre(200)
z=.91+.03*t
assert abs(.025*sqrt(.03*(w@bump(z)**2)/4)-rms)<1e-12
axis=spin(inp)
mer=spin(mid)
kk=np.arange(1,1000001)
gap=abs(np.sin(kk*base))
chosen=kk[gap==np.minimum.accumulate(gap)]
trials=[]
for m in chosen:
    f=lambda x:high(x,m)
    bnd=.05*abs(np.sin(m*base))
    d=np.max(abs(diff(axis,rotate(axis,base,2),f)))
    c=np.max(abs(diff(mer,rotate(mer,base,0),f)))
    az=pi/(4*m)
    pt=np.array([[sqrt(1-.91**2)*np.cos(az),sqrt(1-.91**2)*np.sin(az),.91]])
    hidden=float((f(pt)-linear(pt))[0])
    assert abs(hidden-.025)<1e-12 and d<=bnd+5e-10 and c<5e-10
    trials.append(dict(m=m,order=2*m,rms=rms,at_peak=hidden,upper_bound_float=bnd,random_largest=d,second=c))
save(name+'-trials',trials)
# A height-only example invisible on the first axis even with exact opposite calibrations.
# Centered on the equator, with a small exponent giving nearly constant successive values.
tests=[]
for j in [1,4,16,64,256,1024,4096]:
    power=1/j
    def law(x):return linear(x)+.2*(1-abs(x[:,2]).clip(0,1)**power)
    # For the commanded meridian, evaluate the real rotation directly.
    # The auxiliary points have exactly opposite heights, so their even terms cancel.
    zz=np.linspace(0,1,10001)
    q=np.c_[np.sqrt(1-zz**2),np.zeros_like(zz),zz]
    v=np.max(abs(diff(q,rotate(q,base,0),law)))
    limit=.2*(1-(1/3)**power)/(1+np.sin(base/2))
    assert v<=.2*(1-(1/3)**power)+1e-11 and v>=limit-1e-11
    tests.append(dict(exponent=power,exact_equator=.2,meridian_max=v,upper=.2*(1-(1/3)**power)))
save(name+'-controls',tests)
fig,(a,b)=figure(name,'What a fixed wait sees and what it misses',(11,4.2))
t=np.linspace(0,2*pi,500)
a.plot(np.cos(t),np.sin(t),lw=1,color=gray)
# Meridional family shown in projection to the y,z components.
A=np.array([0,1]);B=np.array([-np.sin(base),np.cos(base)])
for k in [.42,1.]:
    v=np.array([A,B])*k
    a.plot(*v.T,'o-',color=blue,lw=1.7)
for v in [A,B]:a.plot([0,v[0]],[0,v[1]],color=blue,ls=':',lw=1.3)
u=(B-A)/np.linalg.norm(B-A)
a.plot([-u[0],u[0]],[-u[1],u[1]],'o--',color=orange,label='Same auxiliary pair')
a.text(.05,.93,'Input',fontsize=9)
a.text(-1.25,.5,'After wait',fontsize=9)
a.set(aspect='equal',title='Two meridian inputs seen from the side',xlabel='Second coordinate',ylabel='Height',xlim=(-1.3,1.3),ylim=(-1.15,1.1))
a.legend(fontsize=8,loc='lower left')
b.loglog(chosen,[r['upper_bound_float'] for r in trials],'o-',color=blue,lw=2,label='Largest possible gap, upper bound')
b.loglog(chosen,[r['random_largest'] for r in trials],'.--',color=green,label='Largest sampled gap')
b.axhline(.025,ls='--',color=orange,label='Hidden probability change')
b.set(title='A rapidly varying reader can escape both checks',xlabel='Number of pairs of oscillations around the axis',
      ylabel='Absolute probability difference',ylim=(1e-8,.3))
b.legend(fontsize=8)
finish(fig,name)
