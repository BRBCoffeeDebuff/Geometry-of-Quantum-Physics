"""One cumulative readout, bounded storage and a known launch history."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import linprog
from itertools import product
from scipy.special import comb
name='launchlog'
rng=np.random.default_rng(76007)
width=1.
eps=.025


def path(a,step):
    return np.column_stack([np.zeros(len(a)),np.cumsum(a,axis=1)[:,step-1::step]])


def interval(F,M,B):
    # B includes the two endpoint allowances.
    low=np.zeros(len(F))
    high=np.full(len(F),np.inf)
    for j in range(1,F.shape[1]):
        num=M[:,j,None]-M[:,:j]
        den=F[:,j,None]-F[:,:j]
        low=np.maximum(low,np.max((num-B)/den,axis=1))
        high=np.minimum(high,np.min((num+B)/den,axis=1))
    return low,high


def rejected(F,M,B):
    low,high=interval(F,M,B)
    return (high<=0)|(low>high+1.e-11)


def direct(f,m,r):
    # Unknowns slope, arbitrary meter offset, inventory and error at every stop.
    n=len(m)
    A=np.column_stack((f,np.ones(n),-np.eye(n),np.eye(n)))
    obj=np.eye(1,2+2*n)[0]
    kw=dict(A_eq=A,b_eq=m,bounds=[(0,None),(None,None)]+[(0,width)]*n+[(-r,r)]*n)
    z=linprog(obj,**kw)
    if z.status==2:return None
    assert z.success
    u=linprog(-obj,**kw)
    assert u.success
    return np.array([z.fun,-u.fun])


# A physical gate for a one-pulse delay, for all basis inputs and superpositions.
swap=np.eye(4).reshape(2,2,2,2).swapaxes(0,1).reshape(4,4)
H=np.diag([1,2,2,3])
assert np.linalg.norm(swap@H-H@swap)<1.e-12
vec=np.array([1.,1j])/np.sqrt(2)
st=np.array([.6,.8j])
assert np.allclose(swap@np.kron(vec,st),np.kron(st,vec))
for a,b in product(range(2),repeat=2):
    out=np.argmax(swap[:,2*a+b])
    assert out//2==b and out%2==a
# Exact enumeration in a two-block problem, plus an independent count convolution.
checks=[]
for k in (1,2,3,4):
    codes=np.array(list(product((1.,2.),repeat=2*k)))
    F=np.repeat(path(codes,k),len(codes),axis=0)
    R=np.tile(path(codes,k),(len(codes),1))
    observed=rejected(F,R,1.).mean()
    exact=0.
    for a,b,c,d in product(range(k+1),repeat=4):
        f=np.array([k+a,k+b,2*k+a+b])
        q=np.array([k+c,k+d,2*k+c+d])
        if np.max((q-1)/f)>np.min((q+1)/f)+1.e-12:
            exact+=np.prod(comb(k,[a,b,c,d]))/2**(4*k)
    assert abs(observed-exact)<1.e-10
    checks.append(dict(per_block=k,words=len(F),enumerated=observed,count=exact))
save(name+'-exact',checks)
N=20000
n=128
freq=rng.integers(1,3,(N,n)).astype(float)
hid=rng.integers(1,3,(N,n)).astype(float)
delayed=np.column_stack([rng.integers(1,3,N),freq[:,:-1]])
weak=rng.choice([-.1,.1],(N,n))
jitter=rng.uniform(-eps,eps,(N,n+1))
block=8
F=path(freq,block)
data=[]
rows=[]
for label,paid,log in [
    ('exact',freq,F),('rescale',1.3*freq,F),('one delay',delayed,F),
    ('swap neighbors',freq.reshape(N,-1,2)[:,:,::-1].reshape(N,n),F),
    ('reversed color',3.-freq,F),('matching histograms',hid,F),
    ('weak jitter',freq+weak,F),('constant fractional loss',.8*freq,F),
    ('unlogged loss',freq-(hid==2)*.25,F),('wrong log',freq,path(hid,block))]:
    M=path(paid,block)+jitter[:,::block]
    lo,hi=interval(log,M,width+2*eps)
    bad=(hi<=0)|(lo>hi+1.e-11)
    if label in ['exact','rescale','one delay','swap neighbors','constant fractional loss']:
        assert not bad.any()
    rows.append(dict(law=label,repeats=N,reject=sum(bad),median_low=np.median(lo),
                     median_high=np.median(hi),median_signed_width=np.median(hi-lo)))
    for i in range(7):
        z=direct(log[i],M[i],eps)
        assert (z is None)==bad[i]
        err=0. if z is None else np.max(abs(z-[lo[i],hi[i]]))
        assert err<1.e-8
        data.append(dict(law=label,train=i,low=lo[i],high=hi[i],rejected=int(bad[i]),LPerror=err))
save(name+'-data',data)
save(name+'-trials',rows)
plan=[]
for k in [2,4,8,16,32,64,128]:
    for w in [.5,1.,2.,4.]:
        for label,Y in [('independent',hid),('weak noise',freq+weak)]:
            m=path(Y[:2500],k)+jitter[:2500,::k]
            fail=rejected(path(freq[:2500],k),m,w+2*eps)
            plan.append(dict(law=label,step=k,width=w,repeats=len(fail),rejection=fail.mean()))
save(name+'-design',plan)
# Explicit conflicting windows, no offset and no noise added.
f=np.array([0,12,24,36],float)
m=np.array([0,10,24,36],float)
lo,hi=interval(f[None,:],m[None,:],1.05)
assert lo[0]>hi[0]
fig,(l,r)=figure(name,'Can one energy conversion explain the entire train?',(11.6,4.4))
for a,end,col in [(0,1,orange),(1,2,blue),(0,3,green)]:
    idx={(0,1):2,(1,2):1,(0,3):0}[a,end]
    base=m[end]-m[a]
    y=(base+np.array([-1.05,1.05]))/(f[end]-f[a])
    l.plot(y,[idx,idx],lw=5,color=col,marker='|',ms=15)
l.axvline(1.,color=gray,ls=':',lw=1.5)
l.set(yticks=[0,1,2],yticklabels=['Entire train','Second block','First block'],
      title='The total alone misses a contradiction',xlabel='Allowed energy per angular frequency',
      ylim=(-.52,2.48),xlim=(.7,1.3))
for w,col in [(.5,green),(1.,blue),(2.,orange),(4.,gray)]:
    z=[x for x in plan if x['width']==w and x['law']=='weak noise']
    r.plot([x['step'] for x in z],[x['rejection'] for x in z],lw=2,marker='o',
           label='Width '+str(w),color=col)
r.set(xscale='log',ylim=(-.055,1.18),title='More frequent readings can expose small errors',
      xlabel='Pulses between readings',ylabel='Fraction of noisy trains rejected')
s=[2,4,8,16,32,64,128]
r.set_xticks(s,[str(x) for x in s])
r.legend(fontsize=8,ncol=2,loc='upper right')
finish(fig,name)
