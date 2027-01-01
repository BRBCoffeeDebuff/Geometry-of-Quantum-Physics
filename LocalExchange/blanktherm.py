"""Thermal calibration of a local amount with an unrestricted other store."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.linalg import expm
from scipy.stats import beta

name='blanktherm'
rng=np.random.default_rng(75023)
energies=np.arange(4)*.25
pi=np.pi
step=2.
hot=np.arange(3)*step
eye=np.eye(2)
mix=eye/2
basis=np.eye(4,dtype=complex)
hidden=np.array([1.,1j])/np.sqrt(2)
tau=.8*np.outer(hidden,hidden.conj())+.1*eye
weight=(np.exp(-1.)-np.exp(-1.5))/(np.exp(-.5)-np.exp(-1.5))
def state(vectors):
    v=sum(np.sqrt(p)*np.outer(basis[j],k) for j,k,p in vectors)
    assert abs(np.linalg.norm(v)-1.)<1.e-9
    return v


fixed=state([(2,eye[0],1.)])
split=state([(1,eye[0],.5),(3,eye[1],.5)])
same2=state([(1,eye[0],weight),(3,eye[1],1-weight)])
hiddenloss=state([(2,eye[0],.5),(3,eye[1],.5)])
coherent=state([(2,hidden,1.)])
coherentsplit=state([(1,hidden,.5),(3,hidden.conj(),.5)])
def thermal(b):
    w=np.exp(-b*energies)
    return np.diag(w/w.sum())


def curve(v,other,times):
    # One pure fully identified input and a 4x2 marked sector.
    n=9
    a=np.eye(n)[:,0]
    y=np.r_[0,v.ravel()]
    G=1j*(np.outer(y,a)-np.outer(a,y.conj()))
    U=expm(-1j*pi/2*G)
    back=expm(1j*pi/2*G)
    actual=(U@a)[1:].reshape(4,2)
    weights=np.sum(abs(actual)**2,axis=1)
    assert np.linalg.norm(actual-v)<1.e-10
    z=[]
    err=0.
    coeff=np.array([np.vdot(row,other@row).real for row in v])
    for b in times:
        rho=np.zeros((9,9),complex)
        rho[1:,1:]=np.kron(thermal(b),other)
        observed=(back@rho@back.conj().T)[0,0].real
        blank=thermal(b)[0,0]
        err=max(err,abs(observed/blank-coeff@np.exp(-b*energies)))
        z.append([observed,blank])
    z=np.array(z)
    A=z[:,0]/z[:,1]
    alpha=A[1]/A[0]
    candidate=-np.log(alpha)/step
    C=A[0]*A[2]/A[1]**2
    assert C>=1.-1.e-10 and err<1.e-9
    d=.10
    threshold=(1-np.exp(-step*d))**2
    tilt=min(1.,max(0.,C-1)/threshold)
    eigen=np.linalg.eigvalsh(other)
    kappa=np.inf if eigen[0]<=0 else np.exp(times[0]*energies[-1])*eigen[1]/eigen[0]
    bound=1. if not np.isfinite(kappa) else kappa*tilt/(1+(kappa-1)*tilt)
    wrong=weights[abs(energies-candidate)>=d].sum()
    assert wrong<=bound+1.e-8
    return z,dict(A0=A[0],A1=A[1],A2=A[2],curvature=C,apparent=candidate,
               mean=weights@energies,true_wrong=wrong,tilted_bound=tilt,
               forward_bound=bound,error=err)


out=[]
tables={}
for label,v,other in [('fixed',fixed,mix),('split',split,mix),('two temperatures',same2,mix),
                      ('fixed coherent',coherent,tau),('split coherent',coherentsplit,tau),
                      ('no support',hiddenloss,np.diag([1.,0.])),
                      ('calibrated split',split,np.diag([.85,.15]))]:
    for t in [hot,hot+.6]:
        z,f=curve(v,other,t)
        if t[0]==0:
            tables[label]=z
        out.append(dict(law=label,b0=t[0],**f))
save(name+'-data',out)
assert np.linalg.norm(tables['two temperatures'][:2]-tables['fixed'][:2])<1.e-10
assert np.linalg.norm(tables['two temperatures'][2]-tables['fixed'][2])>.001
assert np.linalg.norm(tables['no support']-tables['fixed'])<1.e-10
tail=[]
for p in np.logspace(-8,np.log10(.5),25):
    z,res=curve(hiddenloss,np.diag([1-p,p]),hot)
    tail.append(dict(rare=p,**res))
    if abs(p-1.e-8)<1.e-12:
        tables['rare']=z
save(name+'-tail',tail)
# A drifting blank calibration can make the entire split table apparently exponential.
observed=tables['split'].copy()
observed[:,1]*=tables['split'][:,0]/tables['fixed'][:,0]
assert observed.max()<1
tables['wrong blank']=observed
N=524288
err=.001/6
def bounds(x,n):
    low=beta.ppf(err,np.maximum(1,x),n+1-x)
    hi=beta.isf(err,x+1,np.maximum(1,n-x))
    return np.where(x==0,0.,low),np.where(x==n,1.,hi)


def interval(x,n):
    # Two-sided endpoints for an independent optional estimation family.
    a=.001/8
    lo=np.where(x==0,0.,beta.ppf(a,np.maximum(1,x),n+1-x))
    hi=np.where(x==n,1.,beta.isf(a,x+1,np.maximum(1,n-x)))
    return lo,hi


tests=[]
factors=np.array([[1,-1],[-1,1],[1,-1]])
for lab,adverse in [('fixed',1),('split',0),('split',-1),('two temperatures',0),
                    ('rare',0),('no support',0),('wrong blank',0),('split coherent',0)]:
    rates=tables[lab]*np.exp(.005*adverse*factors)
    draws=rng.binomial(N,rates,size=(20000,3,2))
    l,u=bounds(draws,N)
    lower=(l[:,0,0]*l[:,2,0]*l[:,1,1]**2)/(u[:,0,1]*u[:,2,1]*u[:,1,0]**2)
    ll,uu=interval(draws[:,[0,2],:],N)
    # Endpoints estimate the location only under an independently fixed-amount model.
    left=(np.log(ll[:,0,0]*ll[:,1,1]/(uu[:,0,1]*uu[:,1,0]))-.02)/(2*step)
    right=(np.log(uu[:,0,0]*uu[:,1,1]/(ll[:,0,1]*ll[:,1,0]))+.02)/(2*step)
    tests.append(dict(law=lab,adverse=adverse,n=N,cut=np.exp(.04),median_bound=np.median(lower),
                  reject=sum(lower>np.exp(.04)),repeats=len(lower),
                  median_l=np.median(left),median_r=np.median(right)))
save(name+'-trials',tests)
fig,(l,r)=figure(name,'Three thermal preparations can locate a common amount',(12,4.45))
for lab,col,ls in [('fixed',blue,'-'),('two temperatures',orange,'--'),('split',green,':')]:
    v=tables[lab]
    A=v[:,0]/v[:,1]
    l.plot(hot,-np.log(A/A[0]),marker='o',lw=2,color=col,ls=ls,label=lab.capitalize())
l.set(xticks=hot,xlabel='Inverse temperature of the local store',ylabel='Negative log relative weight',
      title='A mixture passes the first two checks')
l.legend(loc='upper left',fontsize=8)
p=np.array([z['rare'] for z in tail])
r.semilogx(p,[z['true_wrong'] for z in tail],color=orange,lw=2,label='Forward fraction outside tolerance')
r.semilogx(p,[z['tilted_bound'] for z in tail],color=blue,lw=2,label='Bound in thermal sample')
r.semilogx(p,[z['forward_bound'] for z in tail],color=green,ls='--',lw=2,label='Corrected bound on forward fraction')
r.set(xlabel='Rare partner probability on reverse runs',ylabel='Fraction',ylim=(-.05,1.4),
      title='Half the writes can become almost invisible')
r.legend(loc='upper left',fontsize=8)
finish(fig,name)
