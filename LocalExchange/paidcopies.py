"""65R. Supply the energy of each bit and retain only one bit and a reference."""
from common import np,figure,save,finish,blue,orange,green,gray
from scipy.optimize import minimize
rng=np.random.default_rng(65018)
pi=np.pi


def outer(a):
    v=a.ravel()
    return v[:,None]*v.conj()


def states(d):
    x=np.arange(1,d+1)
    f=np.sqrt(2/(d+1))*np.sin(pi*x/(d+1))
    p=outer(f[:,None]*np.ones((1,2))/np.sqrt(2))
    energy=(x[:,None]+1+np.arange(2)).ravel()
    alt=np.zeros((d,2))
    alt[0,1]=alt[1,0]=np.sqrt(.5)
    e=outer(alt)
    return {'paired':e,'dephased':np.diag(np.diag(e)),
            'product':p,'common origin lost':p*(energy[:,None]==energy[None,:])}


def write(rho,phase):
    # Keep a purification index, path, uninvolved bit, spent supply,
    # available bit, and reference. Unit gaps throughout.
    d=len(rho)//2
    r,u=np.linalg.eigh(rho)
    assert r.min()>-1.e-10 and abs(r.sum()-1)<1.e-10
    pur=(u*np.sqrt(r.clip(min=0))).reshape(d,2,-1)
    base=np.sqrt(np.array([[.625,.175],[.175,.025]]))
    M=np.array([base,base[::-1,::-1]],complex)
    M[:,1,1]*=np.exp(1j*phase)
    a=np.zeros((2,2*d,2,d+2,2,2),complex)
    for k,f,y,x in np.ndindex((d,2,2,2)):
        supply=k+2
        last=supply-x-y
        assert 0<=last<d+2 and last+y+x+f==supply+f
        a[:,:,y,last,x,f]+=M[:,x,y,None]*pur[k,f,:][None,:]
    assert abs((abs(a.reshape(2,-1))**2).sum(axis=1)-1).max()<1.e-10
    path=np.einsum('piylxf,qiylxf->xypq',a,a.conj())
    assert abs(path-np.einsum('pxy,qxy->xypq',M,M.conj())).max()<1.e-10
    return a


def sectors(a,supply=False):
    if supply:
        d=a.shape[3]
        h=a.transpose(0,1,2,5,4,3).reshape(2,-1,2*d)
        en=(np.arange(2)[:,None]+np.arange(d)).ravel()
    else:
        h=a.reshape(2,-1,4)
        en=np.array([0,1,1,2])
    C=h[0].conj().T@h[1]
    allowed=en[:,None]==en[None,:]
    V=np.zeros_like(C)
    val=0.
    for level in np.unique(en):
        loc=np.flatnonzero(en==level)
        at=np.ix_(loc,loc)
        w,z,v=np.linalg.svd(C[at])
        val+=z.sum()
        V[at]=v.conj().T@w.conj().T
    assert abs(V*(~allowed)).max()<1.e-12
    assert abs(V@V.conj().T-np.eye(len(V))).max()<1.e-10
    assert abs((C@V).trace().real-val)<1.e-10
    return val,V,h


def project(h,V):
    # Apply the transpose of V on the available degrees, only on path minus.
    x,y=h
    out=[]
    for t in (1.,1j,-1.,-1j):
        b=np.array([x,t*(y@V)])/np.sqrt(2)
        mix=np.array([[1,t],[1,-t]]).conj()/np.sqrt(2)
        out.append((abs(np.einsum('ij,jmn->imn',mix,b))**2).sum(axis=(1,2)))
    out=np.array(out)/4
    assert abs(out.sum()-1)<1.e-10
    return out


def expected(rho,theta):
    g=np.diag(rho,k=1)[1::2].sum()
    return .3+np.sqrt(.09+.28*abs(g)**2*np.cos(theta/2)**2),abs(g)


