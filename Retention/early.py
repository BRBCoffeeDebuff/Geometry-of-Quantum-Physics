"""31Q. Cumulative arrival from frequency-resolved operations and an independent network."""
import numpy as np
from scipy.stats import binom
from common import save

L0 = (np.sqrt(1-.84**2)+np.sqrt(1-.36**2))/2
L1 = (np.sqrt(1-.84**2)-np.sqrt(1-.36**2))/2


def network(x,delay,v):
    # x[time, polarization, reference]. The first path mixes a present and a past input.
    n,_,r = x.shape
    y = np.zeros((n+1+delay,2,2,r), complex)
    bath = np.zeros((n+1,2,r),complex)
    y[:n,0,0] = .6*x[:,0]
    y[1:n+1,0,0] += .24*x[:,0]
    y[1:n+1,0,1] = .2*x[:,1]
    y[:n,1,1] = .6*x[:,1]
    bath[:n,0] = L0*x[:,0]
    bath[1:,0] += L1*x[:,0]
    bath[:n,1] = np.sqrt(.6)*x[:,1]
    # Physical change of path basis, an integer wait, then inverse change.
    R = np.stack([v.conj(),[-v[1],v[0]]])
    a = np.einsum("jk,tkbr->tjbr",R,y)
    a[:,0] = np.roll(a[:,0],delay,axis=0)
    y = np.einsum("kj,tkbr->tjbr",R.conj(),a)
    assert abs(np.linalg.norm(y)**2+np.linalg.norm(bath)**2-1)<1e-9
    return y.reshape(len(y),2,-1),np.linalg.norm(bath)**2


def spectrum(k,delay,v):
    z = np.exp(2j*np.pi*np.arange(k)/k)
    A = np.zeros((k,2,4),complex)
    A[:,0,0],A[:,0,3],A[:,1,3] = .6+.24*z,.20*z,.6
    U = np.eye(2)+(z**delay-1)[:,None,None]*np.outer(v,v.conj())
    B = U@A
    # Transpose of the operation's Choi matrix. Only the Gram product is returned.
    S = B.conj().transpose(0,2,1)@B
    assert np.max(abs(S-A.conj().transpose(0,2,1)@A))<1e-9
    lost = np.stack([abs(L0+L1*z)**2, .6*np.ones(k)],axis=-1)
    assert np.max(abs(S[:,[0,3],[0,3]]+lost-1))<1e-9
    return S


def early_bound(S,n,future):
    # Gram matrix of the monomials z^j e_a, from the sampled measurement alone.
    C = np.fft.fft(S,axis=0)/len(S)
    idx = np.arange(n+future)
    T = C[(idx[:,None]-idx[None,:]) % len(S)].transpose(0,2,1,3)
    m = S.shape[-1]
    T = T.reshape(m*len(idx),-1)
    L = m*n
    if not future:
        return T
    X = T[:L,L:]
    return T[:L,:L]-X@np.linalg.pinv(T[L:,L:],hermitian=True,rcond=1e-12)@X.conj().T


def probes(x,A,n):
    # Analyzer A maps (polarization, reference) to a list of accepted amplitudes.
    return np.einsum("bor,tir->toib",A.reshape(len(A),2,-1),x[:n]).reshape(4*n,len(A))


