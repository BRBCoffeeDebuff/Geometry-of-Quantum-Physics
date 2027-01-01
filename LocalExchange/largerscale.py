"""Evaluation at zero in a lognormal polynomial completion."""
from common import np,save,figure,finish,blue,orange,green,gray
import mpmath as mp
mp.mp.dps=100
rng=np.random.default_rng(72003)
name='largerscale'
a=4
rows=[]
for n in range(1,17):
    def gram(i,j):
        return mp.exp(-mp.mpf(a)*(i-j)**2/2)
    G=mp.matrix(n+1,n+1)
    for i in range(n+1):
        for j in range(n+1):
            G[i,j]=gram(i,j)
    v=mp.matrix([1]+[0]*n)
    c=mp.lu_solve(G,v)
    # Q_N 1 is the monic-at-zero polynomial, i.e. projection of 1 onto the
    # complement of positive powers through degree n.
    coeff=c/c[0]
    scaled=mp.matrix([coeff[j]*mp.exp(a*(j+mp.mpf('.5'))) for j in range(n+1)])
    norm2=(coeff.T*G*coeff)[0]
    graph=mp.sqrt((scaled.T*G*scaled)[0])
    prod=mp.fprod([1-mp.exp(-a*j) for j in range(1,n+1)])
    assert abs(prod-norm2)<mp.mpf('1e-80')
    j=np.arange(n+1)
    g=np.exp(-a*(j[:,None]-j[None,:])**2/2)
    z=np.linalg.solve(g,np.eye(n+1)[0])
    q=z/z[0]
    check=q@g@q
    assert abs(check-float(norm2))<1e-10
    vv=q*np.exp(a*(j+.5))
    dbl=np.sqrt(vv@g@vv)
    assert abs(dbl/float(graph)-1)<1e-9
    assert max(abs((g@q)[1:]))<1e-10
    rows.append(dict(degree=n,probability=float(norm2),double=check,product=float(prod),
                     vnorm=float(graph),double_vnorm=dbl,
                     next_test=float(sum(gram(n+1,i)*coeff[i] for i in range(n+1))),
                     limit_error_bound=float(mp.exp(-a*(n+1))/(1-mp.exp(-a)))))
save(name+'-data',rows)
weight=rows[-1]['probability']
gap=.98*weight
trials=[]
for state,r in [('vacuum',weight),('weighted',0.),('packet',0.)]:
    prob=.01+.98*r
    for n in (100,5000):
        mark=rng.random(n)<r
        flip=rng.random(n)<.01
        freq=np.mean(mark^flip)
        se=np.sqrt(prob*(1-prob)/n)
        assert abs(freq-prob)<5*se+1/n
        trials.append(dict(state=state,n=n,expected=prob,observed=freq,se=se,
                     log_false_reject=-n*.36**2,log_miss=-n*(gap-.44)**2))
assert max(np.exp(r['log_false_reject'])+np.exp(r['log_miss']) for r in trials)<.001
save(name+'-trials',trials)
fig,(l,r)=figure(name,'A bounded projection can leave the original domain',(11.2,4.2))
x=[v['degree'] for v in rows]
l.semilogy(x,[v['vnorm'] for v in rows],color=orange,marker='.',label='After multiplying by the scale')
l.semilogy(x,[np.sqrt(v['probability']) for v in rows],color=blue,label='Before multiplication')
l.set(title='Approximating the same projected vector',xlabel='Polynomial cutoff',ylabel='Norm')
l.legend(fontsize=8)
r.bar(np.arange(3),[v['expected'] for v in trials[1::2]],color=blue,alpha=.7)
r.errorbar(np.arange(3),[v['observed'] for v in trials[1::2]],yerr=[2*v['se'] for v in trials[1::2]],
           fmt='.',color=orange,capsize=4)
r.set(title='An engineered flag, 5,000 launches per input',xticks=np.arange(3),
      xticklabels=['Vacuum','Weighted vacuum','One packet'],ylabel='Flag probability',ylim=(0,1.05))
r.tick_params(axis='x',labelsize=8)
finish(fig,name)
