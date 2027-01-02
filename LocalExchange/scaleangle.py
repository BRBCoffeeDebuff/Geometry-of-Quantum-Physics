"""Stability of a common vector and the difference between readout and effect variance."""
from common import np,save,figure,finish,blue,orange,green,gray
name='scaleangle'
rng=np.random.default_rng(72016)
def crossbound(s,E):
    if s < -E*E-1.e-12:
        raise ValueError('incompatible covariance')
    return E+np.sqrt(s) if s>=E*E else np.sqrt(max(0.,2*(s+E*E)))
def design(e):
    # Multiplication algebra represented on a real square-root density vector.
    p=np.array([1-e,e,e,1-e])/2
    a=np.array([1,1,-1,-1])*np.sqrt(p)
    b=np.array([1,-1,1,-1])*np.sqrt(p)
    c=a@b
    w=(a+b)/np.linalg.norm(a+b)
    x=(a@w)*a
    y=(b@w)*b
    E=np.linalg.norm(w-x)
    M=np.outer(a,a)+np.outer(b,b)
    eig=np.linalg.eigvalsh(M)[-1]
    assert abs(eig-1-c)<1.e-10 and abs(E*E-e)<1.e-10
    assert abs(np.linalg.norm(x-y)/2-np.sqrt(e*(1-e)))<1.e-10
    z=rng.normal(size=(3000,4))
    z/=np.linalg.norm(z,axis=1)[:,None]
    least=np.min(1.-((z@a)**2+(z@b)**2)/2)
    assert least>=e-1.e-12
    return dict(mismatch=e,corr=c,projector_sum=eig,error=E,minimum_sq=least,
            cross=x@y,max_cross=crossbound(x@y,E),
            noisy_corr=.64*c,measured_angle_wrong=E/np.sqrt(1-.64*c)*np.sqrt(2))
rows=[design(e) for e in [0.,.001,.01,.1,.3,.5]]
assert rows[3]['measured_angle_wrong']<.7
save(name+'-data',rows)
# For covariance alone, show saturation of both branches using orthogonal sum/difference.
E=.2
scan=[]
for s in np.linspace(-E**2,.5,271):
    d=np.sqrt(max(0.,(E**2-s)/2))
    m=np.sqrt(max(0.,s+d*d))
    u=np.array([m,d])
    v=np.array([m,-d])
    w=np.array([m+np.sqrt(max(0.,E*E-d*d)),0.])
    bound=crossbound(s,E)
    assert abs(u@v-s)<1.e-10 and abs(np.linalg.norm(w-u)-E)<1.e-10
    assert abs(np.linalg.norm(w-v)-E)<1.e-10 and abs(np.linalg.norm(w)-bound)<1.e-10
    scan.append(dict(cov=s,E=E,d2=d*d,true=np.linalg.norm(w),upper=bound))
save(name+'-scan',scan)
# Two independent pairs inside the laboratories. The first observed pair has
# small correlation although a second pair has correlation close to one.
def prob(e):
    return np.array([[1-e,e],[e,1-e]])/2
P=np.kron(prob(.3),prob(.001))
sv=np.linalg.svd(4*P,compute_uv=False)
assert abs(sv[1]-.998)<1.e-10
save(name+'-hidden',[dict(observed=.4,actual=sv[1],minimum_joint=P.min())])
trials=[]
for N in [1000,20000]:
    for e in [.01,.1,.3]:
        A=rng.choice([-1.,1.],size=N)
        B=A*np.where(rng.random(N)<e,-1.,1.)
        for flip in [0.,.1]:
            s=A*np.where(rng.random(N)<flip,-1.,1.)
            t=B*np.where(rng.random(N)<flip,-1.,1.)
            out=(s!=t).mean()
            target=(1.-(1.-2.*e)*(1.-2.*flip)**2)/2
            se=np.sqrt(target*(1.-target)/N)
            assert abs(out-target)<5*se+2./N
            risk=-2*N*.015**2
            if N==20000 and e==.1 and flip==0.:
                assert risk<np.log(.001) and out>.075
            trials.append(dict(n=N,e=e,flip=flip,predicted=target,observed=out,corr_hat=1-2*out,se=se,
                     primary_log_risk=risk if e==.1 and N==20000 and flip==0. else 'NA'))
save(name+'-trials',trials)
fig,(ax,bx)=figure(name,'What finite local calibration can exclude',(11.,4.1))
e=np.geomspace(.0001,.5,101)
ax.loglog(e,1./np.sqrt(e),color=blue)
ax.scatter([.1],[np.sqrt(10.)],color=orange)
ax.set(title='Near agreement weakens the angle test',xlabel='Mismatch of two sharp fair bits',
       ylabel='Largest fluctuation per unit of error')
bx.plot([z['cov'] for z in scan],[z['upper'] for z in scan],color=green)
bx.axvline(.04,color=gray,ls='--')
bx.set(title='An alternative using only covariance',xlabel='Cross covariance',
       ylabel='Largest compatible fluctuation at error 0.2')
finish(fig,name)
