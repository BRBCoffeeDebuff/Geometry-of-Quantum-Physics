"""Clock and state on a projected disk. Coordinates are n, k, s."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.stats import binom
pi=np.pi
rng=np.random.default_rng(80024)
name='diskclock'
N=400000
def rotations(X,axis,angle):
    u=angle[:,None]
    return X*np.cos(u)+np.cross(axis,X)*np.sin(u)+(X@axis)[:,None]*axis*(1-np.cos(u))
n,k,s=np.eye(3)
r=np.sqrt(rng.random(N))
phi0=rng.uniform(-pi,pi,N)
X=np.array([r*np.cos(phi0),r*np.sin(phi0),np.sqrt(1-r*r)]).T
Y=np.sign(X@n)
phi=np.arctan2((X@k)*Y,(X@n)*Y)
t=2*abs(phi)/pi
P=rotations(X,s,-phi)
assert max(abs(P@n-Y*r))<1e-12 and max(abs(P@k))<1e-12
coin=rng.choice([-1,1],N)
data=[]
trials=[]
for m in [0,1,2,4,16]:
    bins=m or 1
    g=t*bins
    flag=g.astype(int)
    u=g-flag
    psi=rng.uniform(-pi,pi,N) if not m else np.sign(phi)*pi*u
    # A positive rotation about n sends s toward -k.
    W=rotations(P,n,-psi+np.where(Y<0,pi,0.))
    predicted=Y[:,None]*(r[:,None]*n+np.sqrt(1-r*r)[:,None]*(
        np.cos(psi)[:,None]*s+np.sin(psi)[:,None]*k))
    assert np.max(abs(W-predicted))<1e-12
    for a,h in [(.45,0.),(.41,.83),(1.14,-.55)]:
        ref=np.sin(a/2)**2
        tr=s*np.cos(h)+k*np.sin(h)
        for pair in [0,1]:
            tilt=coin if pair else 1.
            wrong=Y*(np.cos(a)*(W@n)+np.sin(a)*(W@tr)*tilt)<0
            half=(u<.5)
            assert abs(wrong.mean()-ref)<.004
            if m and not pair and h==0:
                assert not np.any(wrong&half)
            if not m or (pair and h==0):
                assert abs(np.mean(wrong&half)-ref/2)<.004
            for j in range(bins):
                group=flag==j
                hit=np.mean(group&wrong)
                assert abs(hit-ref/bins)<.004
                data.append(dict(m=m,tilt=a,azimuth=h,random_pair=pair,bin=j,
                                 fraction=group.mean(),joint=hit,qubit=ref/bins))
            trials.append(dict(m=m,tilt=a,azimuth=h,random_pair=pair,n=N,wrong=wrong.mean(),
                 target=ref,first_half=half.mean(),joint=np.mean(half&wrong),expected=ref/2,
                 last_half=np.mean(~half&wrong)))
# Finite differences in local charts. A chart rectangle in (r,phi) is a sphere patch.
def target(r,angle,m):
    signed=2*m*angle
    z=np.sqrt(1-r*r)
    return np.stack([r,z*np.cos(signed),z*np.sin(signed)],axis=-1)
grid=[]
for m in [1,2,4,16]:
    for q in [64,256,1024,4096]:
        r=(np.arange(q)+.5)/q
        a=pi/(4*m)
        step=.2/q
        da=(target(r,a+step,m)-target(r,a-step,m))/(2*step)
        dr=(target(r+step,a,m)-target(r-step,a,m))/(2*step)
        area=pi*np.mean(np.linalg.norm(np.cross(da,dr),axis=1))
        grid.append(dict(m=m,n=q,step=step,area=area,required=2*pi*m,
                         relative=area/(2*pi*m)-1))
        if q==4096:
            assert abs(area/(2*pi*m)-1)<2e-5
# Incorrect reuse with a nontransverse source. A centered cosine hemisphere is rotated.
control=[]
for c in [0.,.3,.6,.9]:
    inp=rotations(X,k,np.full(N,np.arcsin(c)))
    sign=np.sign(inp@n)
    alpha=np.arctan2((inp@k)*sign,(inp@n)*sign)
    after=rotations(inp,s,-alpha)
    v=abs(after@n)
    # Uniform fresh angle excludes any aliasing from angle reuse.
    w=rotations(after,n,rng.uniform(-pi,pi,N))
    fail=sign*(w@(np.cos(.8)*n+np.sin(.8)*s))<0
    control.append(dict(c=c,p_first=(sign>0).mean(),mean_square=np.mean(v*v),
                        theory=.5+.25*c*c,wrong=fail.mean(),ref=np.sin(.4)**2))
    assert abs(np.mean(v*v)-.5-.25*c*c)<.004
risk=[dict(n=2000,critical=16,ideal_joint=np.sin(.45/2)**2/2,corruption=.003,
           qubit_false=binom.cdf(16,2000,np.sin(.45/2)**2/2-.003),
           reused_false=binom.sf(16,2000,.003))]
for key,vals in [('data',data),('trials',trials),('grid',grid),('control',control),('risk',risk)]:
    save(name+'-'+key,vals)
fig,(a,b)=figure(name,'A finer clock reveals which angle was reused',(11.2,4.2))
g=np.linspace(0,1,3201)
for m,col,lab in [(1,blue,'one interval'),(4,orange,'four intervals')]:
    a.plot(g,np.cos(2*pi*m*g/2)*(-1)**np.floor(g*m).astype(int),color=col,label=lab)
a.set(xlabel='First rotation time / maximum time',ylabel='Cosine of the new longitude')
a.legend(fontsize=8)
for m,col,lab in [(0,blue,'fresh angle'),(4,orange,'reused in four intervals')]:
    c=next(x for x in trials if x['m']==m and x['tilt']==.45 and not x['random_pair'])
    b.bar(np.arange(2)+(.16 if m else -.16),[100*c[k] for k in ['joint','last_half']],
          width=.32,color=col,label=lab)
b.set(xticks=[0,1],xticklabels=['First halves','Second halves'],ylim=(0,6.8),
      ylabel='Disagreements per 100 launches')
b.legend(fontsize=8,loc='upper left')
finish(fig,name)
print(risk,control[-1])
