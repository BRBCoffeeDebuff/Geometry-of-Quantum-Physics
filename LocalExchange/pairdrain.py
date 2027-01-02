"""90A. Monitored sum converter, amplitudes and independent density dynamics."""
from common import np, save, figure, finish, green, blue, orange, gray
from scipy.linalg import expm
from scipy.integrate import simpson, solve_ivp

name = "pairdrain"
rng = np.random.default_rng(90001)
tol = 1e-9
data, closed, controls, flux, full, counts = [],[],[],[],[],[]


def build(n, strength=1., shift=0., flip=False):
    H = np.zeros((n+1,n+1))
    H[-1,:n] = strength
    if flip:
        H[-1,0] *= -1
    H[:n,-1] = H[-1,:n]
    H[np.arange(n),np.arange(n)] = np.linspace(-shift, shift, n)
    return H


def effective(H, rate):
    A = -1j*H
    A[-1,-1] -= rate/2
    return A


def response(H, rate, t):
    U = expm(effective(H,rate)*t)[:,:-1]
    return np.eye(len(H)-1)-U.conj().T@U


def tail(n,t):
    w = np.sqrt(n-1)
    f = t*np.sinc(w*t/np.pi)
    return np.exp(-2*t)*(1+2*f*np.cos(w*t)+2*f*f)


def prob(E,v):
    return (v.conj()@E@v).real


def density(H,rate,t,v):
    # Explicit population in a second terminal state. No survival estimator.
    m = len(H)+1
    ham = np.pad(H,((0,1),(0,1)))
    J = np.zeros((m,m))
    J[-1,-2] = np.sqrt(rate)
    damp = J.T@J/2
    def rhs(time,flat):
        rho = flat.reshape(m,m)
        return (-1j*(ham@rho-rho@ham)+J@rho@J.T-damp@rho-rho@damp).ravel()
    start = np.pad(v,(0,2))
    initial = np.outer(start,start.conj()).astype(complex)
    ans = solve_ivp(rhs,(0,t),initial.ravel(),method="DOP853",rtol=2e-12,atol=2e-14)
    assert ans.success
    out = ans.y[:,-1].reshape(m,m)
    assert abs(np.trace(out)-1)<tol
    return out[-1,-1].real


for n in (1,2,3,4,5,9,16,37):
    H = build(n)
    b = np.ones(n)/np.sqrt(n)
    for t in (0.,.25,1.,2.,4.,6.,8.,10.):
        E = response(H,4.,t)
        r = 1-prob(E,b)
        delta = np.linalg.norm(E-(1-tail(n,t))*np.outer(b,b),2)
        assert delta < tol and r<=tail(1,t)+tol
        data.append(dict(splits=n,gt=t,miss=r,ceiling=tail(1,t),operator_error=delta))
    U = expm(-1j*H*np.pi/3)
    p = abs(U[-1,:n]@b)**2
    assert abs(p-np.sin(np.sqrt(n)*np.pi/3)**2)<tol
    closed.append(dict(splits=n,gt=np.pi/3,closed_pass=p))
    if n<=5:
        v = rng.normal(size=n)+1j*rng.normal(size=n)
        v /= np.linalg.norm(v)
        for rate in (0.,1.,4.,20.):
            expected = prob(response(H,rate,8.),v)
            other = density(H,rate,8.,v)
            assert abs(expected-other)<tol
            full.append(dict(splits=n,rate=rate,from_norm=expected,absorbed=other))
assert tail(1,8)<.00002

# One coherent input on all 16 splits and all 7 routes, including relative phases.
d = 4
links = np.zeros((2*d-1,d*d))
for a in range(d):
    for b in range(d):
        links[a+b,a*d+b] = 1
A = np.block([[np.zeros((d*d,d*d)),-1j*links.T],[-1j*links,-2*np.eye(2*d-1)]])
v = rng.normal(size=d*d)+1j*rng.normal(size=d*d)
v /= np.linalg.norm(v)
out = expm(8*A)[:,:d*d]@v
P = 1-np.vdot(out,out).real
weights = links.sum(axis=1)
by_sum = abs(links@v)**2/weights*(1-tail(weights,8))
assert abs(sum(by_sum)-P)<tol
for steps in (32,64,128,256,512,1024):
    U = expm(A*8/steps)
    u = np.pad(v,(0,2*d-1))
    j = []
    for _ in range(steps+1):
        j.append(4*abs(u[d*d:])**2)
        u = U@u
    probs = simpson(np.array(j),dx=8/steps,axis=0)
    err = max(abs(by_sum-probs))
    flux.append(dict(steps=steps,norm_loss=P,emitted=sum(probs),max_sum_error=err))
