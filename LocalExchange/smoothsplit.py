"""Phase-only synthesis in a small lossless array. An independent smooth split score."""
from scipy.linalg import schur
from itertools import product
from common import np,save,figure,finish,blue,green,orange,gray

name='smoothsplit'
rng=np.random.default_rng(88307)


def uniform_phase(n,z):
    return np.eye(n)+(z-1)*np.ones((n,n))/n


def phases(v):
    return np.exp(1j*np.angle(v))


def recipe(v):
    n=len(v)
    assert 2 <= n <= 4
    a=np.sqrt(n)*abs(v)/2
    assert max(a)<1+1e-12
    x=np.minimum(a,1.)
    # Chord r = exp(i theta)-1. Avoid cancellation at tiny theta.
    r=2*x*(-x+1j*np.sqrt((1-x)*(1+x)))
    ref=(1+r).mean()
    z=(ref-1)/ref
    assert abs(abs(z)-1)<1e-12
    return [np.diag(phases(v)*phases(r).conj()),uniform_phase(n,z),np.diag(r+1)]


def compose(U):
    n=len(U)
    T,V=schur(U,output='complex')
    values=phases(T.diagonal())
    gates=[values[-1]*np.eye(n)]
    for v,lam in zip(V.T[:-1],values[:-1]/values[-1]):
        left,middle,right=recipe(v)
        gates[-1]=gates[-1]@left
        gates.extend([middle,right,uniform_phase(n,lam),right.conj().T,
                      middle.conj().T,left.conj().T])
    return gates


def propagate(gates):
    # Physical propagation via independent FFT implementation on every column.
    M=np.eye(len(gates[0]),dtype=complex)
    for j in range(len(gates)-1,-1,-1):
        if j%2:
            z=gates[j][0].sum()
            M=np.fft.fft(M,axis=0)
            M[0]*=z
            M=np.fft.ifft(M,axis=0)
        else:
            M=gates[j].diagonal()[:,None]*M
    return M


def random_matrix(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]


rows=[]
for n in [2,3,4]:
    I=np.eye(n)
    F=np.fft.ifft(I,axis=0,norm="ortho")
    R=random_matrix(n)
    close=R@np.diag(np.exp(1j*np.arange(n)*1e-12))@R.conj().T
    balanced=I.copy()
    balanced[:2,:2]=np.array([[1,1],[1,-1]])/np.sqrt(2)
    for desc,Us in [('identity',[I]),('equal split',[balanced]),('Fourier',[F]),
                    ('permutation',[I[::-1]]),('near tie',[close]),
                    ('random',[random_matrix(n) for _ in range(350)])]:
        ray,frame,unitary=[],[],[]
        for U in Us:
            G=compose(U)
            assert len(G)==1+6*(n-1)
            frame.append(np.linalg.norm(propagate(G)-U))
            unitary.append(max(np.linalg.norm(A.conj().T@A-I) for A in G))
            for v in U.T:
                ray.append(np.linalg.norm(propagate(recipe(v))@F[:,0]-v))
        assert max(ray+frame+unitary)<1e-9
        rows.append(dict(modes=n,target=desc,frames=len(Us),banks=len(G),
                         ray_error=max(ray),frame_error=max(frame),unitarity=max(unitary)))
save(name+'-data',rows)

# For n > 4 the largest one-step target amplitude has a closed triangle bound.
sizes=[]
for n in range(2,17):
    a=np.sqrt(n)
    z=np.exp(1j*2*np.arcsin(min(1,a/2)))
    M=uniform_phase(n,z)
    v=phases(M[0]).conj()/a
    peak=abs((M@v)[0])**2
    bound=1 if n<=4 else ((3-4/n)**2/n)
    assert abs(peak-bound)<1e-12
    sizes.append(dict(modes=n,peak_power=peak,bound=bound))
save(name+'-sizes',sizes)

bits=np.array(list(product([0,1],repeat=3)))
trials=[]
for desc,amounts in [('blank',[[0,0,0]]),('exclusive',[[.73,0,0]]),('half',[[.5,.5,0]]),
                     ('thirds',[[1/3]*3]),('unbounded scale',[[1e300,1e290,1e200]]),
                     ('unresolved',[[1-1e-8,1e-8,0]]),
                     ('heavy tail',rng.pareto(.5,(4096,3)))]:
    Q=np.array(amounts)
    p=-np.expm1(-Q)
    gap=p.sum(axis=1)+np.expm1(-Q.sum(axis=1))
    law=np.prod(np.where(bits[None,:,:]>0,p[:,None,:],1-p[:,None,:]),axis=2)
    table=law@np.maximum(bits.sum(axis=1)-1,0)
    resolved=np.sum(Q>=.5,axis=1)>=2
    assert np.min(gap-resolved*np.expm1(-.5)**2)>-1e-12
    assert max(abs(gap-table))<1e-12
    trials.append(dict(test=desc,draws=len(Q),mean_gap=gap.mean(),resolved_rate=resolved.mean(),
                       independent_table_error=max(abs(table-gap))))
save(name+'-trials',trials)
# Remove total calibration. Equal score sums can be produced by a larger single deposit.
single=-np.log1p(-2*(-np.expm1(-.5)))
assert abs(-np.expm1(-single)+2*np.expm1(-.5))<1e-14
print("single for equal score sum",single)
fig,(a,b)=figure(name,'One reference phase and a continuous test for splitting',(10.4,3.9))
a.plot([v['modes'] for v in sizes],[v['peak_power'] for v in sizes],'o-',color=blue,ms=4)
a.scatter([5],[.968],color=orange,s=34,zorder=3)
a.annotate('5 paths, 96.8%',(5,.968),xytext=(7,1.004),arrowprops={'arrowstyle':'->','color':gray})
a.set(xlabel='Number of paths',ylabel='Largest power on one path',xticks=[2,3,4,5,8,12,16],ylim=(.4,1.07))
x=np.linspace(0,1,401)
for q,c in [(2,orange),(1,blue),(.5,green)]:
    b.plot(x,np.expm1(-q*x)*np.expm1(-q*(1-x)),color=c,label='Total / L = '+str(q),lw=2)
b.set(xlabel='Fraction of total on first of two ports',ylabel='Excess score',ylim=(-.01,.44))
b.legend(loc='center',bbox_to_anchor=(.5,.65),fontsize=8.5)
finish(fig,name)
