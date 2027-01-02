"""Check shifted scale spaces and the limits of tests with few recovery vectors."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import cholesky,solve_triangular
rng=np.random.default_rng(72006)
name='twopackets'
def logm(x):
    return 2*x*(x-1)

rows=[]
for N in [3,6,12]:
    j=np.arange(N+1)
    G=np.exp(-2.*(j[:,None]-j)**2)
    R=cholesky(G,lower=False)
    for point in [0.,1.]:
        # Riesz vector for evaluating at 'point' in the weight-two norm
        a=point**j*np.exp(-.5*logm(2+2*j))
        z=np.linalg.solve(G,a)
        y=solve_triangular(R.T,a,lower=True)
        assert np.linalg.norm(y-R@z)<1.e-10
        for n in (1,2):
            c=np.linalg.solve(G[n:,n:],a[n:])
            loss=1-(a[n:]@c)/(a@z)
            Q=np.linalg.qr(R[:,n:])[0]
            direct=np.linalg.norm(y-Q@(Q.T@y))**2/(y@y)
            assert abs(loss-direct)<1.e-9
            norm2=point**(2*n)*(a@z)
            rows.append(dict(degree=N,point=point,n=n,image_norm_squared=norm2,
                             relative_defect=loss if norm2 else None,residual=direct*norm2))
            if point:
                assert loss>.95
            else:
                assert norm2==0
        # Check <q, T(vp)> = <v q,Tp> by the Hankel evaluation matrix
        # in unnormalized monomials, with p and q of degree below the cutoff.
        moments=point**(j[:,None]+j)
        assert np.linalg.norm(moments[:-1,1:]-moments[1:,:-1])<1e-10
save(name+'-data',rows)

growth=[]
for n in range(13):
    ratio=np.exp((logm(4+2*n)-logm(2+2*n))/2)
    assert abs(ratio/np.exp(8*n+10)-1)<1e-10
    growth.append(dict(degree=n,ratio=ratio))
save(name+'-growth',growth)

# A five-dimensional register. Compare the span of only v^n with all five
# directions. The column phases are independent of which projection is read.
v=np.array([.5,.8,1.,1.3,1.5])
phase=(-1.)**np.arange(5)
trials=[]
for n in [1,2]:
    x=v**n
    x/=np.linalg.norm(x)
    output=x*phase
    for cut in [0,4]:
        Q=np.linalg.qr(v[:,None]**(n+np.arange(cut+1)))[0]
        projected=Q@(Q.T@output)
        loss=np.linalg.norm(output-projected)**2
        theory=1-abs(np.dot(x*x,phase))**2 if cut==0 else 0.
        assert abs(loss-theory)<1e-10
        if cut==0:
            assert loss>.5
        for N in (500,5000):
            freq=rng.binomial(N,theory)/N
            se=np.sqrt(theory*(1-theory)/N)
            assert abs(freq-theory)<5*se+1/N
            risk=np.exp(-2*N*(.18 if cut else .28)**2)
            assert risk<.001
            trials.append(dict(n=n,degree=cut,N=N,loss=theory,observed=freq,se=se,
                               log_risk=-2*N*(.18 if cut else .28)**2))
save(name+'-trials',trials)
fig,(l,r)=figure(name,'A weak identity does not guarantee packet recovery',(11.,4.2))
l.semilogy(range(len(growth)),[u['ratio'] for u in growth],color=blue,marker='o')
l.set(title='The cost of a constant multiplier',xlabel='Degree of input monomial',ylabel='Norm at weight four / norm at weight two')
rows=trials[::2]
r.bar(range(4),[u['loss'] for u in rows],color=[blue,green]*2,alpha=.7)
r.errorbar(range(4),[u['observed'] for u in rows],yerr=[2*u['se'] for u in rows],fmt='.',color=orange,capsize=4)
r.set(xticks=range(4),xticklabels=['Pair\none','Pair\nall five','Quartet\none','Quartet\nall five'],
      ylim=(-.04,1.06),ylabel='Loss probability',title='A restricted recovery can miss most of the signal',
      xlabel='Packet and number of fitted directions')
finish(fig,name)
