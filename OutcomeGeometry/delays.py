"""Same six distances and energy moments for two clocks. Compare oriented phase."""
from math import pi,sqrt,exp,ceil,log
import numpy as np
from common import save
from silence import limits,phase_rows,number_vectors

K = np.array([1,2,4,5])
DELTA = np.array([0.,4*pi/3,2*pi/3])
RING = [(1,2),(2,3),(3,1)]


def fractions(eta):
    return (1+eta)*np.array([1,0,2,0])/6+(1-eta)*np.array([0,2,0,1])/6


def tones(A,eta):
    p = fractions(eta)
    return np.column_stack([np.zeros(4),np.sqrt(A*p)[:,None]*np.exp(-1j*np.outer(K,DELTA))])


def discrete_sheet(A,eta,n):
    # Real primitive on an angular grid. Interior of the cylinder is a square lattice.
    t = 2*pi*np.arange(n)/n
    h = 2*pi/n
    bell = np.sqrt(2*A*fractions(eta)/K)@np.cos(np.outer(K,t))
    f = np.stack([np.zeros(n)]+[np.roll(bell,round(u/h)) for u in DELTA])
    k = np.arange(n//2+1)
    ell = (2*np.sin(pi*k/n)/h)**2
    # Decaying harmonic extension in the depth index. Boundary has half angular weight.
    decay = np.exp(-2*np.arcsinh(h*np.sqrt(ell)/2))
    flux = np.fft.irfft(np.fft.rfft(f)*((1-decay)/h+.5*h*ell),n=n)
    area = (np.roll(f,-1,axis=1)-np.roll(f,1,axis=1))/(2*h)
    return (f@flux.T+1j*area@f.T)/n


def distances(G):
    return G.diagonal().real[:,None]+G.diagonal().real-2*G.real


def gram(M):
    return np.exp(-distances(M)/2+1j*M.imag)


def photon(A,eta,N):
    # Sum over photon numbers separately for each harmonic and multiply overlaps.
    G = np.ones((4,4),complex)
    for z in tones(A,eta):
        W = number_vectors(z,N)
        G *= W.conj().T@W
    return G


def check(A,eta):
    p = fractions(eta)
    assert max(abs(p@K-3),abs(p@(K*K)-11))<1e-12
    z = tones(A,eta)
    M = z.conj().T@z
    G = gram(M)
    assert np.max(abs(G-photon(A,eta,32)))<1e-12
    a = exp(-A/2)
    b = np.exp(-1.5*A+1j*sqrt(3)*A*eta/2)
    for j,k in RING:
        assert abs(G[j,k]-b)<1e-12 and abs(G[0,j]-a)<1e-12
    c0,c1,c = limits(a,b.real,b.imag)
    assert abs(1-c0-min(np.linalg.eigvalsh(G)))<1e-12
    P = phase_rows(a,b.real,b.imag,c)
    assert np.max(abs(P.conj().T@P-G-(c-1)*np.eye(4)))<1e-11
    # Field-assisted cosine quadrature, compared with pure real Gaussian phase noise.
    C = np.exp(-distances(M)/2)
    assert np.max(abs(abs(G)-C))<1e-12
    return dict(A=A,eta=eta,spoke_sq=distances(M)[0,1],ring_sq=distances(M)[1,2],
                energy=A*(p@K),energy_variance=A*(p@(K*K)),phase=np.angle(G[1,2]),
                plus=(1+G[1,2].imag)/2,gaussian_plus=.5,
                min_failure=c0,required_silent=c,possible=int(c<=1),
                report_only=1-c0,report_and_restore=1-c if c<=1 else "")


def main():
    A = .25
    rows = [check(a,e) for a in (.1,.25,.5,.6,1.) for e in (-1.,-.5,0.,.5,1.)]
    save("delays-data",rows)
    grid,curves,numbers,signals = [],[],[],[]
    for eta in (0.,1.):
        p = fractions(eta)
        z = tones(A,eta)
        M = z.conj().T@z
        prev = None
        for n in (24,48,96,192,384,768,1536,3072,6144,12288):
            q = discrete_sheet(A,eta,n)
            ext = (4*q-prev)/3 if prev is not None else None
            grid.append(dict(eta=eta,n=n,ring_sq=distances(q)[1,2],area=q[1,2].imag,
                             max_error=np.max(abs(q-M)),
                             richardson="" if ext is None else np.max(abs(ext-M))))
            prev = q
        assert np.max(abs(ext-M))<1e-10
        for N in (1,2,3,4,6,8,12,16,24):
            G = photon(A,eta,N)
            numbers.append(dict(eta=eta,cut=N,max_error=np.max(abs(G-gram(M))),
                                plus=(G[1,1].real+G[2,2].real+2*G[1,2].imag)/4))
        for v in np.arange(721)/720:
            L = A*p@np.exp(-2j*pi*v*K)
            curves.append(dict(eta=eta,periods=v,distance_sq=2*(A-L.real),oriented=L.imag,
                               field=np.sqrt(2*A*p*K)@(-np.sin(2*pi*v*K))))
        for j in range(4):
            signals.append(dict(eta=eta,k=int(K[j]),action_share=p[j],
                                energy_share=p[j]*K[j]/3))
    save("delays-grid",grid)
    save("delays-number",numbers)
    save("delays-curve",curves)
    save("delays-tones",signals)
    # All distances on a period give the cosine coefficients. Withhold the input weights.
    fft = []
    for eta in (0.,1.):
        for n in (3,6,8,10,11,12,24,48):
            t = 2*pi*np.arange(n)/n
            d2 = 2*A*(1-fractions(eta)@np.cos(np.outer(K,t)))
            moments = np.fft.fft(A-d2/2)/n
            obtained = np.array([2*moments[k%n].real for k in K])
            fft.append(dict(eta=eta,n=n,**{f"share{k}":w/A for k,w in zip(K,obtained)},
                            max_share_error=np.max(abs(obtained/A-fractions(eta)))))
            if n>10:
                assert fft[-1]["max_share_error"]<1e-11
    save("delays-invert",fft)
    one,even = check(.25,1.),check(.25,0.)
    gap = one["plus"]-even["plus"]
    save("delays-test",[dict(action=A,gap=gap,threshold=gap/2,risk=.01,bias=.002,
                             per_arm=ceil(log(100)/(gap/2-.002)**2))])


if __name__=="__main__":
    main()
