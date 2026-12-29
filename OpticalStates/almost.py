"""41C. Test a pulse-independent stability estimate on local special-unitary drives."""
from math import sqrt,pi,exp,ceil,log
import numpy as np
from common import save
from quiet import qmatrix,elementary,geometry,amplitudes
from onepole import shape
from scipy.optimize import minimize

SEED=12941
CEILING=(1+exp(-1))/2


def certificate(p,delta,m):
    # Upper estimates throughout. A negative denominator means no useful bound.
    L=2*delta/(p-delta) if p>delta else 1.
    sigma=L/(p-L) if p>L else 1.
    d=sigma/(1-2*sigma)**2 if sigma<.5 else 1.
    c=min(1.,sqrt(2*d))
    coeff=2*(1-c)/3-4*sqrt(c/3)
    q=min(c,2*d/coeff) if coeff>0 else c
    e2=min(1.,L+2*sigma+q)
    h2=(sqrt(e2)+sqrt(2*m*delta))**2
    loss=min(1.,1-p+delta+m*e2+h2)
    return dict(m=m,p=p,delta=delta,L=L,sigma=sigma,d=d,c=c,q=q,e2=e2,h2=h2,
                loss=loss,upper=min(1.,CEILING+sqrt(loss)))


def certify():
    rows=[]
    for m in (2,3,4,8):
        for p in (1.,1.-1.e-6,.999):
            for delta in [0.,1.e-10,1.e-9,1.e-8,1.e-7,1.e-6,1.e-5,.0001,.001,.01]:
                rows.append(certificate(p,delta,m))
    save("almost-data",rows)
    save("almost-curve",[certificate(1.-u,u,m) for u in np.geomspace(1.e-10,.001,241)
                          for m in [2,3,8]])
    assert certificate(.999999,.000001,3)['upper']<.70
    bias=.01
    cut=.825
    n=ceil(log(100)/(2*(.125-bias)**2))
    save("almost-test",[dict(n=n,required=int(n*cut)+1,cut=cut,bias=bias,
        risk=exp(-2*n*(.125-bias)**2),previous=exp(-2*(n-1)*(.125-bias)**2))])


def product_projection(X,Y):
    d=len(X)
    value=0.
    for l in range(2*d-1):
        M=sum(np.outer(X[j],Y[l-j]) for j in range(max(0,l-d+1),min(d,l+1)))
        value+=np.linalg.norm(M)**2/(l+1)
    return value


def disk(X,Y,n):
    r,w=np.polynomial.legendre.leggauss(n)
    z=np.sqrt((r+1)/2)[:,None]*np.exp(2j*pi*np.arange(4*n)/(4*n))
    polys=z[:,:,None]**np.arange(len(X))
    fx=np.sum(abs(polys@X)**2,axis=-1)
    fy=np.sum(abs(polys@Y)**2,axis=-1)
    return w@np.mean(fx*fy,axis=1)/2


def recenter(W,X):
    # Independently try a clock from the dominant orbital. The first
    # pair amplitude is a polynomial evaluated by replacing one row.
    d,m=X.shape
    def score(p):
        b=complex(*p)
        x=(b**np.arange(d))@X
        return -(1-abs(b)**2)*np.linalg.norm(x)**2
    opt=minimize(score,[0.,0.],method='BFGS',tol=1.e-10)
    b=complex(*opt.x)
    assert abs(b)<1
    powers=b**np.arange(d)
    u=powers@X
    u/=np.linalg.norm(u)
    row=np.kron(powers,u.conj())@W[d*m:]
    vec=np.zeros(m,complex)
    for i in range(d):
        for j in range(m):
            A=W[:d*m].copy()
            A[(d-1-i)*m+j]=row
            vec[j]+=powers[i]*np.linalg.det(A)
    v=(1-abs(b)**2)*vec.conj()
    v-=u*(u.conj()@v)
    return abs(b),np.linalg.norm(v)**2


