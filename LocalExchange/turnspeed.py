"""Work on two real rails. FFT uses actual fields, quadrature uses real-space pairs."""
from common import np,save,figure,finish,green,blue,orange,gray
from scipy.special import roots_legendre, expit
from scipy.integrate import cumulative_simpson,quad
from scipy.interpolate import CubicSpline

name="turnspeed"
pi=np.pi
eta=1/32
width=1/200
R=16
A=55*pi/64


def transition(n):
    s=np.linspace(0,1,n+1)
    v=s[1:-1]
    h=np.r_[0,expit(1/(1-v)-1/v),1]
    return CubicSpline(s,cumulative_simpson(h,x=s,initial=0))


def phase(t,a,L=R,integ=transition(1024)):
    # Even angle in units of eta. An additive constant has no effect on either energy.
    r=np.abs(t)
    x=r.copy()
    left=r<a
    right=r>L
    x[left]=a*(0.5+integ(r[left]/a))
    y=(r[right]-L)/L
    x[right]-=L*np.where(y>1,y-0.5,integ(np.minimum(y,1)))
    return x


def packet(t):
    y=1/(1+t*t)
    return y*(3+y*(-6+2*y))+1j*y*(1+y*(-9+8*y))


def fft(t,v,u):
    dt=t[1]-t[0]
    freq=2*pi*abs(np.fft.fftfreq(t.size,dt))
    def en(f):
        return freq@abs(np.fft.fft(f))**2*dt/t.size
    a=dt*np.sum(abs(v)**2)
    before,after=en(v),en(u*v)
    return a,before,after,(after-before)/a


def quadrature(n,transition_grid=1024):
    # Even fields on the two half lines. Include the exterior to infinity.
    v,w=roots_legendre(n)
    r,vw=(1+v)/2,w/2
    def split(a,b):
        return a+(b-a)*r,(b-a)*vw
    x,wt=zip(split(0,width),split(width,1),split(1,4),split(4,R),
             split(R,2*R),(2*R/r,2*R*vw/r**2))
    x,w=np.concatenate(x),np.concatenate(wt)
    z=packet(x)
    p=phase(x,width,integ=transition(transition_grid))
    diff=x[:,None]-x
    dp=p[:,None]-p
    imag=(z[:,None]*z.conj()).imag
    np.fill_diagonal(diff,1)
    # Delta = 2/π times sin(delta_theta/2) times Im(z(t) conj(z(s)))/(t-s)^2.
    ker=2/pi*np.sin(eta*dp/2)*imag*(1/diff**2+1/(x[:,None]+x)**2)
    y=1/(1+x*x)
    zd=-2*x*y**2*(3-12*y+6*y**2+1j*(1-18*y+24*y**2))
    pd=np.ones_like(x)
    pd[x<width]=expit(1/(1-x[x<width]/width)-width/x[x<width])
    b=(x>R)&(x<2*R)
    pd[b]=expit(R/(x[b]-R)-R/(2*R-x[b]))
    pd[x>=2*R]=0
    np.fill_diagonal(ker,eta/pi*pd*(zd*z.conj()).imag)
    return 2*w@ker@w/(A*eta)


def logtest(h,k):
    def integrand(u):
        c=(1-u/h)*np.cos(pi*u/h)+np.sin(pi*u/h)/pi
        return np.sin(k*u)*c*(1/np.sinh(u/2)+np.sinh(u/2)/np.cosh(u/2)**2)/pi
    return quad(integrand,0,h,epsabs=1e-13,epsrel=1e-13)[0]


# One-sided analytic packet 1/(t+i) and a unit-width rational turn.
# Also include displaced narrow packets with a carrier of either sign.
def analytic(n):
    v,w=roots_legendre(n)
    t=np.tan(v*pi/2)
    return np.sum(w/(1+t*t))


checks=[]
for n,m in [(16,1024),(32,1024),(64,1024),(128,1024),(128,256),(128,4096)]:
    target=quadrature(n,m)
    checks.append(dict(nodes=n,step_table=m,per_peak=target,analytic_one_sided=analytic(n)))
