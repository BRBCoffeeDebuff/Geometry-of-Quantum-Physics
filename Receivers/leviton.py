"""A voltage integral, fermion projections and an independent harmonic disk check."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from common import save


def voltage(t, r, shift, drive):
    v = (1-r*r)/(1+r*r-2*r*np.cos(t-shift))
    return {"A": v, "B": 2-v, "reverse": -v}[drive]


def trajectory(r, shift, drive, n, adaptive=False):
    t = 2*np.pi*np.arange(n)/n
    v = voltage(t, r, shift, drive)
    # Integrate dphi/dt = v, including its ramp.
    k = np.fft.fftfreq(n, 1/n)
    ac = np.fft.fft(v)
    ac[0] = 0
    k[0] = 1
    phi = np.fft.ifft(ac/(1j*k)).real + t*v.mean()
    phi -= phi[0]
    if adaptive:
        z = solve_ivp(lambda x,y: [voltage(x,r,shift,drive)], (0, 2*np.pi), [0.],
                      t_eval=t, method="DOP853", rtol=3e-14, atol=3e-15)
        assert z.success
        phi = z.y[0]
    return v, np.fft.ifft(np.exp(-1j*phi))


def disk(s, depth, nq):
    # Integrate the two derivative norms by angular samples and radial Gauss quadrature.
    nodes, weights = roots_legendre(nq)
    rad = (nodes[:, None] + 1)/2
    freq = np.arange(1, depth+1)
    a, b = [np.abs(np.fft.fft(s[sign*freq]*freq*rad**(freq-1), n=2*depth, axis=1))**2
            for sign in (1, -1)]
    return tuple(float(weights @ (rad.ravel()*f.mean(axis=1))) for f in (a+b, a-b))


def project(s, depth):
    # Two blocks from the unitary, all entries by differences of energy indices.
    i = np.arange(depth)
    d = i[:,None]+1+i
    e,h = s[d],s[-d]
    ke,kh = e @ e.conj().T, h @ h.conj().T
    ee,hh = ke.diagonal().real,kh.diagonal().real
    ev,hv = np.linalg.eigvalsh(ke),np.linalg.eigvalsh(kh)
    hit = 1-np.linalg.det(np.eye(8)-kh[:8,:8]).real
    return dict(electrons=ee.sum(),holes=hh.sum(),net=ee.sum()-hh.sum(),
                energy=(i+.5)@(ee+hh), e1=ev[-1],e2=ev[-2],e3=ev[-3],
                h1=hv[-1],h2=hv[-2],hole8=hit)


def verdict(r, shift, drive, n, depth, nq, adaptive=False):
    v,s = trajectory(r, shift, drive, n, adaptive)
    row = project(s, depth)
    cost, area = disk(s, depth, nq)
    row.update(samples=n,depth=depth,radial=nq,charge_control=v.mean(),
               heat_control=np.mean(v*v)/2, disk_cost=cost,disk_area=area)
    pair = r**4 if drive=="B" else 0.
    w = -1 if drive=="reverse" else 1
    targets = dict(net=w,energy=(1+r*r)/(2*(1-r*r)),e1=float(w==1),e2=pair,e3=0.,
                   h1=1. if w<0 else pair,h2=0.,hole8=(1-r**16)*(1. if w<0 else pair),
                   disk_cost=1+2*pair,disk_area=w,charge_control=w,heat_control=row["energy"])
    row["worst"] = max(abs(row[key]-y) for key,y in targets.items())
    return dict(r=r,shift=shift,drive=drive,**row)


def finite_sea():
    rows=[]
    for drive in ("A","B"):
        _,s=trajectory(.6,0,drive,4096)
        for size in (0,1,4,8,16,40):
            a=np.arange(-size,0)
            j=np.arange(-size-100,101)
            occ=(abs(s[j[:,None]-a])**2).sum(axis=1)
            change=occ-((j>=-size)&(j<0))
            up=occ[j>=0].sum()
            down=occ[j< -size].sum()
            loss=-change[(j>=-size)&(j<0)].sum()
            assert abs(up+down-loss)<1e-11
            if drive=="A" and size:
                assert abs(up-(1-.6**(2*size)))<1e-11
            rows.append(dict(drive=drive,filled=size,above=up,below=down,
                             missing_inside=loss,net=change.sum(),
                             missing_in_top_min8=-change[(j>=-min(size,8))&(j<0)].sum()))
    save("leviton-finite",rows)


def main():
    rows=[]
    for r,shift in ((.6,0),(.3,0),(0.,0),(.45,1.17),(.8,0)):
        spectra=[]
        for drive in ("A","B","reverse"):
            row=verdict(r,shift,drive,4096,112,96)
            v,s=trajectory(r,shift,drive,1024,True)
            proj=project(s,112)
            row["ode_diff"]=max(abs(row[k]-x) for k,x in proj.items())
            spectra.append(abs(np.fft.rfft(v)/len(v))**2)
            assert max(row["worst"],row["ode_diff"])<1e-9
            rows.append(row)
        assert abs(spectra[0]-spectra[1]).max()<1e-12
    save("leviton-data",rows)
    tests=[verdict(.8,0,"B",n,d,q) for n,d,q in
           [(32,8,16),(64,8,16),(512,8,16),(512,16,16),(512,32,16),
            (512,80,4),(512,80,16),(512,80,96),(4096,112,96)]]
    save("leviton-step",tests)
    finite_sea()
    rnd=np.random.default_rng(3215000)
    trials=2048
    p=[.001+.999*.9*x["hole8"] for x in rows[:2]]
    counts=rnd.binomial(trials,p)
    delta=p[1]-p[0]
    save("leviton-test",[dict(n=trials,prob_A=p[0],prob_B=p[1],expected_difference=delta,
         events_A=int(counts[0]),events_B=int(counts[1]),synthetic_difference=np.diff(counts)[0]/trials,
         threshold=.06,bias=.01,null_bound=np.exp(-trials*.05**2),
         miss_bound=np.exp(-trials*max(0,delta-.07)**2))])


if __name__=="__main__":
    main()
