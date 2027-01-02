"""Detector moments. Solve the limiting two-state system in real amplitudes and phase."""
from common import np,save,figure,finish,blue,green,gray,orange
from sharingpair import pulse,simplex,coeff
from scipy.integrate import simpson
from itertools import combinations
name='metervariance'
def reduced(z,L,steps):
    # Bloch vector of the top instantaneous eigenstate for (y^4 sigma_x+z sigma_z)/2.
    X,Y,Z=L**4/np.hypot(L**4,z),np.zeros_like(z),z/np.hypot(L**4,z)
    dy=-L/steps
    for y in L+(np.arange(steps)+.5)*dy:
        a=y**4
        f=np.hypot(a,z)
        c=np.cos(dy*f)
        s=np.sin(dy*f)
        x=a/f
        w=z/f
        v=(1-c)*(x*X+w*Z)
        X,Y,Z=c*X-s*w*Y+v*x,c*Y+s*(w*X-x*Z),c*Z+s*x*Y+v*w
    assert max(abs(X*X+Y*Y+Z*Z-1))<1e-9
    return (1-Z)/2
quad=[]
for L,h,dz in [(5,.002,.05),(6,.002,.05),(8,.002,.05),(8,.001,.025),(8,.0005,.025)]:
    # Split the high frequency evolution adequately at the finest step.
    z=np.linspace(0,64,int(64/dz)+1)
    q=reduced(z,L,round(L/h))
    for end in (4,8,16,32,64):
        use=z<=end
        J=simpson((q*(1-q))[use],x=z[use])
        quad.append(dict(L=L,step=h,mesh=dz,end=end,integral=J,tailpoint=q[use][-1],
                         half=q[0],at1=q[round(1/dz)]))
save(name+'-profile',quad)
J=quad[-1]['integral']
profile=q.copy()
print('integral',quad[-5:],flush=True)
data,detail,ratios,precision=[],[],[],[]
for raw,T,broken in [([.6,.3,.1],t,False) for t in (128,512,2048)]+[
                           ([.5,.25,.15,.1],512,False),([.6,.3,.1],512,True)]:
    p=np.array(raw)
    m=len(p)
    B=coeff(p,2)[1]
    eps=T**(-.8)
    a=2*B*J*eps
    pred=a*(1-p@p)
    base=dict(m=m,T=T,broken=int(broken))
    # A bounded-score design, separate from quadrature.
    tol=pred/4
    count=int(np.ceil(np.log(2/.05)/(2*(tol/2)**2)))
    precision.append(dict(**base,target=pred,error=tol,bias=tol/2,trials=count))
    for rep in (0,1):
        seed=84130+rep
        X=simplex(m,13,seed)
        q=pulse(X,p,T,2,1.25,broken)
        # Hidden labels below serve only as a numerical control variate.
        ideal=np.eye(m)[(X/p).argmin(axis=1)]
        assert max(abs(q.sum(axis=1)-1))<1e-9
        for N in (2048,4096,8192):
            row=dict(**base,seed=seed,N=N)
            r=q[:N,1:]
            S=r.sum(axis=1)**2-(r*r).sum(axis=1)
            bias=r.mean(axis=0)-p
            diff=(r-ideal[:N]).mean(axis=0)
            C=r.T@r/N-np.outer(r.mean(axis=0),r.mean(axis=0))
            H=np.diag(p)-np.outer(p,p)
            # 1 minus true relative variance for the contrast, then divide by a.
            for j,v in enumerate([np.arange(m),(-1.)**np.arange(m),np.eye(m)[0]]):
                h=v@H@v
                ratios.append(dict(**row,contrast=j,hard=h,measured=v@C@v,leading=(1-a)*h,
                            loss_over_prediction=(1-v@C@v/h)/a))
            for i,j in combinations(range(m),2):
                detail.append(dict(**row,pair=10*(i+1)+j+1,
                                   product=np.mean(r[:,i]*r[:,j]),target=a*p[i]*p[j]))
            data.append(dict(**row,score=S.mean(),target=pred,ratio=S.mean()/pred,
                             mean0=q[:N,0].mean(),bias=max(abs(bias)),adjusted=max(abs(diff)),
                             first=bias[0],cv1=diff[0],score_sd=S.std(),mean_abs_error=np.mean(abs(r-ideal[:N]).sum(axis=1))))
    print(data[-1],flush=True)
save(name+'-data',data)
save(name+'-pairs',detail)
save(name+'-contrasts',ratios)
save(name+'-trials',precision)
fig,(a,b)=figure(name,'The average can conceal partial transfers',(10.5,4.05))
use=[z for z in data if z['m']==3 and z['broken']==0 and z['N']==8192]
t=np.array([128,512,2048])
for seed,marker in [(84130,'o'),(84131,'x')]:
    rows=[r for r in use if r['seed']==seed]
    for k,c,title in [('score',blue,'Sharing score'),('bias',orange,'Largest mean error')]:
        a.loglog(t,[w[k] for w in rows],marker,color=c,label=title if seed==84130 else None)
a.loglog(t,[w['target'] for w in rows],'--',color=gray,label='Leading score')
a.set_xticks(t,[str(x) for x in t])
a.set(title='60 / 30 / 10, two scrambles',xlabel='Sweep duration',ylabel='Dimensionless fraction')
a.legend(fontsize=9)
q=profile
sel=z<=4
b.plot(z[sel],q[sel],color=blue,lw=2,label='Away from first')
b.plot(z[sel],-q[sel],color=orange,lw=2,label='Loss from first')
b.fill_between(z[sel],0,(q*(1-q))[sel],color=green,alpha=.27,label='Product')
b.axhline(0,color=gray,lw=.6)
b.set(title='One limiting two-port profile',xlabel='Scaled positive spacing',ylabel='Change or product')
b.legend(fontsize=9)
finish(fig,name)
