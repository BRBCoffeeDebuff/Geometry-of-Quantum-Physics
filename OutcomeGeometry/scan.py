"""Area under a two-port energy trace. Compare a conditional delay on a fresh probe."""
from math import exp, pi, sin, sqrt, log, ceil
import numpy as np
from scipy.special import roots_legendre
from common import save
from span import spectra, B, analytic
from delays import K,fractions


def two_ports(w,mass,s):
    # Positive time exponent on the delayed copy, with a vacuum in the other input.
    ans = []
    for u in s:
        modes = np.sqrt(mass)
        a = np.stack([modes, np.zeros_like(modes)])
        S = np.array([[1.,1.],[1.,-1.]])/sqrt(2)
        b = (S@a).astype(complex)
        b[1] *= np.exp(1j*w*u)
        energy = abs(S@b)**2@w
        assert abs(sum(energy)-mass@w)<1e-11
        ans.append(energy[0]-energy[1])
    return np.array(ans)


def integrate(w,mass,t,n):
    x,r = roots_legendre(n)
    g = two_ports(w,mass,t*(x+1)/2)
    mu = r@g/2
    var = r@((g-mu)**2)/2
    return mu*t,t*t*var,t*t*(mass@(w*w))


def single(t):
    # Number amplitudes, independent control qubit and its two phase analyzers.
    n = np.arange(32)
    shape = np.ones(32)
    shape[0] = exp(-.5)
    for i in n[1:]:
        shape[i] = shape[i-1]/sqrt(i)
    D = np.diag(np.exp(1j*n*t))
    pulse = np.outer(shape,shape)
    states = {"coherent":pulse, "one":np.diag(n==1).astype(float),
              "zero_or_two":np.diag(((n==0)|(n==2))*.5),
              "random_phase":np.diag(np.diag(pulse)), "vacuum":np.diag(n==0).astype(float)}
    ans = []
    for name,rho in states.items():
        mass = float(np.diag(rho)@n)
        z = np.trace(D@rho)
        T = (np.eye(len(n))-1j*D)/2
        p = np.trace(T@rho@T.conj().T).real
        assert abs(2*p-1-z.imag)<1e-13
        S = integrate(np.array([1.]),np.array([mass]),t,24)[0]
        # Use the action of the difference inferred from the common occupation.
        inferred = np.exp(mass*(np.cos(t)-1)+1j*S)
        ans.append(dict(t=t,source=name,mean=mass,scan_phase=S,scan_prediction=(1+inferred.imag)/2,
                        real=z.real,imag=z.imag,direct_plus=p))
    return ans


def main():
    t = pi/2
    sel = single(t)
    save("scan-data",sel)
    save("scan-curve",[r for u in np.linspace(0,2*pi,241) for r in single(u)])
    gap = sel[1]["direct_plus"]-sel[0]["direct_plus"]
    save("scan-test",[dict(contrast=gap,midpoint=gap/2,bias=.01,risk=.01,
                            per_source=ceil(log(100)/(gap/2-.01)**2))])
    cases = []
    for eta in (1.,0.):
        cases.append((f"clock_{int(eta)}",K,.25*fractions(eta),2*pi/3,sqrt(3)*eta/8))
    cases.append(("unit",np.ones(1),np.ones(1),t,1.))
    finite, waves = [],[]
    for name,w,m,delay,target in cases:
        for n in (1,2,4,8,16,32,64):
            angle,var,shot = integrate(w,m,delay,n)
            finite.append(dict(source=name,n=n,integral=angle,ref=target,error=abs(angle-target),
                               delay_variance=var,shot_variance=shot))
        assert abs(angle-target)<1e-10
        grid = np.linspace(0,delay,401)
        for s,g in zip(grid,two_ports(w,m,grid)):
            waves.append(dict(source=name,delay=s,imbalance=g,
                              signed_area=m@np.sin(w*s)))
    save("scan-grid",finite)
    save("scan-power",waves)
    # Integrate the signed optical energies of the two continuous spectra.
    continuous = []
    target = analytic(.85)[2:]
    for cutoff in (24,48,96,192,384):
        x,r = roots_legendre(12)
        w = (np.arange(cutoff)[:,None]+(x+1)/2).ravel()
        for i,m in enumerate(spectra(w,B)*np.tile(r/2,cutoff)):
            for n in (16,32,64,128):
                angle,var,shot = integrate(w,m,.85,n)
                continuous.append(dict(case=i+1,cut=cutoff,n=n,integral=angle,target=target[i],
                                       error=abs(angle-target[i]),delay_variance=var,
                                       shot_variance=shot))
            if cutoff==384:
                assert abs(angle-target[i])<1e-7
    save("scan-band",continuous)
    # Compare equal spacing to uniform random sampling with a coherent number readout.
    rng = np.random.default_rng(350041)
    sampled,alias = [],[]
    for n in (1,2,4,8,16,32,64,128):
        w = np.array([2*pi*n])
        m = 1/w
        s = np.arange(n)/n
        left = np.mean(two_ports(w,m,s))
        mid = np.mean(two_ports(w,m,s+.5/n))
        assert abs(left-1)<1e-12 and abs(mid+1)<1e-12
        alias.append(dict(n=n,frequency=w[0],action=m[0],exact=0.,left=left,midpoint=mid))
    save("scan-alias",alias)
    for name,w,m,delay,target in cases:
        _,var,shot = integrate(w,m,delay,64)
        for n in (1000,10000,100000):
            u = delay*rng.random(n)
            frac = (1+np.cos(np.outer(u,w)))/2
            E = (rng.poisson(m*frac)-rng.poisson(m*(1-frac)))@w
            z = delay*np.mean(E)
            se = sqrt((var+shot)/n)
            assert abs(z-target)<6*se
            sampled.append(dict(source=name,n=n,estimate=z,target=target,observed_se=delay*E.std(ddof=1)/sqrt(n),
                                expected_se=se))
    save("scan-sampled",sampled)


if __name__=="__main__":
    main()
