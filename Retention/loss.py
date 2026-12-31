"""31W. Unequal raw returns, sharp geometry and finite measurement controls."""
import numpy as np
from scipy.optimize import minimize, brentq
from scipy.stats import binom, beta
from common import save


def norm2(x):
    return np.vdot(x,x).real


def pair_limit(a,b,t):
    """Minimum squared distance for two lengths a <= b and sum at least t."""
    if a==0 or t<=b-a:
        return 0.
    if t*t>=b*b+3*a*a:
        return a*a
    den = 2*(a*a+b*b)-t*t
    return max(0.,((a+b)**2-t*t)*(t*t-(b-a)**2)/(4*den))


def guarantee(lengths,G):
    l = np.sort(lengths)
    if len(l)<2 or min(l)<0 or max(l)>1 or G<0 or np.sqrt(G)>np.mean(l)+1e-12:
        raise ValueError("Infeasible lower limit or lengths")
    return pair_limit(*l[:2],len(l)*np.sqrt(G)-sum(l[2:]))


def example(lengths,G):
    l = np.sort(lengths)
    a,b = l[:2]
    t = np.clip(len(l)*np.sqrt(G)-sum(l[2:]),b-a,a+b)
    c = np.clip((t*t-a*a-b*b)/(2*a*b),-1.,1.) if a else 1.
    v = l.astype(complex)
    v[0] *= c+1j*np.sqrt(max(0.,1-c*c))
    if abs(v[0]+v[1])>1e-14:
        v[2:] *= np.exp(1j*np.angle(v[0]+v[1]))
    return v[:,None]


def closest(v):
    """Direct optimization over arbitrary input weights with tangent certificate."""
    d = len(v)
    M = (v@v.conj().T).real
    res = minimize(lambda w:w@M@w,np.full(d,1/d),jac=lambda w:2*M@w,
                   method="SLSQP",bounds=[(0.,1.)]*d,constraints=[
                   dict(type="eq",fun=lambda w:sum(w)-1,jac=lambda w:np.ones(d))],
                   options={"maxiter":600,"ftol":1e-14})
    w = res.x
    gap = 2*(res.fun-min(M@w))
    assert res.success and abs(sum(w)-1)<1e-9 and gap<1e-6
    return res.fun,w,gap


def full(v,phi):
    """Launch a state with a reference and propagate success and loss separately."""
    d = len(v)
    out = v[:,None,:]*phi[:,:,None]
    miss = np.sqrt(np.maximum(0.,1.-np.sum(abs(v)**2,axis=1)))[:,None]*phi
    assert abs(norm2(out)+norm2(miss)-1)<1e-9
    return norm2(np.einsum("ir,ire->e",phi.conj(),out))


LENGTHS = np.array([.6,.7,.8,.9])


def controls():
    primary = []
    for label,v in (("aligned",LENGTHS[:,None]),("inverted",(LENGTHS*[-1,1,1,1])[:,None]),
                    ("labels",np.diag(LENGTHS))):
        G = full(v,np.ones((4,1))/2)
        q,w,gap = closest(v)
        target = full(v,np.array([[1.],[1.],[0.],[0.]])/np.sqrt(2))/2
        primary.append(dict(case=label,flat=G,minimum=q,certificate=guarantee(LENGTHS,G),
                       pair_joint=target,miss=1.-np.mean(LENGTHS**2),gap=gap))
    save("loss-controls",primary)
    try:
        guarantee(LENGTHS,.60)
    except ValueError:
        pass
    else:
        raise AssertionError("Impossible flat measurement accepted")


