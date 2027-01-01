"""Compare a physical rotation with a rotation after a hidden calibration."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import quad
from itertools import product

name='mixscales'
rng=np.random.default_rng(71014)
rows=[]
for n in [5,10]:
    small=np.diag(np.sqrt(np.arange(1,n)),1)
    a=np.kron(small,np.eye(n))
    b=np.kron(np.eye(n),small)
    vac=np.eye(n*n)[:,0]
    one=np.eye(n*n)[:,n]
    edge=np.eye(n*n)[:,-1]
    low=np.array([i*n+j for i,j in product(range(n),repeat=2) if i+j<=2])
    def bracket(x,y):
        return (x@y-y@x)/(2j)
    for v,w in [(1.,1.),(.05,.05),(.05,1.95),(1.95,.05)]:
        q1,q2=np.sqrt(v)*(a+a.T),np.sqrt(w)*(b+b.T)
        p1,p2=1j*np.sqrt(v)*(a.T-a),1j*np.sqrt(w)*(b.T-b)
        energy=v*a.T@a+w*b.T@b
        edge_error=np.linalg.norm(bracket(q1,p1)@edge-v*edge)
        assert edge_error>v
        for theta in [0.,np.pi/4,np.pi/2,.37]:
            c,s=np.cos(theta),np.sin(theta)
            cross=bracket(c*q1+s*q2,-s*p1+c*p2)
            theory=c*s*(w-v)
            err=np.linalg.norm(cross[:,low]-theory*np.eye(n*n)[:,low])
            # Evolve using oscillator operators without putting scale ratios in the coupling.
            u=expm(theta*(a.T@b-b.T@a))
            l,r=u.T@q1@u,u.T@p2@u
            real_cross=np.linalg.norm(bracket(l,r)[:,low])
            drift=one@(u.T@energy@u-energy)@one
            miss=np.linalg.norm((l-c*q1-s*q2)@vac)
            assert max(err,real_cross,abs(drift-(w-v)*s*s),
                       abs(miss-abs(np.sqrt(v)-np.sqrt(w))*s))<1e-10
            rows.append(dict(n=n,v=v,w=w,theta=theta,desired_cross=theory,
                             matrix_cross=np.real(vac@cross@vac),low_error=err,
                             rotated_cross=real_cross,rotated_energy_change=drift,
                             rotated_q_miss=miss,edge_error=edge_error))
save(name+'-data',rows)

def mean_score(flag):
    if flag in ['constant','shared']:
        return 0.
    if flag=='continuous':
        # Independent uniform variances on [0,2].
        m=quad(lambda v:np.exp(-v)/2,0,2)[0]
        return quad(lambda v:(np.exp(-v)-m)**2/2,0,2)[0]
    weights=[(.05,1.95),(1.95,.05)]
    if flag=='independent':
        weights+=[(.05,.05),(1.95,1.95)]
    # Independent direct normal integrations of the original and balanced cosines.
    def response(v):
        return quad(lambda x:np.cos(2*np.sqrt(v)*x)*np.exp(-x*x/2)/np.sqrt(2*np.pi),
                    -12,12,epsabs=1e-12)[0]
    value=np.mean([.5*(response(v)+response(w))-response((v+w)/2) for v,w in weights])
    theory=np.mean([.5*(np.exp(-v)-np.exp(-w))**2 for v,w in weights])
    assert abs(value-theory)<1e-10
    return value

flags=['constant','shared','independent','opposite','continuous']
trials=[]
for n in [3000,30000]:
    for flag in flags:
        v=rng.choice([.05,1.95],size=n)
        w=rng.choice([.05,1.95],size=n)
        if flag=='constant':
            v=w=np.ones(n)
        elif flag=='shared':
            w=v
        elif flag=='opposite':
            w=2-v
        elif flag=='continuous':
            v,w=rng.uniform(0,2,size=(2,n))
        x,y=rng.normal(size=(2,n))*np.sqrt([v,w])
        signal=(np.cos(2*x)+np.cos(2*y)-np.cos(np.sqrt(2)*(x+y))-np.cos(np.sqrt(2)*(x-y)))/2
        mu=mean_score(flag)
        se=signal.std(ddof=1)/np.sqrt(n)
        assert abs(signal.mean()-mu)<5*se+1e-10
        trials.append(dict(case=flag,n=n,target=mu,mean=signal.mean(),se=se,
                           x2=np.mean(x*x),y2=np.mean(y*y),xy=np.mean(x*y),
                           x2y2=np.mean(x*x*y*y)))
save(name+'-trials',trials)
risk=[]
for flag in ['shared','independent']:
    margin=abs(mean_score(flag)-.08)-.01
    bound=np.exp(-2*30000*margin**2/16)
    assert margin>0 and bound<.001
    risk.append(dict(case=flag,n=30000,margin=margin,bound=bound))
save(name+'-risk',risk)

fig,(a,b)=figure(name,'Which scale differences can a mixer reveal?',(11,4.5))
angles=np.linspace(0,90,201)
t=np.deg2rad(angles)
a.plot(angles,1.9*np.sin(t)*np.cos(t),color=blue,label='cross bracket if rotated as specified')
a.plot(angles,1.9*np.sin(t)**2,color=orange,label='energy change if rescaled first')
a.set(xlabel='Rotation angle in degrees',ylabel='Magnitude in reference action units',title='Unequal scales of 0.05 and 1.95')
a.legend(fontsize=8)
t=trials[-5:]
yy=np.arange(len(t))
b.barh(yy,[r['target'] for r in t],color=blue,alpha=.68,label='theory')
b.errorbar([r['mean'] for r in t],yy,xerr=[2*r['se'] for r in t],
           color=orange,fmt='o',capsize=3,label='simulated, two standard errors')
b.axvline(.08,color=gray,ls=':',label='primary threshold')
b.set(yticks=yy,yticklabels=['fixed','shared','independent','opposite','continuous'],
      xlabel='Mean cosine contrast',title='One pair of readings per launch',xlim=(-.03,.37))
b.invert_yaxis()
b.legend(loc='upper right',fontsize=8)
finish(fig,name)
