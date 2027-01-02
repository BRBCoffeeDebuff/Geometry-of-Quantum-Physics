"""Least joint purity with one measured purity and one local energy bound."""
import numpy as np
from scipy.optimize import minimize
from common import figure, save, finish, blue, orange, green, gray
name='quietspace'
rng=np.random.default_rng(88309)


def spectrum(d,p):
    a=(1+np.sqrt(max(0,(d-1)*(d*p-1))))/d
    return np.r_[a,np.full(d-1,(1-a)/(d-1))]


def fill(weights,E,h):
    # Rowwise threshold, with one common multiplier for the energy constraint.
    cut=np.cumsum(h)
    m=len(h)
    def solve(t):
        offset=np.min((weights[:,None]+t*cut)/np.arange(1,m+1),axis=1)
        return np.maximum(offset[:,None]-t*h,0)
    if E>=np.mean(h):
        mat=solve(0.)
    else:
        lo,hi=0.,1/min(h[h>0])
        for _ in range(60):
            q=(lo+hi)/2
            if np.sum(solve(q)*h)>E:
                lo=q
            else:
                hi=q
        mat=solve(hi)
    assert max(abs(mat.sum(axis=1)-weights))<1e-10 and np.sum(mat*h)<=E+1e-10
    return np.sum(mat**2),mat


def prior(d,p,m,q):
    A,B=1-1/d,1-1/m
    u,v=np.sqrt(max(0,1-(1-p)/A)),np.sqrt(max(0,1-(1-q)/B))
    if u+v>=1:
        return p+q-1+2*A*B*(1-u)*(1-v)
    return p/m+q/d-1/(d*m)


def qp(weights,E,h):
    # No threshold or assumption on the number of active levels in the optimization.
    d,m=len(weights),len(h)
    rows=np.kron(np.eye(d),np.ones((1,m)))
    energy=np.tile(h,d)
    x=np.zeros((d,m))
    x[:,0]=weights
    cons=[dict(type="eq",fun=lambda z:rows@z-weights,jac=lambda z:rows),
          dict(type="ineq",fun=lambda z:E-energy@z,jac=lambda z:-energy)]
    sol=minimize(lambda z:z@z,x.ravel(),jac=lambda z:2*z,method='SLSQP',
                 bounds=[(0,1)]*x.size,constraints=cons,options=dict(ftol=1e-12,maxiter=300))
    assert sol.success and np.max(abs(rows@sol.x-weights))<1e-8
    assert energy@sol.x<=E+1e-8 and sol.x.min()>-1e-8
    return sol.fun


def evaluate(d,p,E,h):
    m=len(h)
    weights=spectrum(d,p)
    pstar,R=fill(weights,E,h)
    q,_=fill(np.ones(1),E,h)
    previous=prior(d,p,m,q)
    dimfree=p*fill(np.ones(1),E/np.sqrt(p),h)[0]
    assert min(pstar-previous,p*q-pstar,pstar-dimfree)>-1e-9
    if m==2:
        assert abs(pstar-previous)<1e-9
    return dict(visible_dim=d,p=p,budget=E,levels=' '.join(map(str,h)),
                min_hidden=q,separate=previous,sharp=pstar,
                product=p*q,dimension_free=dimfree,improvement=pstar-previous),R


cases,checks,scan=[],[],[]
for h in map(np.array,[[0,1],[0,1,1],[0,1,4],[0,0,1,3],[0,1,2,5],[0,0,0]]):
    for d in [2,3,5]:
        for p in [1/d,(1+1/d)/2,.82,1.]:
            for E in [0.,.05,.2,.5,1.,3.]:
                row,T=evaluate(d,p,E,h)
                cases.append(row)
                # Check the tight two-marginal bound independently on the resulting table.
                assert prior(d,p,len(h),np.sum(T.sum(axis=0)**2))<=row['sharp']+1e-9
