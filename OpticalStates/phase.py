"""A calibrated boundary wave, a lattice harmonic extension and independent Fock checks."""
from math import sqrt,log,ceil,exp,pi
import numpy as np
from scipy.linalg import expm
from scipy.special import zeta
from scipy.stats import binom
from common import save

S = 2.5
A = 1/zeta(S-1)
C = 2**(1-1/S)*A**(-.5/S)


def weights(j):
    return A*np.array(j,dtype=float)**(-S)


def sheet(U,m):
    # Real time trace of the velocity difference. Period 2 pi, a=1.
    assert m>2*len(U)
    nu = np.fft.fftfreq(m,1/m)
    j = np.arange(1,len(U)+1)
    freq = np.zeros(m,complex)
    freq[j] = np.sqrt(j*weights(j)/(4*pi))*(U-1)
    freq[-j] = freq[j].conj()
    samples = np.fft.ifft(m*freq).real
    fft = np.fft.fft(samples)/m
    primitive = np.zeros_like(fft)
    nonzero = nu!=0
    primitive[nonzero] = fft[nonzero]/(1j*nu[nonzero])
    mass = abs(primitive)**2
    spectral = 2*pi*(mass@abs(nu))
    mu = 2*np.arcsinh(abs(np.sin(pi*nu/m)))
    lattice = m*(mass@np.sinh(mu))
    return spectral,lattice


def reference(j,cut):
    a = np.diag(np.sqrt(np.arange(1,cut)),k=-1)
    psi = expm(sqrt(weights(j))*(a-a.T))[:,0]
    return abs(psi@((-1.)**np.arange(cut)*psi))**2


def targeted(j,E=1):
    v = np.array([sqrt(1-E/j),sqrt(E/j)])
    w = v*np.array([1.,-1.])
    return np.linalg.norm(np.outer(v,v)-np.outer(w,w),ord='nuc')/2


def resonator(j,g):
    v = np.arange(1,j+1,dtype=float)
    # Fourier synthesis with exp(+ikt), stable poles at k=+-12+i*g.
    return ((v-12+1j*g)/(v-12-1j*g))*((v+12+1j*g)/(v+12-1j*g))


def kl(q,p):
    return q*log(q/p)+(1-q)*log((1-q)/(1-p))


def main():
    data,refine,osc = [],[],[]
    for j in [2,5,12,80,37]:
        U = np.ones(j)
        U[-1] = -1
        r2 = 4*weights(j)
        for scale in [4,8,16,64,256,1024]:
            m = scale*j
            f,g = sheet(U,m)
            assert abs(f-r2)<1e-9
            refine.append(dict(j=j,samples=m,spectral=f,lattice=g,relative=g/r2-1))
        for cut in [2,4,8,16,32]:
            overlap = reference(j,cut)
            osc.append(dict(j=j,cut=cut,overlap=overlap,error=abs(overlap-exp(-r2))))
        assert abs(overlap-exp(-r2))<1e-9
        bound = C*r2**(.5/S)
        assert abs(bound-2/sqrt(j))<1e-9
        data.append(dict(j=j,brightness=weights(j),r2=r2,fail=1-overlap,
                         signal=targeted(j),upper=bound,
                         ratio=targeted(j)/bound,small_E_ratio=targeted(j,1e-6)/(bound*1e-3)))
    save("phase-data",data)
    save("phase-sheet",refine)
    save("phase-oscillator",osc)
    resonance = []
    for g in [1.,.1,.01,.001,.0001]:
        for h in [16,32,128,512,2048]:
            U = resonator(h,g)
            j = np.arange(1,h+1)
            x = weights(j)
            r2,lattice = sheet(U,8*h)
            assert max(abs(abs(U)-1))<1e-12 and abs(r2-x@(abs(U-1)**2))<1e-9
            resonance.append(dict(linewidth=g,cut=h,probe_energy=x@j,
                                  r2=r2,off_target=r2-x[11]*abs(U[11]-1)**2,
                                  signal=abs(U[11]-1)*sqrt(11)/12,
                                  response_periods=1/(2*pi*g)))
    save("phase-resonance",resonance)
    # Coherent signal superposition with two active harmonics, j=1 and 5.
    occ = np.array([[0,0],[1,0],[2,0],[0,1],[1,1]])
    probs = np.array([.67,.2,.03,.06,.04])
    E = probs@(occ@[1,5])
    checks = []
    for phi in [0,.0001,.01,.37,pi/2,pi]:
        angles = np.array([phi/3,-phi])
        v = np.sqrt(probs)
        w = v*np.exp(1j*(occ@angles))
        D = np.linalg.norm(np.outer(w,w.conj())-np.outer(v,v),ord='nuc')/2
        r2 = weights([1,5])@(abs(np.exp(1j*angles)-1)**2)
        bound = C*sqrt(E)*r2**(.5/S)
        assert D<=bound+1e-9 and abs(D**2-(1-abs(w@v)**2))<1e-9
        checks.append(dict(phi=phi,E=E,distance=D,upper=bound,erased=0))
    save("phase-two",checks)
    p = 1-reference(12,32)
    bias = .0001
    n = ceil(log(100)/min(kl(p/2,bias),kl(p/2,p-bias)))
    k = int(n*p/2)+1
    save("phase-test",[dict(p=p,threshold=p/2,launches=n,min_count=k,bias=bias,
                            false_positive=binom.sf(k-1,n,bias),
                            false_negative=binom.cdf(k-1,n,p-bias))])


if __name__=="__main__":
    main()