def search(h):
    def f(params):
        x,y=params
        V=np.eye(4,dtype=complex)
        V[1:3,1:3]=[[np.cos(x),-np.sin(x)*np.exp(1j*y)],
                    [np.sin(x)*np.exp(-1j*y),np.cos(x)]]
        return -(h[0].conj().T@h[1]@V).trace().real
    return max(-minimize(f,[.4,t],tol=1.e-10).fun for t in (0.,pi/2))


sep=.3+np.sqrt(.09+.28/16)
_,fixed,_=sectors(write(states(2)['paired'],0))
data=[]
trials=[]
for d in [2,3,4,8,16,32]:
    for case,rho in states(d).items():
        for t in [0.,pi/2,pi]:
            a=write(rho,t)
            opt,V,h=sectors(a)
            val,g=expected(rho,t)
            maxsep=.3+np.sqrt(.09+.07*(np.cos(pi/(d+1))*np.cos(t/2))**2)
            assert abs(val-opt)<1.e-8
            if case in ['product','common origin lost']:
                assert abs(opt-maxsep)<1.e-8
            p=project(h,fixed)
            direct=p.sum(axis=0)@[1.,-1.]
            assert abs(project(h,V).sum(axis=0)@[1.,-1.]-opt)<1.e-8
            allowed=sectors(a,True)[0] if d<=4 else ''
            if allowed!='':
                # The first trial assumed the uncharged one-bit result.
                # Instead the leftover supply distinguishes some lost bit values.
                p0=np.diag(rho).reshape(-1,2).sum(axis=1).real
                h0,h1=np.r_[0.,p0],np.r_[p0,0.]
                predicted=np.sqrt(.09*(h0+h1)**2+.07*abs(h0+np.exp(1j*t)*h1)**2).sum()
                assert abs(allowed-predicted)<1.e-8
            found=search(h) if d<=4 else ''
            if found!='':
                assert abs(found-opt)<1.e-8
            data.append(dict(levels=d,case=case,phase=t,shared=g,formula=val,
                             optimum=opt,search=found,source_instead=allowed,fixed=direct,
                             separable_max=maxsep))
            if t==0. and (d==2 or (d==16 and case=='common origin lost')):
                counts=rng.multinomial(100000,p.ravel()).reshape(4,2)
                score=counts.sum(axis=0)@[1.,-1.]/100000
                trials.append(dict(levels=d,case=case,predicted=direct,sample=score,
                                   reject_two_level=int(score>sep+.035)))
save('paidcopies-data',data)
save('paidcopies-trials',trials)
checks=[]
for j in range(150):
    d=int(rng.integers(2,7))
    def random(n):
        z=rng.normal(size=n)+1j*rng.normal(size=n)
        return z/np.linalg.norm(z)
    rho=sum(w*outer(np.kron(random(d),random(2))) for w in rng.dirichlet(np.ones(5)))
    t=rng.uniform(0,pi)
    a=write(rho,t)
    opt,V,h=sectors(a)
    val,g=expected(rho,t)
    assert abs(val-opt)<1.e-8 and g<.5*np.cos(pi/(d+1))+1.e-10
    checks.append(dict(case=j,levels=d,phase=t,shared=g,maximum=opt,error=abs(opt-val)))
save('paidcopies-check',checks)
fig,(a,b)=figure('paidcopies','The same local energy readings can conceal a different joint preparation')
for case,label,col in [('paired','Paired',blue),('common origin lost','Separable',green),('dephased','Dephased',orange)]:
    y=[r for r in data if r['case']==case and r['levels']==2 and r['phase']==0.][0]
    a.bar(label,y['fixed'],color=col)
    a.text(label,y['fixed']+.012,f"{y['fixed']:.4f}",ha='center')
a.set(ylabel='Contrast with the same recovery',ylim=(0,.81))
d=np.arange(2,33)
b.plot(d,.3+np.sqrt(.09+.07*np.cos(pi/(d+1))**2),c=green,lw=2,label='Best separable supply')
b.axhline(.7,c=blue,ls='--',label='Two-level entangled pair')
b.set(ylim=(.6,.73),xlabel='Initially occupied supply levels',ylabel='Optimized contrast')
b.legend(fontsize=8,loc='lower right')
finish(fig,'paidcopies')