def experiments():
    rng = np.random.default_rng(3117000)
    def rand(shape):
        return rng.normal(size=shape)+1j*rng.normal(size=shape)
    H = np.array([[[1.],[0.]]])
    cases = {"H":H,"plus":np.ones((1,2,1))/np.sqrt(2),"double":np.repeat(H,2,axis=0)/np.sqrt(2),
             "held_pair":np.stack([H[0],np.exp(.73j)*H[0]])/np.sqrt(2),
             "bell":np.eye(2)[None,:,:]/np.sqrt(2),"complex":rand((6,2,2))}
    dirs = [np.ones(2)/np.sqrt(2), np.array([.6,.8j])]
    S = spectrum(128,4,dirs[1])
    extrema = {n:early_bound(S,n,24) for n in range(1,7)}
    rows = []
    for name,x in cases.items():
        x = x/np.linalg.norm(x)
        detectors = {"all":np.eye(2*x.shape[2]),"projection":rand((1,2*x.shape[2]))}
        detectors["projection"] /= np.linalg.norm(detectors["projection"])
        for read,A in detectors.items():
            ideal = None
            for delay in (0,1,4):
                for j,v in enumerate(dirs):
                    y,loss = network(x,delay,v)
                    power = np.sum(abs(y@A.T)**2,axis=(1,2))
                    if ideal is None:
                        ideal = np.cumsum(power)
                    assert abs(sum(power)-ideal[-1]) < 1e-9
                    for i,p in enumerate(np.cumsum(power)):
                        n = min(i+1,len(x))
                        if i<len(x):
                            P = probes(x,A,n)
                            bound = (P.conj().T@extrema[n]@P).trace().real
                        else:
                            # Include zeros through the deadline. A general filter can ring past the pulse.
                            z = np.pad(x,((0,i+1-len(x)),(0,0),(0,0)))
                            P = probes(z,A,i+1)
                            if i+1 not in extrema:
                                extrema[i+1] = early_bound(S,i+1,24)
                            bound = (P.conj().T@extrema[i+1]@P).trace().real
                        opt = ideal[min(i,len(ideal)-1)]
                        assert abs(bound-opt)<1e-9 and p<=bound+1e-9
                        rows.append(dict(source=name,detector=read,delay=delay,path=j,slot=i,
                                         probability=power[i],cumulative=p,bound=bound,
                                         prompt=opt,loss=loss,slack=bound-p))
    save("early-data",rows)
    return rows


def refinement():
    rows = []
    for model in ("matrix","zero_outside","zero_on_edge"):
        for future in (0,1,2,4,8,16,32,64,128):
            for k in (8,64,512):
                if model=="matrix":
                    S = spectrum(k,1,np.ones(2)/np.sqrt(2))
                    exact = .36
                else:
                    a = .4 if model=="zero_outside" else 1.
                    z = np.exp(2j*np.pi*np.arange(k)/k)
                    S = (abs(1+a*z)**2/(1+a)**2)[:,None,None]
                    exact = (1+a)**-2
                value = early_bound(S,1,future)[0,0].real
                good = k>future+1
                if good:
                    assert value>=exact-1e-9
                    if model!="matrix":
                        L = future+1
                        theory = exact*(1+a**(2*L)/np.sum(a**(2*np.arange(L))))
                        assert abs(value-theory)<1e-9
                    if model!="zero_on_edge" and future>=8:
                        assert abs(value-exact)<1e-6
                rows.append(dict(model=model,continuation=future,samples=k,unaliased=int(good),
                                 estimate=value,limit=exact,error=value-exact))
    save("early-refine",rows)


def sampling(rows):
    p = [next(r["probability"] for r in rows if r["source"]=="H" and r["detector"]=="all"
              and r["slot"]==0 and r["path"]==0 and r["delay"]==d) for d in (0,1)]
    null = binom.cdf(552,2048,p[0]-.03)
    miss = binom.sf(552,2048,p[1]+.03)
    assert max(null,miss)<.01 and 552<2048*.27<553
    save("early-design",[dict(null_min=p[0]-.03,alt_max=p[1]+.03,size=null,miss=miss)])
    result = []
    for seed,n in ((3117001,2048),(3117002,32768)):
        rng = np.random.default_rng(seed)
        for d,mu in enumerate(p):
            tail,loss = .4176-mu,1-.4176
            k = rng.multinomial(n,[mu,tail,loss])
            bounds = binom.interval(1-.01/12,n,[mu,tail,loss])
            assert np.all((k>=bounds[0])&(k<=bounds[1]))
            for label,i,rate,a,b in zip(("first","late","miss"),k,(mu,tail,loss),*bounds):
                result.append(dict(seed=seed,n=n,delay=d,cell=label,p=rate,count=i,rate=i/n,
                                   low=int(a),high=int(b)))
    save("early-test",result)


if __name__=="__main__":
    sampling(experiments())
    refinement()