assert err<1e-7
B = np.ones(2)/np.sqrt(2)
D = B*np.array([1,-1])
for label,ham,rate in (("nominal",build(2),4),("closed",build(2),0),
                  ("no coupling",build(2,0),4),("reversed link",build(2,flip=True),4),
                  ("slow drain",build(2),.5),("large drain",build(2),80),
                  ("split lines",build(2,shift=.02),4)):
    for t in (1.,4.,8.,20.,100.,1000.,10000.):
        E = response(ham,rate,t)
        controls.append(dict(setting=label,gt=t,bright=prob(E,B),dark=prob(E,D),
                       cross=abs(B@E@D),operator_error=np.linalg.norm(E-np.outer(B,B),2)))
assert controls[-1]["dark"]>.99
eta = .70
acc = .001
m = 4000
for label,v in (("plus",B),("minus",D)):
    p = prob(response(build(2),4.,8),v)
    p = min(1.,max(0.,p))
    click = eta*p+(1-eta*p)*acc
    passed = rng.random(m)<p
    signal = passed & (rng.random(m)<eta)
    accidental = ~signal & (rng.random(m)<acc)
    rate = np.mean(signal|accidental)
    counts.append(dict(state=label,ideal=p,record_law=click,attempts=m,
            true_tags=sum(signal),accidental_tags=sum(accidental),
            no_tag=m-sum(signal|accidental),measured=rate,
            tolerance=.005+np.sqrt(np.log(2/.005)/(2*m))))
for tag,x in (("data",data),("closed",closed),("controls",controls),
              ("flux",flux),("trials",full),("records",counts)):
    save(name+"-"+tag,x)
# Supplemental closed-control comparison. The sampled maximum is only a lower bound.
optimal = []
x = np.linspace(0,100.,5001)
minimum = np.ones(len(x))
for d in range(1,65):
    minimum = np.minimum(minimum,np.sin(np.sqrt(d)*x)**2)
    m = int(np.sqrt(d))
    cap = np.sin(np.pi/(m+1))**2
    trial = min(np.sin(np.sqrt(np.arange(1,d+1))*np.pi/(m+1))**2)
    assert minimum.max()<=cap+tol and trial<=cap+tol
    if m*m==d:
        assert abs(trial-cap)<tol
    optimal.append(dict(lines=d,upper=cap,sampled=minimum.max(),at_pi_over_m_plus_one=trial))
save(name+"-exposure",optimal)
fig,(a,b) = figure(name,"One output that empties as it fills",(10.6,3.8))
x = np.linspace(0,8,360)
for n,color in [(1,blue),(2,green),(4,orange)]:
    a.plot(x,1-tail(n,x),color=color,label=str(n)+(" split" if n==1 else " splits"))
a.plot(x,np.sin(2*x)**2,color=gray,ls=":",label="4 splits, closed")
a.set(xlabel="Exposure gt",ylabel="Pass probability",title="An aligned pair")
a.legend(loc="lower right",fontsize=8,facecolor="white",frameon=True,framealpha=.93)
x = np.geomspace(.1,10000,300)
arr = np.array([response(build(2,shift=.02),4.,t) for t in x])
b.plot(x,(B@arr@B).real,label="Equal signs",color=blue)
b.plot(x,(D@arr@D).real,label="Opposite signs",color=orange)
b.plot(x,np.linalg.norm(arr-np.outer(B,B),ord=2,axis=(1,2)),ls="--",color=green,label="Worst probability error")
b.axvline(8,color=gray,lw=1,ls=":")
b.set(xscale="log",xlabel="Exposure gt",ylabel="Probability or absolute error",
      title="Two splits detuned by ±0.02 g")
b.legend(fontsize=8,loc="center")
finish(fig,name)
