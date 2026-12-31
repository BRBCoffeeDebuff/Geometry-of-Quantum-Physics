"""Compact control fields. Costs in E*=L=1, rates per unit time."""
import numpy as np
from scipy.special import roots_legendre
from common import save


def areas(m,r,q):
    return -np.log1p(-q/(r-q*np.arange(r)))


def action(m,b,nodes=80):
    # Unit-slot autocorrelation of sqrt(2) sin(2 pi t) integrated
    # against the free-line logarithm. Same channel recurs after m slots.
    y,w = roots_legendre(nodes)
    u = (y+1)/2
    s = u**4
    c = (1-s)*np.cos(2*np.pi*s)+np.sin(2*np.pi*s)/(2*np.pi)
    z = -c*w*2*u**3/np.pi
    self = 2*z@np.log(s)
    lags = m*np.arange(1,len(b))
    off = np.log1p(-(s[None,:]/lags[:,None])**2)@z
    root = np.sqrt(b)
    corr = np.correlate(root,root,mode="full")[len(b):]
    return (self*b.sum()+2*corr@off)/len(b)


def spectrum(m,b,res,pad,broken=False):
    # Build one control line explicitly. All others are translates.
    n = m*len(b)
    v = np.zeros((n,res))
    wave = np.sqrt(2)*np.sin(2*np.pi*(np.arange(res)+.5)/res)
    v[::m] = np.sqrt(b*n)[:,None]*(abs(wave) if broken else wave)
    dt = 1/v.size
    f = np.fft.rfft(v.ravel(),n=pad*v.size)*dt
    omega = np.fft.rfftfreq(pad*v.size,d=dt)*2*np.pi
    weights = np.full(len(f),2*m/pad)
    weights[[0,-1]] *= .5
    E = weights@abs(f)**2
    A = weights[1:]@(abs(f[1:])**2/omega[1:])
    return E,A,abs(f[0])


def evolve(m,b,steps):
    # Integrate d a_i/dt = -v_i^2 a_i / 2 with piecewise constant
    # power from midpoint sampling. Accumulate first-event intensities.
    p = np.full(m,1/m)
    shape = 2*np.sin(2*np.pi*(np.arange(steps)+.5)/steps)**2/steps
    q = -np.expm1(-b.sum())
    peak = residual = diff = cost = 0.
    for h in b:
        frac = np.exp(-np.cumsum(h*shape))
        for i in range(m):
            amp = np.sqrt(p)[:,None]*np.ones((1,steps))
            amp[i] *= np.sqrt(frac)
            peak = max(peak,max(((amp-amp.mean(axis=0))**2).sum(axis=0)))
            hit = p[i]*np.r_[1.,frac[:-1]]*(-np.expm1(-h*shape))
            diff = max(diff,abs(hit.sum()-q/(len(b)*m)))
            p[i] = amp[i,-1]**2
            cost += hit.sum()
        residual = max(residual,np.ptp(p))
    return peak,max(diff,residual,abs(cost-q),abs(p.sum()+cost-1))


rows,checks = [],[]
for m in (2,3,5):
    for q in (.25,.5,.9):
        for j in range(8):
            r = 2**j
            n = m*r
            b = areas(m,r,q)
            A = action(m,b)
            E = m*b.sum()
            e,a,dc = spectrum(m,b,32,8)
            pilot,err = evolve(m,b,16)
            cap = np.sqrt(3)*E/(2*np.pi*n)
            err = max(err,abs(E+m*np.log1p(-q)),abs(e-E),dc,
                      abs(A-action(m,b,144)),abs(pilot-evolve(m,b,48)[0]))
            assert A<=cap and E/(2*np.pi*n)<=A+1.e-10 and err<1.e-9
            rows.append(dict(m=m,q=q,ticks=n,energy=E,action=A,ceiling=cap,
                             spectrum=a,spectral_error=abs(a-A),rms_omega=2*np.pi*n,
                             peak_rate=2*n*max(b),idle_peak=pilot,TV=q*(1-1/m),error=err))
for r in (1,16,64):
    b = areas(3,r,.5)
    A = action(3,b)
    for res in ((8,16,32,64,128,256,512) if r==1 else (8,16,32,64,128)):
        for pad in (1,4,16,64):
            e,a,dc = spectrum(3,b,res,pad)
            _,cut,d = spectrum(3,b,res,pad,True)
            assert dc<1.e-10 and d>.01
            checks.append(dict(ticks=3*r,res=res,pad=pad,continuum=A,fft=a,delta=a-A,
                               rectified_cutoff=cut,rectified_dc=d))
    fine = [x for x in checks if x["ticks"]==3*r and x["pad"]==64][-1]
    assert abs(fine["delta"])<2.e-6
assert evolve(3,np.zeros(4),16)==(0.,0.)
save("rotatingdrive-data",rows)
save("rotatingdrive-fft",checks)
print(len(rows),len(checks),max(r["error"] for r in rows))
print([r for r in rows if r["m"]==3 and r["q"]==.5][-1])