def curves():
    rows = []
    for name,l in (("primary",LENGTHS),("equal",np.full(4,.75)),("weak",np.array([.08,.9,.95])),
                   ("two",np.array([.4,.8])),("zero",np.array([0.,.64,.8]))):
        d = len(l)
        for j,G in enumerate(np.linspace(0.,l.mean()**2,101)):
            sharp = guarantee(l,G)
            v = example(l,G)
            measured = full(v,np.ones((d,1))/np.sqrt(d))
            q,w,gap = closest(v)
            check = full(v,np.diag(np.sqrt(w)))
            assert measured>=G-1e-9 and max(abs(sharp-q),abs(q-check))<1e-9
            weak = max(0.,min(l)-(l.sum()-d*np.sqrt(G))/2)**2
            naive = max(0.,np.sqrt(np.mean(l*l))*(1-d/2)+d*np.sqrt(G)/2)**2
            assert weak<=sharp+1e-9
            rows.append(dict(case=name,step=j,lower_G=G,achieved_G=measured,sharp=sharp,
                             numerical=q,purification=check,weakest=weak,naive=naive,
                             w1=w[0],w2=w[1],gap=gap))
    save("loss-data",rows)


def random_checks():
    rows = []
    rng = np.random.default_rng(3123000)
    for d in (2,3,4,5,9):
        for j in range(100):
            k = [1,2,4,7][j%4]
            v = rng.normal(size=(d,k))+1j*rng.normal(size=(d,k))
            v[:,0] += (0.,2.,10.,40.,100.)[j%5]
            l = rng.uniform(.04,.999,d)
            v *= (l/np.linalg.norm(v,axis=1))[:,None]
            psi = rng.normal(size=(d,3))+1j*rng.normal(size=(d,3))
            psi /= np.linalg.norm(psi)
            G = full(v,np.ones((d,1))/np.sqrt(d))
            actual = full(v,psi)
            sharp = guarantee(l,G)
            q,w,gap = closest(v)
            assert q>=sharp-1e-9 and actual>=q-1e-6
            extremal = example(l,G)
            q2,w2,gap2 = closest(extremal)
            assert abs(q2-sharp)<1e-9
            rows.append(dict(d=d,held=int(d in (5,9)),case=j,n_env=k,G=G,minimum=q,
                             sharp=sharp,achieved=q2,actual=actual,gap=max(gap,gap2)))
    save("loss-tags",rows)

def conservative(low,high,wrong,flat,early,p=.5):
    d = len(low)
    off = np.sqrt((1-1/d)*sum(wrong))
    g = max(0.,np.sqrt(flat)-off)
    a = np.sqrt(min(low))
    upper = np.sqrt(np.sort(high))
    q = pair_limit(a,upper[1],d*g-sum(upper[2:]))
    actual = max(0.,np.sqrt(q)-off)**2
    return max(0.,np.sqrt((1-p)*actual)-np.sqrt(p*early))**2


def crosstalk():
    rng = np.random.default_rng(3123000+100)
    rows = []
    for d in (3,4,5,9):
        for j in range(40):
            # A contraction into d return slots and two environmental labels.
            A = np.zeros((2,d,d+1),complex)
            A[0,np.arange(d),np.arange(1,d+1)] = rng.uniform(.4,.9,d)
            t = (.0005,.003,.01,.03)[j%4]
            A += t*(rng.normal(size=A.shape)+1j*rng.normal(size=A.shape))/np.sqrt(4*d)
            A /= max(1.,np.linalg.norm(A.reshape(2*d,d+1),2))
            late = A[:,:,1:]
            p = rng.random()
            correct = np.sum(abs(np.diagonal(late,axis1=1,axis2=2))**2,axis=0)
            wrong = np.sum(abs(late)**2,axis=(0,1))-correct
            early = norm2(A[:,:,0])
            G = norm2(late.sum(axis=(1,2))/d)
            phi = rng.normal(size=(d,2))+1j*rng.normal(size=(d,2))
            phi /= np.linalg.norm(phi)
            psi = np.vstack(([[np.sqrt(p),0.]],np.sqrt(1-p)*phi))
            actual = norm2(np.einsum("ir,eij,jr->e",phi.conj(),A,psi))
            pred = conservative(correct,correct,wrong,G,early,p)
            assert pred<=actual+1e-9
            rows.append(dict(d=d,case=j,wrong=sum(wrong),early=early,p=p,flat=G,
                             bound=pred,joint=actual))
    save("loss-leak",rows)
    # The two unwanted exchanges cancel for the flat probe but add on a dark input.
    H = np.array([[0,1,-1,0],[1,0,0,-1],[-1,0,0,1],[0,-1,1,0]],float)
    x = np.array([1.,-1.,1.,-1.])/2
    records = []
    for k in (0.,.001,.005,.01,.05,.1,.2):
        A = .6*np.eye(4)+k*H
        assert np.linalg.norm(A,2)<=1+1e-9
        actual = (x@A@x)**2
        naive = guarantee(np.diag(A),.36)
        safe = conservative(np.diag(A)**2,np.diag(A)**2,np.full(4,2*k*k),.36,0.,p=0.)
        assert safe<=actual+1e-9 and (not k or naive>actual)
        records.append(dict(k=k,flat=A.mean()**2*16,correct=.36,each_wrong=2*k*k,
                            ignored=naive,matched=actual,safe=safe))
    save("loss-mixing",records)


