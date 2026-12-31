"""Recover mean and pair functions for conserved readings on two occupied modes."""
import itertools
import numpy as np
from scipy.linalg import null_space
from common import save

rng = np.random.default_rng(55726)
axes = np.vstack([np.eye(3), -np.eye(3)])
cube = np.array(list(itertools.product([-1., 1.], repeat=3)))/np.sqrt(3)
signs = np.array([[1.,1.,1.], [1.,-1.,-1.], [-1.,1.,-1.], [-1.,-1.,1.]])
pairs = list(itertools.combinations_with_replacement(range(4), 2))
rows = []


def spinor(n):
    x,y,z = n
    if z < -.9999999999:
        return np.array([0., 1.])
    return np.array([np.sqrt((1+z)/2), (x+1j*y)/np.sqrt(2*(1+z))])


def frame(vectors):
    U = np.stack([spinor(s).conj() for s in vectors])*np.sqrt(2/len(vectors))
    assert np.max(abs(U.conj().T@U-np.eye(2))) < 1e-12
    return U


regular = frame(signs/np.sqrt(3))
distorted = frame(-signs*np.sqrt([1/6, 1/3, 1/2]))
five = frame([[0,0,1], [0,0,-1], [1,0,0], [-.5,np.sqrt(.75),0], [-.5,-np.sqrt(.75),0]])
directions = np.vstack([np.eye(3), (np.ones((3,3))-np.eye(3))/np.sqrt(2)])


def coordinates(U):
    x,y = U.T
    return np.stack([np.sum(abs(U)**2,axis=1), 2*(x*y.conj()).real,
                     2*(x*y.conj()).imag, abs(x)**2-abs(y)**2],axis=1)


def design(U):
    F = coordinates(U)
    return np.array([[F[i,k]*F[j,l]+(k!=l)*F[i,l]*F[j,k] for k,l in pairs]
                      for i,j in itertools.combinations(range(len(F)),2)])


def events(U, model):
    # Event generation uses amplitudes, powers and squared minors only.
    shots = []
    n = len(U)
    def power(direction):
        return 2*abs(U@spinor(direction))**2
    baseline = np.sum(abs(U)**2, axis=1)
    wave, filled, copies, dilution, orientation = model
    if wave:
        for s in orientation:
            shots.append((wave/len(orientation), power(s)))
    if filled:
        for i,j in itertools.combinations(range(n),2):
            p = abs(np.linalg.det(U[[i,j]]))**2
            hits = np.zeros(n)
            hits[[i,j]]=1
            shots.append((filled*p, (1-dilution)*baseline+dilution*hits))
    if copies:
        # Two independent preparations along a fixed pure direction.
        prob = power(orientation[0])/2
        for i,j in itertools.product(range(n),repeat=2):
            shots.append((copies*prob[i]*prob[j], np.bincount([i,j], minlength=n)))
    p, X = map(np.array,zip(*shots))
    assert abs(p.sum()-1)<1e-11 and np.min(X)>=-1e-12
    assert np.max(abs(X.sum(1)-2))<1e-11
    mean = p@X
    C = ((X-mean).T*p)@(X-mean)
    return p, X, mean, C


def histogram(U,model):
    p,X,_,_ = events(U,model)
    h = {}
    for w,v in zip(p,X):
        i = tuple(np.round(v,10))
        h[i]=h.get(i,0)+w
    return h


def calibrate(settings, model):
    # Ignore diagonal covariances entirely.
    D = np.vstack([design(U) for U in settings])
    observed = [events(U,model)[2:] for U in settings]
    y = np.concatenate([C[np.triu_indices(len(C),1)] for m,C in observed])
    z = np.concatenate([m for m,C in observed])
    b,_,rank,_ = np.linalg.lstsq(D,y,rcond=None)
    B = np.zeros((4,4))
    for (i,j),x in zip(pairs,b):
        B[i,j]=B[j,i]=x
    F = np.vstack([coordinates(U) for U in settings])
    mean = np.linalg.lstsq(F,z,rcond=None)[0]
    return rank,B,mean


def predict(U, B, mean):
    F = coordinates(U)
    C = F@B@F.T
    C[np.diag_indices(len(U))] -= C.sum(1)
    return F@mean,C


