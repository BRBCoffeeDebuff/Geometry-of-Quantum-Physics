"""Stationary pure curves with continuous spectral densities and square loops."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import sqrt,pi,factorial
from scipy.special import j0,roots_hermitenorm
from scipy.stats import binom
rng=np.random.default_rng(70006)
def cycle(K):
    return np.prod(K[np.arange(len(K)),np.roll(np.arange(len(K)),-1)])
def kmat(A):
    d=(abs(A)**2).sum(axis=1)
    return np.exp(A.conj()@A.T-(d[:,None]+d)/2)
def ring(shift=0.):
    t=np.array([0.,pi/2,pi])+shift
    A=np.column_stack([np.cos(t)+1j*np.cos(2*t),np.sin(t),np.sin(2*t)])/sqrt(8)
    return kmat(A)
def wave(grid,freq,p):
    return np.exp(-1j*grid@freq.T)*np.sqrt(p)
rows=[]
for name in ['flat','normal','circle']:
    for L in (8,16,32,64,128):
        if name=='flat':
            h,p=np.polynomial.legendre.leggauss(L)
            f=h[:,None]
            p/=2
            exact=lambda r:np.sinc(r/pi)
        if name=='normal':
            h,p=roots_hermitenorm(L)
            f=h[:,None]
            p/=sqrt(2*pi)
            exact=lambda r:np.exp(-r*r/2)
        if name=='circle':
            theta=np.arange(L)*2*pi/L
            f=np.stack([np.cos(theta),np.sin(theta)],axis=1)
            p=np.ones(L)/L
            exact=j0
        grid=np.linspace(-3,3,39)[:,None]
        if f.shape[1]==2:
            grid=np.column_stack([grid[:,0],np.sin(grid[:,0])])
        Y=wave(grid,f,p)
        K=Y.conj()@Y.T
        r=np.linalg.norm(grid[:,None]-grid,axis=-1)
        err=max(abs(K-exact(r)).ravel())
        if L==128:
            assert err<1e-9
        Q=wave(grid+rng.normal(size=(1,f.shape[1])),f,p)*np.exp(1j*rng.normal(size=(len(grid),1)))
        assert abs(cycle(K[:4,:4])-cycle((Q.conj()@Q.T)[:4,:4]))<1e-9
        rows.append(dict(case=name,nodes=L,error=err,rank=np.linalg.matrix_rank(abs(K)**2,tol=1e-9),
                         phase_error=abs(cycle(K[:4,:4])-cycle((Q.conj()@Q.T)[:4,:4]))))
save('bandtime-data',rows)
square=np.array([[0,0],[.5,0],[.5,.5],[0,.5]],float)
def device(X):
    return (X[:,0]+1j*X[:,1])[:,None]
r=cycle(kmat(device(square)))
assert abs(r-np.exp(-.5+.5j))<1e-9
checks=[]
for i in range(100):
    start=rng.normal(size=2)
    h=rng.uniform(-pi,pi)
    C=np.array([[np.cos(h),-np.sin(h)],[np.sin(h),np.cos(h)]])
    S=square@C+start
    R=kmat(S)
    T=kmat(device(S))
    assert max(abs(abs(R)-abs(T)).ravel())<1e-9
    assert abs(cycle(T)-r)<1e-9 and abs(cycle(R)-abs(r))<1e-9
    assert abs(cycle(T[::-1,::-1])-r.conjugate())<1e-9
    # Arbitrary independent joint frequencies, correlated axes allowed.
    Y=wave(S,rng.normal(size=(11,2)),rng.dirichlet(np.ones(11)))
    test=cycle(Y.conj()@Y.T)
    assert test.real>=-1e-9 and abs(test.imag)<1e-9
    checks.append(dict(turn=i,x=start[0],y=start[1],shift_error=abs(cycle(T)-r),real=cycle(R).real,
                       complex_imag=cycle(T).imag,ordinary_imag=test.imag))
save('bandtime-square',checks)
cut=[]
z=device(square).ravel()
for N in [1,2,4,6,8,12,18]:
    Y=np.stack([z**k/sqrt(factorial(k)) for k in range(N+1)],axis=1)
    Y/=np.linalg.norm(Y,axis=1)[:,None]
    K=Y.conj()@Y.T
    phase=cycle(K)
    E=max(abs(K-kmat(device(square))).ravel())
    if N<=6:
        psi=np.einsum('i,j,k,l->ijkl',*Y)
        assert abs(np.vdot(psi,np.transpose(psi,(1,2,3,0)))-phase)<1e-9
    cut.append(dict(cut=N,imag=phase.imag,error=E))
assert E<1e-9
save('bandtime-cut',cut)
# Actual log moment of one signed Fourier variable for three squared-match kernels.
tail=[]
for u in np.linspace(.05,7,140):
    bad=(np.cosh(u)+np.cosh(2*u)-2)/4
    a=cycle(ring(u)).imag
    assert max(abs(abs(ring(u))**2-abs(ring())**2).ravel())<1e-9
    tail.append(dict(u=u,box=2*np.log(np.sinh(u)/u),gaussian=u*u,oscillator=bad,loop=a))
assert abs(cycle(ring()).imag-cycle(ring(pi)).imag)>.35
save('bandtime-tail',tail)
trials=[]
for name,p in [('null',.505),('alternative',.5*(1+.8*r.imag-.01))]:
    N=1600
    risk=binom.sf(889,N,p) if name=='null' else binom.cdf(889,N,p)
    assert risk<.001
    x=rng.binomial(N,p,50000)
    se=sqrt(p*(1-p)/N/len(x))
    assert abs(x.mean()/N-p)<5*se
    trials.append(dict(case=name,N=N,cut=890,risk=risk,rate=p,batches=len(x),mean=x.mean()/N,
                       se=se,reject=np.mean(x>=890)))
save('bandtime-trials',trials)
fig,(a,b)=figure('bandtime','The same match at every distance can hide the phase of a square',(10.6,3.9))
x=np.linspace(0,1.6,301)
for name,c,style in [('real',blue,'-'),('complex',orange,'--')]:
    K=[kmat(q if name=='real' else device(q)) for q in [square*(2*h) for h in x]]
    a.plot(x,[abs(k[0,1])**2 for k in K],ls=style,color=c,label=name+' displacement')
    b.plot(x,[cycle(k).imag for k in K],ls=style,color=c,label=name+' displacement')
a.set(xlabel='edge length',ylabel='squared overlap')
b.set(xlabel='edge length',ylabel='imaginary part of square loop',ylim=(-.06,.39))
b.scatter([.5],[r.imag],color=green)
a.legend(fontsize=9)
b.legend(fontsize=9)
finish(fig,'bandtime')
