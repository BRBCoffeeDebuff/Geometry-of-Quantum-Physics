"""Pairwise independence at every separation with a detectable triple, via proper rotations."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.spatial.transform import Rotation
name='beyondpairs'
h=-1/np.sqrt(3)
def target(t):
    # Positive when the first cut is below the equator.
    return (t**3-t)/64
def integrate(t):
    # Split the vertical integral at both cuts, use an azimuth grid integrating the needed harmonics.
    v,w=np.polynomial.legendre.leggauss(4)
    edges=np.unique([-1,t,0,1])
    z=[];b=[]
    for l,u in zip(edges,edges[1:]):
        z.extend((l+u)/2+(u-l)*v/2)
        b.extend(w*(u-l)/4)
    z=np.repeat(z,8)
    x=np.sqrt(1-z*z)*np.cos(2*np.pi*np.arange(len(z))/8)
    b=np.repeat(b,8)/8
    Q=(1+.5*np.outer(x,z)+np.outer((3*z*z-1)/2,x*z))*b[None,:]
    assert Q.min()>-1.e-9 and np.max(abs(Q@Q-b[None,:]))<1.e-9
    s=2*(z<=0)-1
    return (b*(2*(z<=t)-1))@(Q@(s*(Q@s)))
def sphere(n,rng):
    z=rng.normal(size=(n,3))
    return z/np.linalg.norm(z,axis=1)[:,None]
def rotate(X,rng,mode):
    if mode=='fresh':return sphere(len(X),rng)
    out=np.empty_like(X)
    start=0
    while start<len(X):
        n=int(2.08*(len(X)-start))+40
        V=Rotation.from_quat(rng.normal(size=(n,4))).as_matrix()
        f=np.ones(n)
        if mode!='no_linear':f+=.5*V[:,2,0]
        if mode!='no_quadratic':f+=V[:,0,2]*V[:,2,2]
        assert f.min()>=0 and f.max()<=2
        ok=np.flatnonzero(2*rng.random(n)<f)[:len(X)-start]
        H=V[ok]
        if mode=='reverse':H=H.transpose(0,2,1)
        end=start+len(ok)
        out[start:end]=np.einsum('ijk,ik->ij',H,X[start:end])
        start=end
    return out
def run():
    rng=np.random.default_rng(8626)
    data=[];rows=[];pairs=[]
    for t in np.r_[np.linspace(-.99,.99,41),h,-h]:
        q=integrate(t)
        assert abs(q-target(t))<1.e-9
        data.append(dict(height=t,p=(1+t)/2,analytic=target(t),quadrature=q))
    save(name+'-data',data)
    cuts=[h,0.,.4]
    for mode in ['forward','reverse','fresh','no_linear','no_quadratic']:
        N=2000000 if mode=='forward' else 200000
        chunks=[]
        for _ in range(N//25000):
            X=sphere(25000,rng);levels=[X[:,2]]
            for k in range(5 if mode=='forward' else 2):
                X=rotate(X,rng,mode)
                levels.append(X[:,2])
            assert max(abs(np.linalg.norm(X,axis=1)-1))<1.e-9
            chunks.append(np.asarray(levels))
        z=np.hstack(chunks)
        for a,c in [(h,0.),(0.,0.),(.4,0.),(0.,h)]:
            x=4*(z[0]<=a)+2*(z[1]<=0)+(z[2]<=c)
            table=np.bincount(x,minlength=8)
            score=2*table[[1,2,4,7]].sum()/N-1
            truth=target(a) if mode=='forward' and c==0 else target(c) if mode=='reverse' and a==0 else 0.
            assert abs(score-truth)<np.sqrt(2*np.log(40/.01)/N)
            rows.append(dict(model=mode,N=N,p=(1+a)/2,q=.5,r=(1+c)/2,product=score,exact=truth,
                             cells_000_to_111=' '.join(map(str,table))))
        if mode=='forward':
            for j in range(1,6):
                for a in cuts:
                    for b in cuts:
                        v=np.mean((z[0]<=a)&(z[j]<=b));p=(a+1)/2;q=(b+1)/2
                        assert abs(v-p*q)<np.sqrt(np.log(90/.01)/(2*N))
                        pairs.append(dict(N=N,lag=j,p=p,q=q,observed=v,expected=p*q,error=v-p*q))
    save(name+'-trials',rows);save(name+'-pairs',pairs)
    power=[]
    for n in [20000,200000,1000000,1500000,2000000,4000000]:
        cutoff=.0005+np.sqrt(2*np.log(100)/n)
        power.append(dict(n=n,threshold=cutoff,margin=target(h)-2*cutoff))
    save(name+'-power',power)
    fig,(l,r)=figure(name,'Three readings reveal what every pair misses',(10.6,4.1))
    for i,col in enumerate([blue,green,orange]):
        q=[v for v in pairs if v['p']==(1+cuts[i])/2]
        l.scatter([v['lag']+.072*(i-1) for v in q],[100*v['error'] for v in q],
                 color=col,label=f"{q[0]['p']:.1%}",s=22)
    l.axhline(0,ls=':',color=gray)
    l.set(xticks=range(1,6),title='45 checks against independence',xlabel='Separation in readings',ylabel='Pair error (percentage points)',ylim=(-.16,.16))
    l.legend(fontsize=8,ncol=3)
    x=np.linspace(0,1,201)
    r.plot(x,100*target(2*x-1),color=blue,label='Predicted triple product')
    for j,v in enumerate(rows[:3]):
        r.errorbar(v['p'],100*v['product'],yerr=100/np.sqrt(v['N']),fmt='o',color=orange,
                   label='Simulation ± 1 standard error' if j==0 else None)
    r.axhline(0,ls=':',color=gray)
    r.set(title='Second and third cuts at one half',xlabel='First gain fraction',ylabel='Mean signed product × 100',ylim=(-.82,1.04))
    r.legend(fontsize=8,loc='upper right')
    finish(fig,name)
if __name__=='__main__':run()
