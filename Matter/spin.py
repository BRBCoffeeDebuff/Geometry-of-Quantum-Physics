"""Noisy half turns and interference of orders. Python 3.12, see spin-protocol.md."""
import numpy as np
from scipy.linalg import expm
from scipy.stats import unitary_group
from free import save

TOL = 1.e-10
SEED = 250004
I = np.eye(2, dtype=complex)
X = I[::-1].copy()
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1.,-1.])
P = np.stack([I,X,Y,Z])
H = (X+Z)/np.sqrt(2)
pi = np.pi


def ports(A, B, phase=0., visibility=1.):
    """Propagate a purified mixed input. Retain both environment records and a path tag."""
    d = A[0].shape[0]
    source = np.eye(d)/np.sqrt(d)
    first = np.einsum("p,ij->pij",H[:,0],source)
    output = np.zeros((2,len(A),len(B),d,d,2),complex)
    for i,M in enumerate(A):
        for j,N in enumerate(B):
            output[0,i,j,:,:,0] = M@(N@first[0])
            other = np.exp(1j*phase)*N@(M@first[1])
            output[1,i,j,:,:,0] = visibility*other
            output[1,i,j,:,:,1] = np.sqrt(1-visibility**2)*other
    final = H@output.reshape(2,-1)
    intensities = np.sum(abs(final)**2,axis=1)
    assert abs(intensities.sum()-1)<TOL
    return intensities[1]


def direct(A,B):
    return sum(np.linalg.norm(M@N-N@M)**2 for M in A for N in B)/(4*len(A[0]))


def axis_data(A):
    """Measure each sign and average to cancel the affine translation."""
    out = []
    for j in P[1:]:
        vals = []
        for sign in (-1,1):
            rho = (I+sign*j)/2
            sigma = sum(M@rho@M.conj().T for M in A)
            vals.append(2*np.trace(rho@sigma).real-1)
        out.append(sum(vals)/2)
    f0 = (1+sum(out))/4
    weights = np.r_[f0,(1+np.array(out))/2-f0]
    assert min(weights)>-TOL
    return np.maximum(weights,0)


def gram(A):
    v = np.einsum("pij,kji->kp",P,A)/2
    return v.T@v.conj()


def exact(A,B):
    a,b = gram(A)[1:,1:],gram(B)[1:,1:]
    return (np.trace(a)*np.trace(b)-np.trace(a@b)).real


def interval(p,q):
    a,b = p[1:],q[1:]
    s = np.sqrt(a*b)
    return a.sum()*b.sum()-s.sum()**2, a.sum()*b.sum()-max(0,2*max(s)-s.sum())**2


def coarse(f,g):
    return max(0,np.sqrt(f*g)-np.sqrt(max(0,(1-f)*(1-g))))**2


def extreme(p,q,high):
    """Real Kraus vectors with prescribed lengths, parallel or forming a polygon."""
    s = np.sqrt(p[1:]*q[1:])
    i,j,k = np.argsort(-s)
    u = np.array([[1.,0.]]*3)
    if high:
        if s[i]>=s[j]+s[k]:
            u[[j,k],0] = -1
        else:
            c = (s[i]**2-s[j]**2-s[k]**2)/(2*s[j]*s[k])
            u[k] = [np.clip(c,-1,1),np.sqrt(max(0,1-c*c))]
            u[i] = -(s[j]*u[j]+s[k]*u[k])/s[i]
    w = np.sqrt(q[1:])[:,None]*u
    A = [np.sqrt(p[0])*I+1j*np.einsum("j,jmn->mn",np.sqrt(p[1:]),P[1:])]
    B = [np.sqrt(q[0])*I,*np.einsum("jl,jmn->lmn",w,P[1:])]
    assert np.max(abs(axis_data(A)-p))<TOL and np.max(abs(axis_data(B)-q))<TOL
    return ports(A,B)


def targeted(f,g):
    if f+g<=1:
        M = np.sqrt(f)*X+np.sqrt(1-f-g if 1-f-g>0 else 0)*Y+np.sqrt(g)*Z
        return [M],[M]
    return [np.sqrt(f)*X+np.sqrt(1-f)*Z],[np.sqrt(1-g)*X+np.sqrt(g)*Z]


def angular(two_j):
    j=two_j/2
    m=np.arange(-j,j+1)
    plus=np.diag(np.sqrt((j-m[:-1])*(j+m[:-1]+1)),-1)
    return (plus+plus.T)/2,(plus-plus.T)/(2j),np.diag(m)