save(name+'-data',cases)
controls=[]
for p,E,h in [(.55,.20,[0,1,4]),(.90,.05,[0,1,4]),(1.,0.,[0,0]),(.55,0.,[0,1,4])]:
    h=np.array(h)
    res,T=evaluate(3,p,E,h)
    active=T.ravel()
    # Give each occupied cell a different amount label in a complete return experiment.
    pair=np.outer(active,active)
    diff=pair.sum()-np.trace(pair)
    assert abs(diff+res['sharp']-1)<1e-10
    assert abs(np.sum(T.sum(axis=1)**2)-p)<1e-10
    controls.append(dict(p=p,levels=res['levels'],E=E,full_purity=res['sharp'],
                         exact_repeat_spread=diff,naive_spread_limit=1-p))
save(name+'-labels',controls)
for i in range(240):
    d,m=2+i%4,2+(i//4)%4
    h=np.r_[0,np.sort(.1+4*rng.random(m-1))]
    if i%7==0 and m>=3:
        h[1]=0
    budget=rng.uniform(.01,.99)*np.mean(h)
    w=rng.dirichlet(np.ones(d))
    p=w@w
    claim,_=evaluate(d,p,budget,h)
    # Separate QP on a different spectrum at the same visible purity, and on the tight case.
    w0=spectrum(d,p)
    gap=qp(w,budget,h)-claim['sharp']
    err=abs(qp(w0,budget,h)-claim['sharp'])
    assert err<1e-7 and gap>=-1e-7
    C=rng.normal(size=(d*m,1+i%9))+1j*rng.normal(size=(d*m,1+i%9))
    rho=C@C.conj().T/np.linalg.norm(C)**2
    rV=np.trace(rho.reshape(d,m,d,m),axis1=1,axis2=3)
    pV=np.linalg.norm(rV)**2
    spent=np.trace(rho@np.kron(np.eye(d),np.diag(h))).real
    predicted=evaluate(d,pV,spent,h)[0]['sharp']
    margin=np.linalg.norm(rho)**2-predicted
    assert margin>=-1e-9
    checks.append(dict(test=i,d=d,m=m,qp_error=err,other_spectrum_slack=gap,
                       state_purity=np.linalg.norm(rho)**2,min_purity=predicted,state_slack=margin))
save(name+'-trials',checks)
h=np.array([0,1,4])
for E in np.linspace(0,1.7,171):
    scan.append(evaluate(3,.55,E,h)[0])
save(name+'-scan',scan)
ex,T=evaluate(3,.55,.2,h)
print(ex,T)
print('largest improvement in sweep',max(scan,key=lambda r:r['improvement']))
print('QP',max(v['qp_error'] for v in checks))
print('bounded calibration',evaluate(3,.90,.05,h)[0])
print('general gap',(.9**.5-.05)**2)
fig,(a,b)=figure(name,'How much information could the unseen levels carry?',(10.6,4.05))
for field,label,col,lin in [('product','Independent systems',gray,'--'),
                            ('sharp','Sharp lower limit',blue,'-'),
                            ('separate','Use two purities only',orange,':')]:
    a.plot([r['budget'] for r in scan],[r[field] for r in scan],color=col,ls=lin,lw=2,label=label)
a.axvline(.2,lw=1,color=gray,alpha=.6)
a.set(xlabel='Hidden mean energy limit in gap units',ylabel='Full purity',ylim=(.15,.58))
a.legend(fontsize=9)
b.imshow(T,cmap='Blues',vmin=0,vmax=.59,aspect='auto')
b.set(xticks=[0,1,2],xticklabels=['0','1','4'],yticks=[0,1,2],yticklabels=['First','Second','Third'],
      ylabel='Visible mode',xlabel='Hidden energy in gap units',title='A state at the limit, energy budget 0.20')
for (i,j),val in np.ndenumerate(T):
    b.text(j,i,f'{val:.4f}',ha='center',va='center',color='white' if val>.34 else '#16394f')
finish(fig,name)
