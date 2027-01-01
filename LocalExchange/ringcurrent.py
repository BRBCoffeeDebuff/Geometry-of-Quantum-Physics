"""A shortest flow, a current-preserving flow, and a cut on a ring."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import combinations
from scipy.linalg import expm
from scipy.optimize import linprog

name='ringcurrent'
rng=np.random.default_rng(74022)


def network(n,opened=False):
    h=np.zeros((n,n))
    for i in range(n-int(opened)):
        h[i,(i+1)%n]=h[(i+1)%n,i]=-1
    return h


def flux(h,a):
    # columns are sources, rows destinations
    return 2*(a.conj()[:,None]*h*a[None,:]).imag


def cost(h,a,relax=False):
    n=len(a)
    edges=np.argwhere((h!=0)&((abs(a[None,:])>0)|relax))
    inc=(np.eye(n)[edges[:,0]]-np.eye(n)[edges[:,1]]).T
    dp=2*(a.conj()*(-1j*(h@a))).real
    ans=linprog(np.ones(len(edges)),A_eq=inc,b_eq=dp)
    f=flux(h,a)
    assert ans.success and max(abs(dp-f.sum(axis=1)))<1.e-11
    return ans.fun,abs(f).sum()/2


# Determine whether cutting every edge external to a retained patch makes
# a bridge. Compare a path test with enumerating vertex bipartitions.
def dist(g,seeds):
    d={i:0 for i in seeds}
    for v in range(len(g)):
        for i in list(d):
            if d[i]==v:
                for j in g[i]:
                    d.setdefault(j,v+1)
    return d


counts=[]
for n in range(2,7):
    edges=list(combinations(range(n),2))
    # symmetry: it suffices to test one designated edge, held live
    totals=np.zeros(4,dtype=int)
    for m in range(1<<(len(edges)-1)):
        g=[set() for i in range(n)]
        for k,(u,v) in enumerate(edges[1:]):
            if (m>>k)&1:
                g[u].add(v)
                g[v].add(u)
        cycle=1+dist(g,[0]).get(1,100)
        near=dist(g,[0,1])
        for r in range(4):
            keep={i for i in near if near[i]<=r}
            cut=any(all((g[i]&keep)<=left for i in left)
                    for left in ({0}|{j for j in keep if j>1 and (mask>>(j-2))&1}
                                 for mask in range(1<<(n-2))))
            assert cut==(cycle>2*r+2)
            totals[r]+=int(cut)
    for r,z in enumerate(totals):
        counts.append(dict(n=n,radius=r,graphs=1<<(len(edges)-1),forced=z))
save(name+'-graphs',counts)

data=[]
deriv=[]
for n in [4,5,8,12]:
    for typ in ['path','ring','extra','zero','random tree']:
        for rep in range(6):
            h=network(n,typ in ('path','random tree')).astype(complex)
            if typ=='random tree':
                h*=0
                for j in range(1,n):
                    k=rng.integers(j)
                    h[j,k]=rng.normal()+1j*rng.normal()
                    h[k,j]=h[j,k].conjugate()
            if typ=='extra':
                h[0,2]=.6j
                h[2,0]=-.6j
            a=rng.normal(size=n)+1j*rng.normal(size=n)
            if typ=='zero':
                a[0]=0.
            a/=np.linalg.norm(a)
            opt,minimal=cost(h,a)
            if typ in ('path','random tree','zero'):
                assert abs(opt-minimal)<1.e-8
            assert opt<=minimal+1.e-8
            phases=np.exp(2j*np.pi*rng.random(n))
            hf=phases[:,None]*h*phases.conj()[None,:]
            assert np.max(abs(flux(hf,a*phases)-flux(h,a)))<1.e-11
            relaxed=cost(h,a,True)[0]
            data.append(dict(n=n,kind=typ,replicate=rep,shortest=opt,fix_current=minimal,
                             allow_empty_source=relaxed))
            if rep==0:
                for dt in [.01,.001,.00001]:
                    fd=(abs(expm(-1j*dt*h)@a)**2-abs(expm(1j*dt*h)@a)**2)/(2*dt)
                    err=max(abs(fd-flux(h,a).sum(axis=1)))
                    if dt<.0001:
                        assert err<1.e-8
                    deriv.append(dict(n=n,kind=typ,dt=dt,error=err))
save(name+'-data',data)
save(name+'-deriv',deriv)


def init(n,sign):
    return (1j**(sign*np.arange(n)))/np.sqrt(n)


def prob(h,a,t):
    return np.sum(abs((expm(-1j*t*h)@a)[2:])**2)


circles=[]
for n in [4,8,12,24]:
    for sign in [-1,1]:
        a=init(n,sign)
        for opened in [False,True]:
            h=network(n,opened)
            opt,m=cost(h,a)
            assert abs(opt-(2-2/n if opened else 0))<1.e-8
            assert abs(m-(2-2/n if opened else 2))<1.e-8
            circles.append(dict(n=n,sign=sign,cut=int(opened),shortest=opt,current=m,
                                net12=flux(h,a)[2,1],population_speed=max(abs(flux(h,a).sum(axis=1)))))
save(name+'-circle',circles)

# Actual jumps drawn at the source, using local fields at the start of each
# time step. The envelope evolves separately and does not depend on markers.
sim=[]
N=140000
for sign in [-1,1]:
    for opened in [False,True]:
        h=network(4,opened)
        for steps in [8,64,256]:
            a=init(4,sign)
            dt=.25/steps
            step=expm(-1j*dt*h)
            x=rng.integers(4,size=N)
            hops=0
            y=np.full(4,.25)
            for _ in range(steps):
                paths=np.maximum(flux(h,a),0)/abs(a[None,:])**2*dt
                assert np.max(paths.sum(axis=0))<1.
                # For this ring and path only, two possible directions.
                j=np.arange(4)
                fwd=paths[(j+1)%4,j]
                back=paths[(j-1)%4,j]
                u=rng.random(N)
                delta=(u<fwd[x]).astype(int)-(u>1-back[x]).astype(int)
                x=(x+delta)%4
                hops+=np.count_nonzero(delta)
                y=y*(1-paths.sum(axis=0))+paths@y
                a=step@a
            ref=abs(expm(-.25j*h)@init(4,sign))**2
            mc=np.bincount(x,minlength=4)/N
            if steps==256:
                assert max(abs(ref-mc))<.007 and max(abs(ref-y))<.001
            sim.append(dict(sign=sign,cut=int(opened),steps=steps,n=N,mc=mc[2:].sum(),
                            exact=ref[2:].sum(),euler_max=max(abs(y-ref)),
                            sampling_max=max(abs(mc-y)),hops=hops/N))
save(name+'-sim',sim)

h=network(4,True)
x,y=[prob(h,init(4,sign),.25) for sign in [1,-1]]
trials=[]
for n in [512,4096]:
    cutoff=.01+np.sqrt(np.log(1000)/n)
    for eta in [0.,.2,.9,1.]:
        p,q=(x*eta-.005,y*eta+.005) if eta else (.505,.495)
        left,right=rng.binomial(n,[p,q],size=(20000,2)).T/n
        trials.append(dict(n=n,eff_or_control=eta,ideal_gap=(x-y)*eta,cutoff=cutoff,
                           mean=(left-right).mean(),reject=((left-right)>cutoff).sum(),
                           reps=len(left)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'The same four intensities can carry opposite currents',(10.9,4.2))
pos=np.array([[-1,1],[-1,-1],[1,-1],[1,1]])
for j,(x,y) in enumerate(pos):
    dx,dy=pos[(j+1)%4]-pos[j]
    a.annotate('',xy=(x+.82*dx,y+.82*dy),xytext=(x+.18*dx,y+.18*dy),
               arrowprops=dict(arrowstyle='->',color=gray if j==3 else green,lw=2.2,
                               ls='--' if j==3 else '-'))
    a.scatter(x,y,s=1240,color=blue)
    a.text(x,y,['1','i','−1','−i'][j],ha='center',va='center',color='white',fontsize=13)
    a.text(x*1.38,y,str(j),va='center')
a.text(0,1.18,'Open this link',ha='center',color=gray)
a.text(0,.04,'Each site has\none quarter',va='center',ha='center')
a.set(xlim=(-1.7,1.7),ylim=(-1.46,1.46),aspect='equal',title='Intact ring, positive phase step')
a.axis('off')
s=np.linspace(0,.65,150)
for sign,c,label in [(1,blue,'+ quarter turn'),(-1,orange,'− quarter turn')]:
    b.plot(s,[prob(h,init(4,sign),v) for v in s],lw=2.5,color=c,label=label)
    z=next(r for r in sim if r['sign']==sign and r['cut']==1 and r['steps']==256)
    b.scatter([.25],[z['mc']],edgecolor=c,color='white',s=47,zorder=4)
b.axhline(.5,ls=':',color=gray,label='Intact, either sign')
b.set(xlim=(0,.65),ylim=(.18,.91),xlabel='Time after opening × coupling strength',
      title='After opening the link',ylabel='Probability on sites 2 and 3')
b.legend(fontsize=8,loc='upper left')
finish(fig,name)
