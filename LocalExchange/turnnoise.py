"""Crossing spectra from the waveform, covariance tests and an independent amplifier."""
from common import np,save,figure,finish,blue,orange,gray,green
from scipy.linalg import expm
from scipy.stats import binom
pi=np.pi
name="turnnoise"


def wave(n,r,case):
    t=np.arange(n)*2*pi/n
    z=np.exp(1j*t)
    a=1j*r
    mask=(z-a)/(1-a.conjugate()*z)
    if case=="mixed":
        mask=z**2*mask.conj()
    if case=="reverse":
        mask=mask.conj()
    v=np.angle(np.roll(mask,-1)*mask.conj())*n/(2*pi)
    return np.fft.fft(mask)/n,v,t


def test(r,case,n,b):
    f,v,x=wave(n,r,case)
    inds=np.arange(b)[:,None]+np.arange(1,b+1)
    s=np.concatenate([np.linalg.svd(f[sign*inds],compute_uv=False) for sign in [1,-1]])
    weights=np.fft.fftfreq(n,1/n)
    return dict(case=case,r=r,samples=n,depth=b,winding=weights@abs(f)**2,
                disk_cost=abs(weights)@abs(f)**2,crossing_squared=s@s,
                trace_cost=s.sum(),second=np.sort(s)[-2],
                third=np.sort(s)[-3],gaussian_zero=np.exp(-np.log1p(s).sum()),
                circular_mean_square=np.mean(v**2),
                line_integral_square=2*pi*np.mean(v**2*(1-np.cos(x+pi/n))))


def block(s):
    # A principal plane of two complex projections, then realify to four axes.
    c=np.sqrt(1-s*s)
    u=np.array([[c,-s],[s,c]])
    x=np.kron(np.eye(2),u)
    om=np.kron([[0,1],[-1,0]],np.diag([1,-1]))
    d=om-x@om@x.T
    def floor(a):
        return np.linalg.eigvalsh(a*np.eye(4)+0.5j*d)[0]
    return dict(sine=s,cost=np.linalg.svd(d,compute_uv=False).sum()/4,
                min_gram=floor(s),gram_at_square=floor(s*s),
                orthogonal_error=np.max(abs(x.T@x-np.eye(4))))


data=[]
for r in (0,0.01,0.3,0.6,0.8,0.45):
    for case in ("clean","reverse","mixed"):
        for n,b in [(256,8),(512,8),(1024,8),(1024,32),(1024,64),(1024,128),(8192,128),(524288,128)]:
            row=test(r,case,n,b)
            data.append(row)
        assert abs(row["trace_cost"]-(1+2*r*r if case=="mixed" else 1))<1e-8
        assert abs(row["crossing_squared"]-row["disk_cost"])<1e-8
        assert abs(row["line_integral_square"]-2*pi*(1+r*r)/(1-r*r))<1e-8
        assert abs(row["winding"]-(-1 if case=="reverse" else 1))<1e-8
save(name+"-data",data)
save(name+"-gram",[block(s) for s in (0,.01,.09,.2025,.36,.64,.9,1)])

# Undepleted two-mode squeezing, restricted to equal pair numbers by conservation.
# Evolution is driven by the measured small-signal conjugate gain sinh(rho)=1.
pairs=[]
for length in (4,8,16,32,64,128):
    j=np.arange(length)
    creation=np.diag(j[1:].astype(float),-1)
    out=expm(np.arcsinh(1.)*(creation-creation.T))[:,0]
    p=out**2
    expected=2.**(-1-j)
    pairs.append(dict(length=length,mean=p@j,p0=p[0],p1=p[1],p2=p[2],
                      total_variation=(np.sum(abs(p-expected))+2.**(-length))/2))
assert abs(p@j-1)<1e-8 and pairs[-1]['total_variation']<1e-8
save(name+"-pairs",pairs)
a=np.diag(np.sqrt(np.arange(1,8)),1)
flip=np.eye(8)[:,[1,0,2,3,4,5,6,7]]
f=flip.T@a@flip
save(name+"-flip",[dict(n=n,actual=f[n+1,n],requested=a.T[n+1,n],
                         direct=f[n,n+1],mean=np.sum((a@flip[:,n])**2)) for n in range(6)])


def stats(pgf):
    # balanced splitter, independent threshold counters, one gate per reset
    eff=.8
    dark=.001
    none=(1-dark)**2*pgf(1-eff)
    off=(1-dark)*pgf(1-eff/2)
    return none,2*(off-none),1-2*off+none


trials=[]
for key,pgf in [("Gaussian clean",lambda z:1/(2-z)),
                ("Gaussian mixed .6",lambda z:1/((2-z)*(1+.36*(1-z))**2)),
                ("one",lambda z:z),("empty",lambda z:1.)]:
    none,one,two=stats(pgf)
    trials.append(dict(model=key,no_click=none,single=one,coincidence=two,
                       at_least_15_of_256_low=binom.sf(14,256,max(0,two-.003)),
                       at_least_15_of_256_high=binom.sf(14,256,min(1,two+.003))))
save(name+"-trials",trials)
fig,(ax,ay)=figure(name,"One turn sets a minimum average. The waveform still matters.",(10.8,4.2))
r=np.linspace(0,.82,200)
ax.plot(r,1+2*r*r,color=blue,label="Least mean photon count")
ax.plot(r,1+2*r**4,color=orange,label="Boundary cost / 2π")
ax.axhline(1,color=gray,ls="--",label="Clean turn")
for row in data:
    if row["case"]=="mixed" and row["samples"]==8192:
        ax.plot(row["r"],row["trace_cost"],'o',c=blue)
        ax.plot(row["r"],row["disk_cost"],'o',c=orange)
ax.set(xlabel="Parameter r of the second waveform",ylabel="Mean or normalized cost",
       title="Equal winding and integrated squared speed\nat each comparison")
ax.legend(loc="upper left",fontsize=9)
j=np.arange(6)
ay.bar(j-.18,p[:6],.36,color=blue,label="Minimum-noise Gaussian device")
ay.bar(j+.18,j==1,.36,color=orange,label="Vacuum and one-photon swap")
ay.set(xticks=j,xlabel="Photons emitted on a vacuum input",ylabel="Probability",
       title="Two devices with the same mean\nand the same response near vacuum")
ay.legend(fontsize=9)
finish(fig,name)