def sample():
    rng=np.random.default_rng(SEED)
    rows=[]
    bench=[]
    for m in [2,3,4]:
        for k in [1,2,4]:
            for strength in [0.,1.e-10,1.e-8,1.e-7,1.e-6,1.e-5,.001,.1]:
                for trial in range(3):
                    n=64
                    z=np.exp(-2j*pi*np.arange(n)/n)
                    R=qmatrix(rng,m)
                    V=qmatrix(rng,m)
                    t=1.-strength
                    U=V@elementary(z,m,strength,k)@R@elementary(z,m,t)
                    U/=np.exp(1j*np.angle(np.linalg.det(V@R))/m)
                    d=k+1
                    C,W,errors=geometry(U,d)
                    vacuum,A,B,perr=amplitudes(W,m)
                    p=1-abs(vacuum)**2
                    c=np.fft.ifft(U,axis=0)
                    H=c[np.add.outer(np.arange(d),np.arange(d))+1]
                    K=H.transpose(0,2,1,3).reshape(m*d,m*d)
                    L,s,Y=np.linalg.svd(K)
                    X=L[:,0].reshape(d,m)
                    Y=Y[0].reshape(d,m)
                    S=s@s
                    delta=max(0.,S-p)
                    coord=product_projection(X,Y)
                    integral=disk(X,Y,d+1)
                    ell=s[1:]@s[1:]
                    upper=ell/s[0]**2
                    # Test a specified trial transfer at the unshifted clock.
                    # It need not coincide with the best recentered state.
                    u=X[0]/np.linalg.norm(X[0])
                    v=A.conj().T@u
                    v-=u*(u.conj()@v)
                    overlap=np.linalg.norm(v)**2
                    bound=certificate(p,delta,m)
                    shift,adapted=recenter(W,X)
                    check=max(abs(integral-coord),abs(S-np.trace(C[m*d:,m*d:]).real),
                        errors['purity_error'],perr,1-coord-upper,abs(np.trace(A)),1-bound['loss']-max(overlap,adapted))
                    assert check<1.e-8,check
                    rows.append(dict(m=m,k=k,strength=strength,trial=trial,p=p,S=S,delta=delta,
                        other=ell,defect=1-coord,defect_bound=upper,integral_error=abs(integral-coord),
                        direct=overlap,shift=shift,adapted=adapted,guaranteed=1-bound['loss'],check=check))
                    if k==4 and m==3 and strength==.1 and trial==0:
                        for nodes in [1,2,3,4,6,10]:
                            q=disk(X,Y,nodes)
                            bench.append(dict(nodes=nodes,projection=coord,disk=q,error=abs(q-coord)))
    save("almost-loops",rows)
    save("almost-disk",bench)


def displacement():
    # A scalar b clock in each of two orthogonal channels.
    rows=[]
    for b in [.25,.65,.9,.975]:
        for N,d in [(64,12),(512,12),(512,64),(4096,128),(8192,384)]:
            z=np.exp(-2j*pi*np.arange(N)/N)
            w=shape(z,b)
            I=np.zeros((N,2,2),complex)
            I[:,0,0]=w
            I[:,1,1]=w.conj()
            coeff=np.fft.ifft(I,axis=0)
            K=coeff[np.add.outer(np.arange(d),np.arange(d))+1,0,0]
            # Rank-one orbital. Test truncation and aliasing against the
            # infinite analytic overlap, independent of the disk projection.
            s=np.linalg.svd(K,compute_uv=False)
            rows.append(dict(b=b,N=N,d=d,level_sum=s@s,
                mean_exact_block=(1-b**(2*d))**2,full_error=abs(1-s@s),
                alias=abs(s@s-(1-b**(2*d))**2),
                old_clock=(1-b*b)**2,matched_clock=1.))
    assert max(row['full_error'] for row in rows if row['d']==384)<1.e-8
    save("almost-clock",rows)


def varying_det():
    rows=[]
    for b in [0.,.1,.5,.9,.99,.999]:
        # Particle at center of the disk and vacancy at b. Projection
        # product against a common kernel, maximized at hyperbolic midpoint.
        t=b/(1+sqrt(1-b*b))
        maxsq=(1-t*t)**2
        x=np.linspace(0,b,50001)
        direct=max((1-x*x)**2*(1-b*b)/(1-b*x)**2)
        assert abs(direct-maxsq)<1.e-8
        rows.append(dict(b=b,S=1.,p=1.,midpoint=t,best=maxsq,grid=direct))
    save("almost-broken",rows)


if __name__=="__main__":
    certify()
    sample()
    displacement()
    varying_det()
