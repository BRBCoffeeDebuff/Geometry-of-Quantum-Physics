"""Two real channels in causal action coordinates. Dimensionless gate half-width 1."""
from common import save, np, figure, finish, blue, green, orange, gray
from scipy.integrate import quad
from scipy.special import roots_legendre

name = "turngain"
pi = np.pi
cases = ("constant", "excursion", "turn", "reverse", "twice")
winds = dict(zip(cases, (0,0,1,-1,2)))


def mask(x, k):
    r = np.clip((x+1)/2, 0, 1)
    if k == "constant":
        angle = 0.7*np.ones_like(x)
    elif k == "excursion":
        angle = pi*np.maximum(1-x*x,0)**3
    else:
        angle = 2*pi*winds[k]*r**3*(10-15*r+6*r*r)
    return np.where(abs(x)<1, np.exp(1j*angle), np.exp(0.7j) if k=="constant" else 1)


def gate(k, n):
    # Change from the exterior value. Use the exact derivative on the diagonal.
    x, w = roots_legendre(n)
    b = mask(x,k)-mask(np.array([2.]),k)[0]
    slope = (-6*pi*x*(1-x*x)**2 if k=="excursion"
             else 2*pi*winds[k]*15/16*(1-x*x)**2)
    gap = x[:,None]-x
    np.fill_diagonal(gap,1)
    kernel = abs((b[:,None]-b)/gap)**2
    np.fill_diagonal(kernel,slope**2)
    d = (w@kernel@w/2+w@(2*abs(b)**2/(1-x*x)))/pi
    return x,w,b,d


def bare(ell):
    # Both sign pairs after t=+/-exp(z). Tail beyond 80 below 2e-31.
    def integrand(u):
        diff = u*u/ell*(1-u/(3*ell)) if u<ell else u-ell/3
        z = np.exp(-u)
        return diff*z*(np.expm1(-u)**(-2)+(1+z)**(-2))
    return 2/pi*quad(integrand,0,80,points=[min(ell,80)],
                     epsabs=2e-14,epsrel=2e-13)[0]


def energies(g, ell):
    x,w,b,d = g
    mixed = 2*(np.arctanh(x)-np.arctanh(x*np.exp(-ell)))/x
    e = bare(ell)
    return e,e+d+2*(w@((b.real)*mixed))/(pi*ell)


def action(ell):
    return 4*(np.exp(ell)-1-ell)/(ell*ell)


def spectral(k,L,pad,rate):
    n = 2*L*pad*rate
    x = np.arange(-n//2,n//2)/rate
    freq = abs(2*pi*np.fft.fftfreq(n,1/rate))
    q = np.maximum(0,1-np.log(np.maximum(abs(x),1))/np.log(L))
    def evaluate(z):
        return np.sum(abs(z)**2)/rate, freq@(abs(np.fft.fft(z))**2)/(n*rate)
    a,e = evaluate(q)
    c,d = evaluate(q*mask(x,k))
    return abs(a-c)/a,e,d


data, checks, grid, jumps = [], [], [], []
for k in cases:
    g = gate(k,256)
    for n in (16,32,64,128,256):
        v = gate(k,n)
        checks.append(dict(profile=k,n=n,D=v[-1],coefficient=v[-1]/pi,
                           winding_floor=2*abs(winds[k]),difference_from_256=v[-1]-g[-1]))
    assert g[-1] >= 2*pi*abs(winds[k])
    for ell in (np.log(2),np.log(4),np.log(16),4,8,16,32,64,128,256,512):
        before,after = energies(g,ell)
        d = g[-1]
        gain = after/before
        data.append(dict(profile=k,logL=ell,E_in=before,E_out=after,
                         action=action(ell),gain=gain,gain_per_logL=gain/ell,
                         predicted_limit=d/pi,within_004=abs(gain/ell-d/pi)<0.004,work_per_action=(after-before)/action(ell)))
    assert abs(gain/ell-d/pi)<0.004*max(1,d/pi)
    for L in (4,16):
        a,b = energies(g,np.log(L))
        for pad,rate in ((4,64),(4,256),(16,256),(32,256),(32,1024)):
            loss,x,y = spectral(k,L,pad,rate)
            grid.append(dict(profile=k,L=L,padding=pad,rate=rate,
                             relative_action_error=loss,energy_before_fft=x,energy_after_fft=y,
                             error_before=x-a,error_after=y-b,gain_error=y/x-b/a))
            assert loss<1e-9
        assert max(abs(x-a),abs(y-b))<0.0005
for n in (1,2,4,8,16,32):
    a=10.**(-n)
    jumps.append(dict(excluded_radius=a,sign_edge_energy_floor=4/pi*np.log((1+a)**2/(4*a)),
                      dc_before=0,dc_after_sign_on_raw_bipolar=1))
save(name+'-data',data)
save(name+'-checks',checks)
save(name+'-spectrum',grid)
save(name+'-edges',jumps)

# Protocol for a finite example. Independent bounded relative error on either mean
# energy from calibration, plus sub-Gaussian difference noise per pair.
point = [r for r in data if r['profile']=='turn' and abs(r['logL']-np.log(4))<1e-10][0]
a,b = point['E_in'],point['E_out']
bias = 0.02*(a+b)
sigma = 0.5*a
n = 64
margin = sigma*np.sqrt(2*np.log(100)/n)
save(name+'-trials',[dict(L=4,n=n,before=a,after=b,gain=b/a,delta=b-a,
                          allowed_absolute_bias=bias,subgaussian_proxy_sd=sigma,
                          single_two_sided_98pct_radius=bias+margin)])
fig,(ax,ay)=figure(name,"One control, two ways to count its cost",(10.9,4.1))
for k,c,label in [('excursion',green,'Out and back'),('turn',blue,'One turn'),('twice',orange,'Two turns')]:
    r=[v for v in data if v['profile']==k]
    z=np.array([v['logL'] for v in r])
    ax.plot(z,[v['gain_per_logL'] for v in r],'o-',color=c,ms=4,label=label)
    ax.axhline(r[0]['predicted_limit'],ls=':',color=c)
    ay.plot(z[:7],[v['work_per_action'] for v in r[:7]],'o-',color=c,ms=4)
ax.set(xscale='log',xlabel='Log of pulse half-width in gate units',ylabel='Energy gain divided by log width',
       title='The gain grows logarithmically')
ax.legend(loc='center right')
ay.set(xscale='log',xlabel='Log of pulse half-width in gate units',ylabel='Net energy added / input action',
       title='At fixed action this family costs less at long times')
for a in [ax,ay]:
    a.grid(alpha=0.18)
    a.set_ylim(bottom=0)
finish(fig,name)