def aligned(model,n):
    a=spinor(n)
    U = np.vstack([a.conj(), [-a[1],a[0]]])
    return events(U,model)[3][0,0]


def random_basis(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0][:,:2]


sphere = (1.,0.,0.,0.,axes)
scaled = (0.,1.,0.,1/np.sqrt(3),axes)
other = (1.,0.,0.,0.,cube)
h = histogram(regular, sphere)
j = histogram(regular, scaled)
assert len(h)==len(j)==6 and max(abs(h[u]-j[u]) for u in h)<1e-12
print("complete laws coincide at six patterns", list(h.items())[:1])
assert abs(aligned(sphere, axes[0])-aligned(scaled, axes[0])-1/3)<1e-12
assert abs(aligned(sphere, axes[0])-aligned(other, axes[0]))<1e-12
assert abs(sum(w for key,w in histogram(frame(axes[[0,3]]),sphere).items() if key[0]==1.)-2/3)<1e-10
assert not any(k[0]==1. for k in histogram(frame(axes[[0,3]]),other))
models = [('axes',sphere), ('scaled',scaled), ('cube',other), ('filled',(0.,1.,0.,1.,axes))]
for k in range(20):
    x=rng.normal(size=(5,3))
    x/=np.linalg.norm(x,axis=1)[:,None]
    models.append(('mixture', (*rng.dirichlet([1.,1.,1.]),rng.uniform(),x)))
for label,settings,n in [('one',[regular],4),('two',[regular,distorted],4),('five',[five],5)]:
    D=np.vstack([design(U) for U in settings])
    print(label, np.linalg.matrix_rank(D), np.linalg.cond(D))
    for i,(name,model) in enumerate(models):
        rank,B,mean=calibrate(settings,model)
        assert rank==(6 if label=='one' else 10)
        # Recover the full noise surface independently from six aligned tests.
        a=np.array([aligned(model,s) for s in directions])
        Q=np.diag(a[:3])
        for m in range(3):
            k,l = [j for j in range(3) if j!=m]
            Q[k,l]=Q[l,k]=a[m+3]-.5*(a[k]+a[l])
        errQ=np.max(abs(Q-(B[1:,1:]-np.eye(3)*B[0,0])))
        assert np.min(np.linalg.eigvalsh(Q)) > -1e-10
        for k in range(12):
            U=random_basis(n)
            # Change blanks only. Completion leaves all generated events unchanged.
            V=null_space(U.conj().T)
            Z=np.linalg.qr(rng.normal(size=(n-2,n-2))+1j*rng.normal(size=(n-2,n-2)))[0]
            A=np.column_stack([U,V@Z])
            assert np.max(abs(A@A.conj().T-np.eye(n))) < 1e-11
            m,C=events(A[:,:2],model)[2:]
            # Also rotate all but two output rays and compare their joint laws.
            W=U.copy()
            W[2:]=Z@W[2:]
            def pair_hist(R):
                p,X,_,_=events(R,model)
                hist={}
                for w,v in zip(p,X):
                    key=tuple(np.round(v[:2],10))
                    hist[key]=hist.get(key,0)+w
                return hist
            h,j=pair_hist(U),pair_hist(W)
            completion=sum(abs(h.get(v,0)-j.get(v,0)) for v in set(h)|set(j))/2
            pred,G=predict(U,B,mean)
            em=np.max(abs(pred-m))
            ec=np.max(abs(G-C))
            if rank==10:
                assert max(errQ,em,ec,completion)<1e-9, (name,i,k,errQ,em,ec,completion)
            rows.append(dict(setting=label,rank=rank,case=name,model=i,trial=k,
                             mean_error=em,cov_error=ec,completion_error=completion,
                             surface_error=errQ,max_aligned=np.max(np.linalg.eigvalsh(Q)),
                             trace=np.trace(Q),test_variance=C[0,0],prediction=G[0,0]))
save('noiseshape-data',rows)
for label in ['one','two','five']:
    print(label, [max(r[k] for r in rows if r['setting']==label)
                  for k in ('mean_error','cov_error','completion_error','surface_error')])
print(len(rows),'rows')
