"""31P. Two plates, an unread path and an independently clocked time output."""
import numpy as np
from scipy.stats import binom
from common import save

ETA, BASE = .8, 5
H = np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)


def device(x, phi, p=.5):
    """Explicit splitter, line and phase operations. Returns field and dump."""
    y = np.zeros((2,len(x)+BASE+2),complex)
    y[0,BASE:BASE+len(x)] = np.sqrt(ETA)*x
    for pc in (.5,p):
        C = np.array([[np.sqrt(pc),np.sqrt(1-pc)],[np.sqrt(1-pc),-np.sqrt(pc)]])
        y = C@y
        y[1,1:] = np.exp(1j*phi)*y[1,:-1].copy()
        y[1,0] = 0
    dump = np.sqrt(1-ETA)*x
    assert abs(np.linalg.norm(x)**2-np.linalg.norm(y)**2-np.linalg.norm(dump)**2)<1e-9
    return y,dump


def response(z,phi):
    # Frequency propagation through matrices, independent of tap reconstruction.
    step = np.diag([1.,z*np.exp(1j*phi)])@H
    return step@step[:,0]


def spectral(x,phi,n):
    z = np.exp(-2j*np.pi*np.arange(n)/n)
    U = np.stack([response(w,phi) for w in z],axis=1)
    return np.fft.ifft(U*z**BASE*np.fft.fft(x,n)*np.sqrt(ETA),axis=1)


def prob(y):
    return (abs(y)**2).sum(axis=0)


def normpulse(a):
    return np.array([1.,np.exp(1j*a)])/np.sqrt(2)


def modes(phi):
    y,_ = device(np.array([1.]),phi)
    return y[:,BASE:]/np.sqrt(ETA)


def slot_checks():
    rows,errors,checks = [],[],[]
    waves = {"single":np.ones(1),"in_phase":normpulse(0.),"quadrature":normpulse(np.pi/2),
             "opposite":normpulse(np.pi),"held":normpulse(.73)}
    for phi in (0.,np.pi,.61):
        U = modes(phi)
        G = U.conj().T@U
        c = G[0,1]
        assert np.allclose(G,[[.25,c,0],[c.conjugate(),.5,-c],[0,-c.conjugate(),.25]],
                           atol=1e-9,rtol=0)
        assert abs(abs(c)-.25)<1e-9
        for name,x in waves.items():
            y,loss = device(x,phi)
            q = prob(y)
            for n in (8,16,32,64):
                trial = spectral(x,phi,n)
                w = np.zeros((2,max(n,y.shape[1])),complex)
                w[:,:y.shape[1]] = y
                w[:,:n] -= trial
                err = np.linalg.norm(w)
                if n>=16:
                    assert err<1e-6
                errors.append(dict(phi=phi,pulse=name,n=n,field_error=err,wrapped=int(n<y.shape[1])))
            p = np.zeros(4)
            p[:len(q)-BASE] = q[BASE:]
            if len(x)==2:
                t = np.real(c*x[0]*np.conj(x[1]))*2
                assert max(abs(p/ETA-[.125,.375+t,.375-t,.125]))<1e-9
            rows.append(dict(phi=phi,pulse=name,**{f"ns{BASE+i}":u for i,u in enumerate(p)},
                             miss=np.linalg.norm(loss)**2,mean_given_output=np.arange(len(q))@q/ETA))
        mix = sum(prob(device(normpulse(a),phi)[0]) for a in (0.,np.pi))/2
        assert np.max(abs(mix[BASE:]-ETA*np.array([1,3,3,1])/8))<1e-9
        for coupling in (.5,.56):
            d = prob(device(np.ones(1),phi,coupling)[0])[BASE:]
            yy = prob(device(normpulse(0.),phi,coupling)[0])[BASE:]
            checks.append(dict(phi=phi,p=coupling,impulse_first=d[0],impulse_second=d[1],
                               impulse_last=d[2],double_second=yy[1],dephased_balanced_second=mix[BASE+1]))
    save("echo-data",rows)
    save("echo-refine",errors)
    save("echo-controls",checks)
    return rows


def beats():
    rows = []
    for phi in (0.,np.pi,.61):
        c = (modes(phi).conj().T@modes(phi))[0,1]
        A,rhs = [],[]
        for j in (0,1,2,3):
            w,z = np.exp(1j*np.pi/2*np.array([j,j+1]))
            # Tone comb with a finite start. Sample one interior period in retarded time.
            q = np.arange(20)
            x = (w**(-q)+z**(-q))/np.sqrt(8.)
            p = prob(device(x,phi)[0])[BASE+8:BASE+12]/ETA
            K = 2*np.sum(p*np.exp(1j*np.arange(4)*np.pi/2))
            t = z*w.conjugate()
            d = .25+.5*t+.25*t*t
            u = np.angle(z/w)/2
            angle = j*np.pi/2+u
            assert abs(K-np.vdot(response(w,phi),response(z,phi)))<1e-9
            assert abs(K-d-(1-t)*(c*z+np.conj(c*w)))<1e-9
            A.append([np.cos(angle),-np.sin(angle)])
            rhs.append(np.real((K-d)/(2*(1-t)*np.exp(1j*u))))
            rows.append(dict(phi=phi,lower_index=j,upper_index=j+1,
                             overlap_re=K.real,overlap_im=K.imag,
                             **{f"slot{i}":v*ETA for i,v in enumerate(p)}))
        est = np.linalg.solve(A[:2],rhs[:2])
        assert max(abs(np.array(A)@est-rhs))<1e-9 and abs(est@[1.,1j]-c)<1e-9
    save("echo-beats",rows)


def completion():
    rows = []
    for radius in (0.,.08,.245,.25,.251):
        for angle in (0.,.73,1.19):
            c = radius*np.exp(1j*angle)
            G = np.array([[.25,c,0.],[np.conj(c),.5,-c],[0.,-np.conj(c),.25]])
            d,Q = np.linalg.eigh(G)
            ok = min(d)>=-1e-12
            assert ok==(radius<=.25)
            err = rank = ""
            if ok:
                U = np.diag(np.sqrt(np.maximum(d,0)))@Q.conj().T
                vals = U@np.exp(2j*np.pi*np.outer(np.arange(3),np.arange(127))/127)
                err = np.max(abs(prob(vals)-1))
                rank = int(sum(d>1e-10))
                assert err<1e-9
            rows.append(dict(radius=radius,phase=angle,minimum=min(d),feasible=int(ok),
                             hidden_rank=rank,flat_error=err))
    save("echo-disk",rows)


def sampling(rows):
    bands = []
    for n,seed in ((1024,3116001),(16384,3116002)):
        rng = np.random.default_rng(seed)
        for r in rows[:10:5]:
            p = next(t for t in rows if t["pulse"]=="in_phase" and t["phi"]==r["phi"])
            v = np.array([p[f"ns{i}"] for i in range(BASE,BASE+4)]+[p["miss"]])
            k = rng.multinomial(n,v)
            lo,hi = binom.interval(1-.01/20,n,v)
            assert np.all((lo<=k)&(k<=hi))
            for i,mu,count,L,R in zip(("5","6","7","8","miss"),v,k,lo,hi):
                bands.append(dict(n=n,seed=seed,phi=r["phi"],slot=i,prob=mu,count=count,
                                  rate=count/n,low=int(L),high=int(R)))
    save("echo-test",bands)
    assert 2*np.exp(-1024*(.2-.06)**2)<.01 and np.exp(-1024*(.4-.06-.2)**2)<.05


if __name__=="__main__":
    rows = slot_checks()
    beats()
    completion()
    sampling(rows)
