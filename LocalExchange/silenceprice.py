"""91N. Connect mixed reference intensities to answers from a separate receiver."""
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.linalg import dft
from math import sqrt
name="silenceprice"
rng=np.random.default_rng(91014)


def wrong(m,r,R,f):
    a=1/(m*r)
    return max(0.,sqrt((1-a)*max(0.,R/r-f))-sqrt(a*max(0.,1-R/r)))**2


def inspect(L,V,weights):
    m=L.shape[1]
    B=L.conj().T@L/m
    Q=(V*weights)@V.conj().T
    assert np.max(abs(np.diag(B)-1/m))<1e-8
    R=np.sum(abs(L@V)**2@weights)/m
    r=np.linalg.eigvalsh(Q)[-1]
    assert abs(np.trace(Q@B)-R)<1e-8
    c=np.mean(abs(L.diagonal())**2)
    e=(np.sum(abs(L[:m])**2)/m-c)
    f=np.sum(abs(L[m:])**2)/m
    assert abs(c+e+f-1)<1e-8 and e>=wrong(m,r,R,f)-1e-8
    return dict(m=m,r=r,return_port=R,correct=c,wrong=e,blank=f,
                margin=e-wrong(m,r,R,f),uncalibrated_min=wrong(m,1,R,f))


def sharp(m,k,R,f):
    a=k/m
    V=dft(m,scale="sqrtn")[:,:k]
    P=V@V.conj().T
    e=wrong(m,1/k,R,f)
    c=1-e-f
    L=np.vstack([sqrt(c)*np.eye(m)+sqrt(e/(a*(1-a)))*(P-a*np.eye(m)),
                 sqrt(f/a)*P])
    z=inspect(L,V,np.full(k,1/k))
    assert abs(z['return_port']-R)<1e-8 and abs(z['margin'])<1e-8
    return z


rows=[]
for m,k in [(4,2),(4,1),(5,2),(7,4)]:
    R=(1/m+1/k)/2
    for f in np.linspace(0,.5,33):
        rows.append(sharp(m,k,R,f))
save(name+'-data',rows)
others=[]
for j in range(600):
    m=rng.choice([2,3,4,5,7])
    L=rng.normal(size=(2*m,m))+1j*rng.normal(size=(2*m,m))
    L[:m]+=np.eye(m)*rng.uniform(0,15)
    L/=np.linalg.norm(L,axis=0)
    k=rng.integers(1,m+1)
    V=np.exp(2j*np.pi*rng.random((m,k)))/sqrt(m)
    others.append(inspect(L,V,rng.dirichlet(np.ones(k))))
save(name+'-random',others)

limits=[]
for R in [.25025,1/3,.375]:
    for r in [1,.75,.50]:
        limits.append(dict(m=4,R=R,r=r,no_wrong_min_blank=(R-.25)/(r-.25),
                           no_blank_min_wrong=wrong(4,r,R,0)))
save(name+'-limits',limits)
N=100000
crit=.15+.004+2.2*sqrt(np.log(200)/(2*N))
power=[]
for case,c,e,f in [('boundary',.78125,.03125,.1875),('wire',1.,0.,0.)]:
    for eta in [1,.99,.95,.93,.90,.85]:
        p=np.array([.375*eta,1-.375*eta,c*eta,e*eta,1-eta+f*eta])/2
        s=np.array([1,0,0,-1.2,-.2])
        vals=rng.multinomial(N,p,size=30000)@s/N
        se=np.std(vals)
        assert abs(vals.mean()-p@s)<6*se/np.sqrt(len(vals))
        hit=(vals>crit)
        power.append(dict(case=case,eta=eta,N=N,threshold=crit,mean=p@s,
                          mc_mean=vals.mean(),sd=se,power=hit.mean(),mc_se=hit.std()/sqrt(len(hit))))
save(name+'-power',power)
fig,(ax,bx)=figure(name,'What a return port says about a separate receiver',(10.4,3.95))
f=np.linspace(0,.55,201)
for r,col,txt in [(1,gray,'No reference calibration'),(.75,orange,'Partial calibration'),(.5,blue,'Two orthogonal probes')]:
    ax.plot(f,[100*wrong(4,r,.375,u) for u in f],color=col,label=txt)
ax.scatter(.1875,3.125,color=blue,s=40)
ax.set(title='At a return of 37.5%',xlabel='Blank fraction of all attempts',
       ylabel='Minimum wrong answers (%)',xlim=(0,.55),ylim=(-.1,7.2))
ax.legend(fontsize=8)
for field,col,label in [('no_wrong_min_blank',green,'No wrong labels'),('no_blank_min_wrong',orange,'No blanks')]:
    r=np.linspace(.50,1,201)
    y=[(.00025/(v-.25) if field=='no_wrong_min_blank' else wrong(4,v,.25025,0)) for v in r]
    bx.semilogy(r,1e6*np.array(y),color=col,label=label)
bx.set(title='At the 25.025% guarantee',xlabel='Upper bound on reference eigenvalue',
       ylabel='Forced blanks or errors per million',ylim=(.025,2500))
bx.legend(fontsize=8,loc='center right')
finish(fig,name)
