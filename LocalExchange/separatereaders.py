"""65P. Vote records versus a separate qubit reading. No project physics imports."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog,brentq
rng=np.random.default_rng(65016)
X=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
s=np.array([1.,-1.])
m=np.array([1.,0.,0.,-1.])


def channel(p):
    # Basis states keep their path and write a coherent register of two bits.
    U=np.zeros((4,2,2))
    U[:,0,0]=np.sqrt(p)
    U[:,1,1]=np.sqrt(p[::-1])
    assert abs(U.reshape(-1,2).T@U.reshape(-1,2)-np.eye(2)).max()<1.e-12
    probs=[]
    for basis in [np.eye(2),X]:
        amplitude=basis.T@U@basis
        probs.append(amplitude**2/2)
    return probs


def score(pair):
    z,x=pair
    a=np.einsum('ijk,i,k->',z,m,s)
    v=np.einsum('ijk,i->',z,m**2)
    b=np.einsum('ijk,j,k->',x,s,s)
    return np.array([a,v,b,b+2.4*a-1.6*v])


def lattice(k,v):
    ms=np.arange(k%2,k+1,2)/k
    idx=np.searchsorted(ms**2,v)
    if idx==0 or abs(ms[idx]**2-v)<1.e-13:
        return np.array([ms[idx]]),np.array([1.])
    x=ms[idx-1:idx+1]
    y=(v-x[0]**2)/(x[1]**2-x[0]**2)
    return x,np.array([1-y,y])


def analytic(k,v,a,theta):
    x,p=lattice(k,v)
    c=np.cos(theta)
    if a<=c*(p@x):
        return 1.
    if a>=p@x-1.e-12:
        return p@np.where(x>0,c,1.)
    def f(t):
        return np.sqrt(1+2*t*c*x+(t*x)**2)
    t=brentq(lambda t:p@(x*(c+t*x)/f(t))-a,0.,1000.)
    return p@f(t)-t*a


def grid(k,v,a,theta,n):
    # A linear program over paired antipodal qubit tests. Retain both
    # signs of the second answer and every possible signed vote.
    u,sg,j=np.meshgrid(np.arange(-k,k+1,2)/k,[-1.,1.],np.arange(n)*np.pi/n,indexing='ij')
    u,sg,j=u.ravel(),sg.ravel(),j.ravel()
    G=np.array([np.ones_like(u),u*u,u*np.cos(j)])
    res=linprog(-sg*np.cos(j-theta),A_eq=G,b_eq=[1,v,a],bounds=(0,None),method='highs')
    assert res.success
    return -res.fun


rows=[]
draws=[]
joint=[]
for name,p in [('calibrated',[.625,.175,.175,.025]),('independent',[.64,.16,.16,.04]),
               ('common mistake',[.8,0,0,.2]),('perfect copy',[1,0,0,0]),
               ('no copy',[.25]*4),('basis leak',[.625,.175,.175,.025])]:
    z,x=channel(np.array(p))
    if name=='basis leak':
        # Secretly route phase inputs through a different marker.
        u=(1+np.sqrt(1-.66**2))/2
        x=channel(np.array([u,0.,0.,1-u]))[1]
    a,v,b,T=score([z,x])
    if name=='calibrated':
        assert abs(np.array([a-.6,v-.65,b-.6,T-1])).max()<1.e-10
    if name!='basis leak':
        assert T<=1.+1.e-10
    rows.append(dict(setting=name,first=a,square=v,other=b,score=T,
                     sharp=analytic(2,v,a,np.pi/2),continuous=np.sqrt(max(0,1-a*a/v))))
    for basis,arr in [('exit',z),('phase',x)]:
        assert abs(arr.sum()-1)<1.e-10
        for j,h,r in np.ndindex(arr.shape):
            joint.append(dict(setting=name,basis=basis,sign=s[r],reader1=s[j//2],reader2=s[j%2],
                              other=s[h],probability=arr[j,h,r]))
    sampled=[rng.multinomial(200000,y.ravel()).reshape(4,2,2)/200000 for y in [z,x]]
    a,v,b,T=score(sampled)
    draws.append(dict(setting=name,first=a,square=v,other=b,score=T,reject=int(T>1.035)))
    assert (T>1.035)==(name=='basis leak')
save('separatereaders-data',rows)
save('separatereaders-joint',joint)
save('separatereaders-trials',draws)
check=[]
for k in [2,3,4,7,10]:
    for deg in [30,60,90]:
        for v,a in [(.65,.60),(.45,.35),(.9,.82)]:
            theta=np.deg2rad(deg)
            top=analytic(k,v,a,theta)
            for n in [48,192,768]:
                val=grid(k,v,a,theta,n)
                check.append(dict(readers=k,angle=deg,v=v,a=a,directions=n,formula=top,
                                  linear_program=val,error=top-val))
                assert -1.e-7<top-val<20/n**2
save('separatereaders-grid',check)
fig,(ax,bx)=figure('separatereaders','A disagreement between copies limits what another reader can know')
v=np.linspace(.6,1.,500)
ax.plot(1-v,(2-v+np.sqrt(np.maximum(0,v*v-.36)))/2,color=blue,label='Two actual signs',lw=2)
ax.plot(1-v,(1+np.sqrt(1-.36/v))/2,color=orange,ls='--',label='Continuous relaxation')
ax.scatter([.35],[.8],s=38,color=green,zorder=4)
ax.set(xlabel='Fraction of disagreements',ylabel='Highest phase accuracy',ylim=(.65,.93))
ax.legend(fontsize=8)
for k,col in [(2,blue),(3,orange),(10,green)]:
    deg=np.linspace(0,90,181)
    bx.plot(deg,[(1+analytic(k,.65,.6,np.deg2rad(t)))/2 for t in deg],color=col,lw=2,label=f'{k} readers')
bx.set(xlabel='Angle between the questions (degrees)',ylabel='Highest rival accuracy',ylim=(.77,1.02))
bx.legend(fontsize=8)
finish(fig,'separatereaders')