def rotation_checks(rng):
    checks=[]
    for j2 in range(6):
        x,y,z=angular(j2)
        assert np.max(abs(x@y-y@x-1j*z))<TOL
        d=j2+1
        U=expm(-1j*pi*x)
        V=expm(-1j*pi*z)
        W=expm(-2j*pi*y)
        frame=unitary_group.rvs(d,random_state=rng) if d>1 else np.eye(1)
        change=lambda a:frame@a@frame.conj().T
        for phase,tag in [(0.,1.),(.43,1.),(pi,1.),(0.,0.),(0.,.75)]:
            M,N=change(U)*np.exp(.97j),change(V)*np.exp(-1.62j)
            p=ports([M],[N],phase,tag)
            full=ports([W],[np.eye(d)])   # W in both arms, a common operation
            controlled=np.linalg.norm(W-np.eye(d))**2/(4*d)
            ref=(1-(-1)**j2*tag*np.cos(phase))/2
            assert max(abs(p-ref),abs(full),abs(controlled-j2%2))<TOL
            checks.append(dict(spin=j2/2,extra_phase=phase,visibility=tag,
                               order_minus=p,prediction=ref,full_one_arm=controlled,full_both=full))
    save("spin-turns",checks)
    scans=[]
    for theta in np.linspace(0,pi,121):
        A=[expm(-.5j*pi*X)]
        B=[expm(-.5j*pi*(np.cos(theta)*X+np.sin(theta)*Z))]
        p=ports(A,B)
        assert abs(p-np.sin(theta)**2)<TOL
        scans.append(dict(degrees=theta*180/pi,minus=p))
    save("spin-axis",scans)


def random_checks(rng):
    def draw(r):
        return unitary_group.rvs(2*r,random_state=rng)[:,:2].reshape(r,2,2)
    rows=[]
    for idx in range(256):
        m,n=1+idx%4,1+(idx//4)%4
        A,B=draw(m),draw(n)
        p,q=axis_data(A),axis_data(B)
        def rotate(C):
            if len(C)==1:
                return C*np.exp(.151j)
            U=unitary_group.rvs(len(C),random_state=rng)
            return np.einsum("ij,jkl->ikl",U,C)
        f,g=p[1],q[3]
        lower,upper=interval(p,q)
        value=ports(A,B)
        diffs=[direct(A,B)-value,exact(A,B)-value,ports(rotate(A),rotate(B))-value,
               lower-extreme(p,q,False),upper-extreme(p,q,True)]
        for array,target in ((A,p),(B,q)):
            diffs.extend(gram(array).diagonal().real-target)
        error=max(abs(np.array(diffs)))
        assert error<TOL and coarse(f,g)-TOL<=lower<=value+TOL and value<=upper+TOL
        rows.append(dict(trial=idx,r1=m,r2=n,**dict(zip("a0 ax ay az b0 bx by bz".split(),np.r_[p,q])),
                         two_score=coarse(f,g),lower=lower,minus=value,upper=upper,max_error=error))
    save("spin-random",rows)


def drift_checks(rng):
    rows=[]
    for j in range(512):
        w=rng.dirichlet(np.ones(4))
        f,g=rng.random((2,4))
        if j%2:
            f,g=1-.1*f,1-.1*g
        obs=sum(h*ports(*targeted(x,y)) for h,x,y in zip(w,f,g))
        limit=coarse(w@f,w@g)
        assert obs>=limit-TOL
        rows.append(dict(case=j,x=w@f,z=w@g,minus=obs,floor=limit))
    save("spin-drift",rows)
    grid=[]
    for f in np.linspace(0,1,101):
        for g in (0.,.4,.9,.99,1.,f):
            A,B=targeted(f,g)
            p=ports(A,B)
            assert max(abs(p-coarse(f,g)),abs(axis_data(A)[1]-f),abs(axis_data(B)[3]-g))<TOL
            grid.append(dict(x=f,z=g,observed=p,guarantee=coarse(f,g)))
    save("spin-floor",grid)


def controls():
    rows=[]
    u=(X+Y+Z)/np.sqrt(3)
    v=(X+Y-Z)/np.sqrt(3)
    mixture=[X/np.sqrt(3),Y/np.sqrt(3),Z/np.sqrt(3)]
    complement=[(X-Y)/2,(X+Y-2*Z)/np.sqrt(12)]
    for label,B,target in (("same",[u],0.),("one_sign",[v],8/9),("pauli",mixture,2/3),
                           ("perpendicular",complement,1.)):
        a,b=axis_data([u]),axis_data(B)
        assert max(abs(a-b))<TOL
        p=ports([u],B)
        assert abs(p-target)<TOL
        rows.append(dict(case=label,a0=a[0],ax=a[1],ay=a[2],az=a[3],minus=p))
    save("spin-ambiguous",rows)
    rows=[]
    for label,weights in [("independent",[.25]*4),("common",[.5,0,0,.5]),
                          ("opposite",[0,.5,.5,0])]:
        cases=[(a,b) for a in [I,X] for b in [I,Z]]
        value=sum(w*ports([a],[b]) for w,(a,b) in zip(weights,cases))
        rows.append(dict(case=label,f=.5,g=.5,independent_value=.25,actual=value))
    assert np.allclose([r["actual"] for r in rows],[.25,.5,0],atol=TOL,rtol=0)
    save("spin-memory",rows)


if __name__=="__main__":
    rng=np.random.default_rng(SEED)
    rotation_checks(rng)
    random_checks(rng)
    drift_checks(rng)
    controls()
    print("Passed spin signs, channel bounds, frame, path, noise and correlation checks.")
