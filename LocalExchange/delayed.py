"""Time-resolved energy comparison for equal-energy translated pulses."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
from scipy.optimize import brentq
from math import pi
tests,data,trains=[],[],[]
def cap(w,D):
    if w==1: return D
    return 2*w*D**2/(np.sqrt((1-w)**2+4*w*D**2)+1-w)
def checked(test,n,x,y):
    tests.append(dict(test=test,size=n,value=x,reference=y))

def compare(F,G,w):
    assert max(abs(np.vdot(F,F)-1),abs(np.vdot(G,G)-1))<1.e-10
    r=min(1.,abs(np.vdot(F,G)))
    D=np.sqrt((1-r)*(1+r))
    excess=np.maximum(0,w*abs(G)**2-abs(F)**2).sum()
    assert excess<=cap(w,D)+1.e-9
    return r,excess,cap(w,D)
for w in [.62,.98,1.]:
    for b in [.25,.75,.95]:
        a=1/(w*b)
        rho=(1+a*b)/(a+b)
        for m in [3,12,48,192,768]:
            # Use finite trains, normalized afresh, padded with zero at the ends.
            k=np.arange(-m,m+1)
            H=np.exp(np.where(k<=0,-k*np.log(b),-k*np.log(a)))
            H/=np.linalg.norm(H)
            r,got,ceiling=compare(np.r_[H,0],np.r_[0,H],w)
            trains.append(dict(w=w,left_ratio=b,length=2*m+1,overlap=r,
                               limiting_overlap=rho,excess=got,upper=ceiling,gap=ceiling-got))
        assert abs(r-rho)<1.e-9 and abs(ceiling-got)<1.e-9
    # Cut away all but one slot on the ascending side.
    H=H[k>=-1]
    H/=np.linalg.norm(H)
    r,got,ceiling=compare(np.r_[H,0],np.r_[0,H],w)
    assert ceiling-got>1.e-4
    checked("broken train w="+str(w),len(H),got,ceiling)

# Smooth periodic pulse, integer harmonics. Frequencies are in inverse time units.
def pulse(K,M,shift,carrier=50):
    j=np.arange(-K,K+1)
    nu=carrier+j
    assert min(nu)>0
    c=np.exp(-j**2/36)
    c/=np.linalg.norm(c)
    lag=2*pi*shift/M
    def wave(v):
        f=np.zeros(M,complex)
        f[nu%M]=v
        return np.fft.ifft(f,norm='ortho')
    F=wave(c)
    G=wave(c*np.exp(-1j*nu*lag))
    assert np.max(abs(np.roll(F,shift)-G))<1.e-9
    r,got,B=compare(F,G,.98)
    # Compute the phase-optimized action norm with Fourier coefficients.
    freq=c**2/nu
    cross=freq@np.exp(-1j*nu*lag)
    action=2*(freq.sum()-abs(cross))
    width=np.linalg.norm(c*j)
    assert 1-r**2<=min((lag*width)**2,max(nu)*action)+1.e-9
    assert abs(compare(F,1j*G,.98)[1]-got)<1.e-9
    return [r,got,B,width,action,max(nu)*action]
for K in [3,6,12,24,32]:
    for M in [256,1024,4096,16384]:
        r,g,B,s,A,U=pulse(K,M,M//64)
        data.append(dict(harmonic_radius=K,time_samples=M,overlap=r,
                         excess=g,ceiling=B,rms_bandwidth=s,action=A,energy_bound=U))
for carrier in [50,5000,500000]:
    _,v,_,_,t,bound=pulse(24,1024,16,carrier)
    assert abs(v-data[13]["excess"])<1.e-9
    checked("carrier action",carrier,t,bound)
    checked("carrier excess",carrier,v,data[13]["excess"])
assert pulse(24,1024,0)[1]<1.e-9

# Two tones with beat period 2 pi, integrated energy one. Inspect a small window.
for lag in [1.,.1,.01,.001,.0001]:
    def window(t):
        return quad(lambda s:np.sin((s-t)/2)**2/pi,-lag/8,lag/8,epsabs=1.e-25)[0]
    quiet=window(0)
    filtered=.98*.8*window(lag)
    threshold=(quiet+filtered)/2
    assert filtered>threshold>quiet
    checked("weaker filtered vs open in window",lag,filtered,quiet)
    checked("trigger threshold",lag,threshold,0.)
    # Integrating the whole period cannot reverse the inequality.
    full=quad(lambda s:np.sin((s-lag)/2)**2/pi,-pi,pi)[0]
    assert abs(full-1)<1.e-9

# Single switch to the previous terminal rule. The total budget includes both arms.
u=.0008
v=2*cap(.98,u)/9
checked("signed bias at LE=1 each",u,v,1.e-5)
assert v<1.e-5
for w in [1.,.98]:
    critical=brentq(lambda x:2*cap(w,x)/9-1.e-5,0.,1.)
    checked("critical rms delay",w,critical,1.e-5)
    print("w,critical",w,critical)
print("bias",v)
save("delayed-data",data)
save("delayed-tests",tests)
save("delayed-train",trains)

fig,(left,right)=figure("delayed","How much can timing change the optical comparison?",size=(9.9,3.95))
x=np.geomspace(1.e-5,.5,350)
for w,col,label in [(1.,orange,"Equal paths"),(.98,blue,"Filtered path 98%")]:
    left.loglog(x,cap(w,x),color=col,label=label,lw=2)
left.set(xlabel="Sine of angle between pulse histories",ylabel="Maximum excess energy fraction")
left.legend(fontsize=8)
k=np.arange(-10,11)
w=.98
b=.75
a=1/(w*b)
f=lambda j:np.exp(np.where(j<=0,-j*np.log(b),-j*np.log(a)))**2
norm=1/(1-b*b)+1/(a*a-1)
right.bar(k-.19,f(k)/norm,width=.38,color=blue,label="Open")
right.bar(k+.19,w*f(k-1)/norm,width=.38,color=orange,label="98%, delayed")
right.axvspan(.5,10.55,color=green,alpha=.09)
right.set(xlabel="Successive time slots",ylabel="Fraction of input energy in slot")
right.legend(fontsize=8)
finish(fig,"delayed")