assert abs(analytic(128)-1)<1e-11 and target>1.02
save(name+"-checks",checks)
data=[]
for a in (0.005,0.05,0.5,1,2):
    for rate,half in [(64,64),(256,64),(1024,64),(1024,128),(1024,256)]+([(512,256),(512,512),(512,1024)] if a==width else []):
        t=np.arange(-half*rate,half*rate)/rate
        g=packet(t)
        phi=phase(t,a)
        u=np.exp(1j*eta*phi)
        for label,z in [("both",g),("reverse",g.conj()),("first",g.real),("second",g.imag)]:
            action,e,f,d=fft(t,z*np.exp(-0.5j*eta*phi),u)
            data.append(dict(a=a,rate=rate,half=half,base=label,action=action,E_in=e,
                             E_out=f,per_peak=d/eta,reference=target if a==width and label=="both" else ""))
            if a==width and half==1024 and label=="both":
                assert abs(d/eta-target)<1e-5 and abs(action/A-1)<1e-6
save(name+"-data",data)
sweep=[]
t=np.arange(-128*512,128*512)/512
g=packet(t)
phi=phase(t,width)
for e in [1/1024,1/128,eta,1/8,1/2,1,2,4,8,16,32]:
    a,b,c,d=fft(t,g*np.exp(-0.5j*e*phi),np.exp(1j*e*phi))
    sweep.append(dict(speed=e,per_peak=d/e,work=d,input_energy_per_action=b/a))
save(name+"-speed",sweep)
carriers=[]
t=np.arange(-128*256,128*256)/256
u=(t-1j)/(t+1j)
for k in [-256,-64,-16,0,16,64,256]:
    for sig in [0.25,0.0625,0.015625]:
        z=np.exp(-(t/sig)**2/2+1j*k*t)
        a,b,c,d=fft(t,z,u)
        weighted=(abs(z)**2)@(2/(1+t*t))/np.sum(abs(z)**2)
        carriers.append(dict(carrier=k,width=sig,work=d,weighted_speed=weighted,peak=2))
        assert abs(d)<=weighted+1e-9
for half in [128,256,512,1024,2048]:
    t=np.arange(-half*128,half*128)/128
    a,b,c,d=fft(t,1/(t+1j),(t-1j)/(t+1j))
    carriers.append(dict(carrier=f"analytic_half_{half}",width=1,work=d,weighted_speed=1,peak=2))
assert abs(d-1)<0.0004
save(name+"-carriers",carriers)
logs=[]
for h in [2,3,4,5,6,8,10,12,16,32,64,128]:
    for k in [.5,.75,1,1.5,2,2.5]:
        logs.append(dict(log_width=h,log_frequency=k,per_peak=logtest(h,k),
                         long_limit=np.tanh(pi*k)+2*k/np.cosh(pi*k)))
save(name+"-logs",logs)
lin=(700/240)/A
error=width*np.sqrt(353/110)+5/(3*R**2*A)+(eta/4)*(222/55)
assert lin-error>1.02
tol=.01
n=256
sigma=.1
margin=sigma*np.sqrt(2*np.log(100)/n)
save(name+"-trials",[dict(linear=lin,finite_floor=lin-error,finite_prediction=target,
                           n=n,systematic=tol,noise_sd_proxy=sigma,radius=margin+tol,
                           reject_ceiling_above=1+margin+tol)])
fig,(ax,ay)=figure(name,"A smooth reversal can beat the peak-speed rule",(10.6,4.0))
t=np.linspace(-4,4,2001)
g=packet(t)
ax.plot(t,g.real,label="First channel",color=blue)
ax.plot(t,g.imag,label="Second channel",color=orange)
ax.plot(t,phase(t,width)/4,ls='--',label="Angle / (4 × peak speed)",color=gray)
ax.set(xlabel="Time in pulse units",ylabel="Input before the half-angle correction",
       title="Two ordinary real signals")
ax.legend(fontsize=9,loc="lower right")
ay.axhline(1,c=gray,ls="--",label="Proposed ceiling")
ay.plot([r["speed"] for r in sweep],[r["per_peak"] for r in sweep],"o-",color=blue,label="Direct spectrum")
ay.plot(eta,target,"o",mec=orange,mfc='white',ms=9,mew=2,label="Pair integral")
ay.set(xscale="log",xlabel="Peak angular speed",ylabel="Energy added / (action × peak speed)",
       title="Changing the speed at fixed shape")
ay.legend(loc="lower left",fontsize=9)
for ax0 in (ax,ay):
    ax0.grid(alpha=.17)
finish(fig,name)
