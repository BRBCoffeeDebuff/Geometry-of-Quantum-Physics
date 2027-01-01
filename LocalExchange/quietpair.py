"""Blank and multiple responses of three hard thresholds. Polytope and wave checks."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from scipy.spatial import ConvexHull
from itertools import combinations
name='quietpair'
rng=np.random.default_rng(78002)
# Uniform in h,l,x. For 'zero', xmax <= t. For 'many' constrain two high
# and one low, then also evaluate the all-high volume.
def counts(b,t):
    if b==0:
        a=max(0,1-t)**2
        p=max(0,1-2*t)**2
        q=max(0,1-3*t)**2
        return np.array([1-3*a+3*p-q,3*(a-2*p+q),3*(p-q),q])
    if b==1:return counts(0,1-t)[::-1]
    c=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[-1,0,1],[0,1,-1]],float)
    rhs=np.array([1,-b,b,0,0,0])
    mat=np.array([[0,0,1],[1,1,-1],[-1,-1,0]])
    gap=np.array([t,t,t-1-b])
    pieces=[]
    for i in range(4):
        signs=np.where(np.arange(3)<i,-1.,1.)
        A=np.vstack([c,mat*signs[:,None]])
        u=np.r_[rhs,signs*gap]
        v=A[tri]
        ok=abs(np.linalg.det(v))>.1
        cand=np.linalg.solve(v[ok],u[tri][ok,:,None])[:,:,0]
        pts=np.unique(np.round(cand[(cand@A.T<=u+1e-12).all(axis=1)],14),axis=0)
        vol=0.
        if len(pts)>3 and np.linalg.matrix_rank(pts-pts[0],tol=1.e-11)==3:
            vol=ConvexHull(pts).volume
        pieces.append(vol*(1,3,3,1)[i]*2/(b*(1-b)))
    assert abs(sum(pieces)-1)<1e-8
    return np.array(pieces)
tri=np.array(list(combinations(range(9),3)))
def cert(z,m):return 2*np.sqrt(max(0,z))+np.sqrt(3*max(0,m))
def record(b,t,v):
    z,s,d,a=v
    return dict(middle=b,threshold=t,blank=z,one=s,two=d,three=a,expression=cert(z,d+a),
                penalty=z/5+d+a)
rows=[]
for b in [0,1e-5,.01,.2,.37,.5,.64,.88,.99999,1]:
    for t in np.r_[np.arange(31)/30,b,(1+b)/3,3/7,11/23]:
        v=record(b,t,counts(b,t))
        assert v['expression']>=1-1e-8 and v['penalty']>=1/23-1e-8
        rows.append(v)
save(name+'-data',rows)
curve=[]
for k in range(101):
    # Weight per blank from zero to one.
    w=k/100
    t=(2+w)/(4+3*w)
    z,s,d,a=counts(0,t)
    val=w*z+d+a
    assert abs(val-w/(4+3*w))<1e-8
    curve.append(dict(blank_price=w,threshold=t,blank=z,multiple=d+a,single=s,min_payment=val,
                 photon=.18*w,worst_difference=val-.18*w-.002))
save(name+'-weights',curve)
# Independent integration by uniform barycentric subdivision with two equal-area cells per small rhombus.
mesh=[]
for m in [40,80,160,320,640]:
    i,j=np.triu_indices(m)
    u=i;v=j-i
    k=v+u<m-1
    p=np.concatenate([np.column_stack([u+1/3,v+1/3]),
                      np.column_stack([u[k]+2/3,v[k]+2/3])])/m
    w=np.column_stack([p,1-p.sum(axis=1)])
    assert len(w)==m*m
    n=(w>=11/23).sum(axis=1)
    z,s,d,a=np.bincount(n,minlength=4)/len(w)
    mesh.append(dict(steps=m,cells=m*m,blank=z,single=s,multiple=d+a,score=z/5+d+a,
                     error=abs(z/5+d+a-1/23)))
save(name+'-mesh',mesh)
tests=[(0,.5),(0,3/7),(0,11/23),(1e-5,11/23),(.445,.565),(.79,.61),(.99999,.77),(1,.8)]
draws=np.zeros((len(tests),4),int)
samples=[]
for step in range(64):
    a=rng.standard_normal((4096,3,3))+1j*rng.standard_normal((4096,3,3))
    Q=np.linalg.qr(a)[0]
    for k,(b,t) in enumerate(tests):
        A=Q@np.diag([b,1,0])@Q.conj().transpose(0,2,1)
        v=np.diagonal(A.real,axis1=1,axis2=2)
        draws[k]+=np.bincount((v>=t).sum(axis=1),minlength=4)
        if step in (0,7,63):
            n=(step+1)*4096
            m=record(b,t,draws[k]/n)
            exact=counts(b,t)
            m.update(n=n,exact_blank=exact[0],exact_multiple=sum(exact[2:]),
                     max_error=max(abs(exact-draws[k]/n)))
            samples.append(m)
save(name+'-samples',samples)
# An ensemble with arbitrary allowed (blank,multiple) by convex interpolation.
construct=[]
for _ in range(256):
    w=rng.dirichlet(np.ones(3))
    t=(1+rng.random()*.5)/3
    v=w[0]*counts(0,t)+w[1]*np.array([1,0,0,0])+w[2]*np.array([0,0,0,1])
    z,s,_,_=v
    m=v[2:].sum()
    f=min(1.,np.sqrt(3*m))
    u=(3-f)/6
    edge=counts(0,u)
    fraction=s/edge[1]
    k=z-fraction*edge[0]
    l=m-fraction*edge[2:].sum()
    assert min(fraction,k,l)>-1e-9 and abs(fraction+k+l-1)<1e-9
    construct.append(dict(Z=z,M=m,threshold=u,boundary=fraction,vacuum=k,overload=l))
save(name+'-mixtures',construct)
bad=counts(0,3/7)
missed=bad.copy()
missed[1]+=missed[2]
missed[2]=0
save(name+'-controls',[dict(case=k,**record(0,3/7,v)) for k,v in
    [('registered',bad),('one of every pair suppressed',missed)]])
N=40000
null=1/23-.001
alt=.18/5+.001
cut=int(binom.ppf(.001,N,null))-1
assert binom.cdf(cut,N,null)<=.001<binom.cdf(cut+1,N,null)
tail=[]
for k,p in [('conditional minimum',null),('protected reference',alt),('ideal reference',.18/5),
            ('hidden doubles',missed[0]/5)]:
    x=rng.binomial(N,p,100000)
    tail.append(dict(case=k,p=p,n=N,cut=cut,reject=binom.cdf(cut,N,p),miss=binom.sf(cut,N,p),
                     sim_reject=np.mean(x<=cut)))
save(name+'-trials',tail)
fig,(a,b)=figure(name,'Blank trials and multiple marks constrain each other',(11.6,4.25))
u=np.linspace(0,.38,601)
lo=np.maximum(0,1-np.sqrt(3*u))**2/4
a.fill_between(u*100,100*lo,34,color=blue,alpha=.12)
a.plot(u*100,100*lo,color=blue)
a.plot([0,100/23],[500/23,0],c=gray,lw=1,ls=':',alpha=.7)
a.scatter([0],[18],color=orange,zorder=5)
a.scatter([300/49],[400/49],color=green,zorder=5)
a.scatter([300/529],[10000/529],color=blue,zorder=5)
a.annotate('Photon, 82% efficiency',(0,18),xytext=(3.3,23),color=orange,
           arrowprops=dict(arrowstyle='-',color=orange),fontsize=9)
a.annotate('Most single marks',(300/49,400/49),xytext=(10,12),
           arrowprops=dict(arrowstyle='-',color=green),color=green,fontsize=9)
a.text(16,26,'Allowed for equal thresholds',color=blue)
a.set(xlim=(-.8,38),ylim=(-.5,34),xlabel='Two or more marks (%)',ylabel='Blank gates (%)',
      title='Every launch counts')
x=np.linspace(0,1,301)
b.plot(x,100*x/(4+3*x),c=blue,label='Smallest threshold penalty')
b.plot(x,.18*100*x,c=orange,label='Photon at 82% efficiency')
b.vlines(.20,0,6,color=gray,ls=':',lw=1.)
b.scatter([.2,.2],[100/23,3.6],color=[blue,orange],s=20,zorder=3)
b.set(xlim=(0,.67),ylim=(0,12),xlabel='Chance of penalizing a blank',ylabel='Expected penalties per 100 launches',
      title='Always penalize a multiple mark')
b.legend(loc='upper left',fontsize=8)
finish(fig,name)
