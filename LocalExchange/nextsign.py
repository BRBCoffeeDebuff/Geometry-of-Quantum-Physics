"""65H. Compare adjacent pulse signs by writing and reading a two-level memory."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import minimize
from itertools import product
rng=np.random.default_rng(65008)
pi=np.pi


def device(x,y):
    # Keep coherence between the two signal columns for a given previous level.
    w=np.zeros((2,2,2,2,2))
    for j,k in product(range(2),repeat=2):
        angle=(x,y)[j] if j!=k else 0.
        pointer=np.array([1,(-1)**k])/np.sqrt(2)
        w[j,:,k,j,k]=np.cos(angle)*pointer
        if j!=k:
            w[k,:,j,j,k]=np.sin(angle)*pointer
    u=w.reshape(8,4)
    assert np.max(abs(u.T@u-np.eye(4)))<1.e-12
    assert all(b+h==j+k for b,r,h,j,k in zip(*np.nonzero(w)))
    return w.reshape(4,2,2,2)


def traverse(angles,shifts=None,seal=False,joint=False):
    if shifts is None:
        shifts=np.zeros(len(angles))
    # A full conditional path distribution or a recursion by latest source sign.
    z={():np.diag([1.,0.])}
    scores=[]
    for step,(xy,phase) in enumerate(zip(angles,shifts)):
        u=device(*xy)
        after={}
        score=0.
        for key,rho in z.items():
            for s in (1,-1):
                m=(u[:,:,0,:]+s*np.exp(1j*phase)*u[:,:,1,:])/np.sqrt(2)
                branches=m@rho@m.conj().swapaxes(-1,-2)/2
                for i,mat in enumerate(branches):
                    y=1-2*(i%2)
                    if step:
                        score+=s*key[-1]*y*mat.trace().real
                    out=key+(i//2,y,s) if joint else (s,)
                    if seal:
                        mat=np.diag(np.diag(mat))
                    after[out]=after.get(out,0)+mat
        z=after
        assert abs(sum(z.values()).trace()-1)<1.e-10
        if step:
            scores.append(score)
    return np.array(scores),z


def delayed(n):
    # Project the n incident amplitudes on total, then on a full sign basis.
    signs=np.array(list(product([1,-1],repeat=n)))
    bands=np.array(list(product([0,1],repeat=n)))
    w=(-1.)**((signs<0).astype(int)@bands.T)/np.sqrt(len(signs))
    probs=np.zeros((len(signs),len(signs)))
    for k in range(n+1):
        u=w[:,bands.sum(axis=1)==k]
        probs+=(u@u.T)**2
    assert np.max(abs(probs.sum(axis=1)-1))<1.e-10
    keys=signs[:,1:]*signs[:,:-1]
    val=(keys[:,None,:]*keys[None,:,:]).mean(axis=2)
    return np.array([(probs*(val==v)).sum()/len(signs) for v in np.unique(val)]),np.unique(val)


def distribution(z):
    out=np.zeros(3)
    for k,rho in z.items():
        ans=np.array(k[1::3])[1:]
        s=np.array(k[2::3])
        total=ans@(s[1:]*s[:-1])
        out[1+total//2]+=rho.trace().real
    return out


def same(t):
    return np.column_stack([t,t])


opt=np.arccos(4/(np.sqrt(33)+1))
rep=np.arcsin(np.sqrt(2/3))
settings=[pi/2,opt,pi/4]
exact=(np.sin(2*opt)+np.sin(opt))/4
trials=[]
paths=[]
for name in ['planned','greedy','seal','shift','collective']:
    if name=='collective':
        probs,vals=delayed(3)
        assert abs(probs@vals-.5)<1.e-10
    else:
        angles=same(settings if name!='greedy' else [pi/2,pi/4,pi/4])
        shifts=[0,pi/2,0] if name=='shift' else None
        v,z=traverse(angles,shifts,name=='seal',True)
        probs=distribution(z)
        vals=np.array([-1.,0.,1.])
        assert abs(probs@vals-v.mean())<1.e-10
        if name=='planned':
            assert abs(v.mean()-exact)<1.e-10
            for key,rho in z.items():
                paths.append(dict(b1=key[0],b2=key[3],b3=key[6],s1=key[2],s2=key[5],
                                  s3=key[8],y2=key[4],y3=key[7],y1=key[1],
                                  p0=rho[0,0].real,p1=rho[1,1].real))
    n=100000
    draws=rng.multinomial(n,probs)
    obs=draws@vals/n
    trials.append(dict(test=name,expected=probs@vals,measured=obs,both_wrong=draws[0],
                       one_right=draws[1],both_right=draws[2],limit=exact,reject=int(obs>exact+.03)))
assert [r['reject'] for r in trials]==[0,0,0,0,1]
save('nextsign-paths',paths)
save('nextsign-trials',trials)
solves=[]
for n in (2,3,4,6):
    fun=lambda z:-traverse(z.reshape(-1,2))[0].sum()
    res=minimize(fun,rng.uniform(.3,1.2,n*2),method='L-BFGS-B',bounds=[(0,pi/2)]*(2*n),
                 options=dict(gtol=1.e-8,ftol=1.e-13))
    if n<=3:
        assert abs(-res.fun-(.5 if n==2 else 2*exact))<1.e-7
    solves.append(dict(slots=n,optimized_mean=-res.fun/(n-1),success=int(res.success),
                       angles='/'.join(f'{x:.7f}' for x in res.x)))
save('nextsign-search',solves)
rows=[]
for n in [2,3,4,5,6,10,16,32,64,128,256]:
    for case,init,theta in [('stationary',rep,rep),('load',pi/2,rep),('greedy',pi/2,pi/4)]:
        w=same([init]+[theta]*(n-1))
        scores,_=traverse(w)
        prediction=np.sin(w[:-1,0])*np.sin(2*w[1:,0])/2
        assert np.max(abs(scores-prediction))<1.e-9
        rows.append(dict(slots=n,case=case,mean=scores.mean(),first=scores[0],last=scores[-1],
                         error=np.max(abs(scores-prediction))))
save('nextsign-data',rows)
fig,(a,b)=figure('nextsign','Comparing each pulse with the one before it')
xx=np.linspace(0,pi/2,201)
a.plot(np.degrees(xx),np.sin(2*xx)/2,color=blue,label='First comparison')
a.plot(np.degrees(xx),np.sin(xx)/2,color=orange,label='Second comparison')
a.plot(np.degrees(xx),(np.sin(2*xx)+np.sin(xx))/4,color=green,label='Mean')
a.scatter(np.degrees(opt),exact,color=green,zorder=3)
a.set(xlabel='Middle exchange angle in degrees',ylabel='Contrast',xticks=[0,15,30,45,60,75,90])
a.legend(fontsize=8,loc='upper left',ncol=2)
a.set_ylim(-.02,.66)
for case,label,c in [('load','Planned steady angle',green),('greedy','Immediate angle',orange)]:
    r=[x for x in rows if x['case']==case]
    b.plot([x['slots'] for x in r],[x['mean'] for x in r],'.-',color=c,label=label)
b.axhline(.5,ls='--',color=blue,label='Store all pulses')
b.axhline(exact,ls=':',color=gray,label='Three-pulse mean limit')
b.set(xscale='log',xlabel='Number of pulses',ylabel='Mean contrast',ylim=(.23,.52))
b.legend(fontsize=8,loc='lower left')
finish(fig,'nextsign')
