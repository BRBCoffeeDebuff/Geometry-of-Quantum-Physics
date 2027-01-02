"""Analytic patch examples. The Hamiltonian approximation is a separate proof."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad,cumulative_trapezoid
name='onetongue'
rng=np.random.default_rng(80002)
n=300000
t,f=rng.random((2,n))
f-=.5
order=t.argsort()
t,f=t[order],f[order]
e=.02
ps=np.linspace(e,1-e,97)
idx=np.searchsorted(t,ps,side='right')

def integ(fun,a,b,knots=()):
    return quad(fun,a,b,points=[k for k in knots if a<k<b],
                epsabs=1e-11,epsrel=1e-11,limit=150)[0]

def analytic(k,q):
    A=.5-1/k**2
    def theta_int(th):
        return A*np.sin(th)*np.tanh(k*np.sin(th))
    knots=[1/k,6/k,np.pi/2,np.pi-6/k,np.pi-1/k]
    base=integ(theta_int,0,np.pi,knots)
    w=q/base
    def width(t):
        return w*np.tanh(k*np.sqrt(np.maximum(0,1-((t-.5)/A)**2)))
    def cap(p):
        th=np.arccos(np.clip((.5-p)/A,-1,1))
        return w*integ(theta_int,0,th,knots)
    return width,cap

def circle(q):
    lo=.5-np.sqrt(q*(1-q))
    def width(t):
        return np.arccos(np.clip((1-2*q)/(2*np.sqrt(np.maximum(1e-26,t*(1-t)))),-1,1))/np.pi
    return width,lambda p:integ(width,0,p,[lo,.5,1-lo])

def compensated(q):
    def step(u):
        x=np.clip(u,1e-8,1-1e-8)
        return np.where(u<=0,0.,np.where(u>=1,1.,
               1/(1+np.exp(np.clip(1/x-1/(1-x),-700,700)))))
    def rise(v):
        w=np.clip((16*v-1)/3,0,1)
        return np.sqrt(w+(1-w)*step(w))
    loss=integ(lambda v:1-rise(v),0,.25,[1/16])
    def width(t):
        v=np.minimum(t,1-t)/e
        return q*(rise(v)+2*loss*step(8*v-2)*step(7-8*v))
    knots=[e*x for x in [1/16,.25,.375,.75,.875,1]]
    return width,lambda p:integ(width,0,p,knots+[1-x for x in knots])

rows=[]
checks=[]
trials=[]
for q,k,tag in [(q,k,'analytic') for q in [.25,.37] for k in [8,16,32,64,128]]+[
        (.5,0,'half'),(.25,0,'round'),(.25,0,'smooth')]:
    width,cap=analytic(k,q) if k else (compensated(q) if tag=='smooth' else circle(q))
    ref=np.array([cap(p) for p in ps])
    assert abs(cap(1)-q)<1e-9
    dif=ref-q*ps
    sampled=(np.abs(f)<width(t)/2)
    empirical=np.r_[0,np.cumsum(sampled)][idx]/n
    assert abs(empirical-ref).max()<.006
    if tag in ('smooth','half'):
        assert abs(dif).max()<1e-10
    else:
        assert abs(dif).max()>1e-7
    for size in [40000,160000]:
        grid=np.linspace(0,1,size+1)
        cdf=cumulative_trapezoid(width(grid),grid,initial=0.)
        vals=np.interp(ps,grid,cdf)
        err=abs(vals-ref).max()
        assert max(err,abs(cdf[-1]-q))<1e-4
        checks.append(dict(shape=tag,q=q,k=k,mesh=size,area=cdf[-1],
                           area_error=cdf[-1]-q,max_joint_error=err))
    for p,r,m in zip(ps,ref,empirical):
        trials.append(dict(shape=tag,q=q,k=k,p=p,AA=r,independent=q*p,draws=n,
                           sample=m,sampling_error=m-r,tv=2*abs(r-q*p)))
    rows.append(dict(shape=tag,q=q,k=k,area=cap(1),max_grid_joint_gap=abs(dif).max(),
                     max_grid_tv=2*abs(dif).max(),sample_error=abs(empirical-ref).max()))
save(name+'-data',rows)
save(name+'-control',checks)
save(name+'-trials',trials)
print('max cdf error',max(x['max_joint_error'] for x in checks),
      'max sampling',max(x['sample_error'] for x in rows))
fig,(a,b)=figure(name,'A detectable difference needs a scale',(10.2,4.2))
x=np.linspace(0,.083,1001)
for k,col in zip([8,16,32],[blue,orange,green]):
    width,_=analytic(k,.25)
    a.plot(x,width(x),color=col,label='k = '+str(k))
a.axvline(e,ls=':',color=gray,label='first permitted cap')
a.axhline(.25,ls='--',color=gray,alpha=.6)
a.set(xlabel='Latitude in area units',ylabel='Fraction of the circle painted',ylim=(-.01,.3))
a.legend(fontsize=8,loc='lower right')
for q,col in [(.25,blue),(.37,orange)]:
    r=[z for z in rows if z['shape']=='analytic' and z['q']==q]
    b.loglog([z['k'] for z in r],[z['max_grid_joint_gap'] for z in r],
             'o-',color=col,label='first probability '+str(q))
b.set_xticks([8,16,32,64,128],labels=['8','16','32','64','128'])
b.tick_params(axis='x',which='minor',bottom=False,labelbottom=False)
b.set(xlabel='End sharpness  k',ylabel='Largest joint gap on 97 settings')
b.legend(fontsize=9)
finish(fig,name)