ALPHA = .009
BIAS = .0001
N = 1048576
CELLS = ["slot1","slot2","slot3","slot4","wrong1","wrong2","wrong3","wrong4",
         "flat","early","joint"]
M = len(CELLS)


def limits(k,n):
    u = ALPHA/(2*M)
    lo = np.where(k==0,0.,beta.ppf(u,k,n-k+1))
    hi = np.where(k==n,1.,beta.ppf(1-u,k+1,n-k))
    return np.maximum(0.,lo-BIAS),np.minimum(1.,hi+BIAS)


def experiment():
    rows = []
    s = LENGTHS**2
    G = LENGTHS.mean()**2
    switch = sum(s[:2])/8
    honest = sum(LENGTHS[:2])**2/8
    for seed,n in ((3123001,65536),(3123002,N)):
        rng = np.random.default_rng(seed)
        for name,joint in (("aligned",honest),("switched",switch)):
            rates = np.r_[s,np.zeros(4),G,0.,joint]
            k = rng.binomial(n,rates)
            a,b = binom.interval(1-.01/(4*M),n,rates)
            assert np.all((a<=k)&(k<=b))
            lo,hi = limits(k,n)
            rule = conservative(lo[:4],hi[:4],hi[4:8],lo[8],hi[9])
            for i,cell in enumerate(CELLS):
                unused = (n-k[i]-k[i+4] if i<4 else
                          n-k[i]-k[i-4] if i<8 else n-k[i])
                rows.append(dict(model=name,n=n,seed=seed,cell=cell,truth=rates[i],
                                 observed=k[i]/n,count=k[i],remaining=unused,
                                 sim_lo=int(a[i]),sim_hi=int(b[i]),lo=lo[i],hi=hi[i],
                                 joint_lower=rule,joint_upper=hi[-1],
                                 reject=int(hi[-1]<rule) if n==N else ""))
    save("loss-test",rows)
    u = ALPHA/(2*M)
    half = np.sqrt(-np.log(u)/(2*N))
    radius = 2*half+BIAS
    zero = 1-u**(1/N)+BIAS
    q = conservative(s-radius,s+radius,np.full(4,zero),G-radius,zero)
    assert q>switch+radius
    cross = lambda w: conservative(s,s,np.full(4,w),G,0.)-switch
    cutoff = brentq(cross,0,.01)
    save("loss-design",[dict(n=N,alpha=ALPHA,per_side=u,half=half,radius=radius,
                             zero=zero,guarantee=q,alternative=switch+radius,critical_wrong=cutoff)])
    save("loss-sensitivity",[dict(each_wrong=w,guarantee=cross(w)+switch)
                              for w in (0.,.00001,.0001,.0005,.001,.002,.005,.01)])


if __name__=="__main__":
    controls()
    curves()
    random_checks()
    crosstalk()
    experiment()
