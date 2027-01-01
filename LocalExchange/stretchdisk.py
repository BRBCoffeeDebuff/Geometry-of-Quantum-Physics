"""Conditional chord expansion on projected cosine hemispheres."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.stats import binom
name='stretchdisk'
rng=np.random.default_rng(80025)
N=320000
def unit(x):
    return np.array(x,dtype=float)/np.linalg.norm(x)
I=np.eye(3)
pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def projector(s):
    return (np.eye(2)+np.einsum('i,ijk->jk',s,pauli))/2
def initial(s,n):
    # Sample by accepting uniform area points with probability proportional to s.x.
    out=[]
    while n>0:
        x=rng.normal(size=(max(1000,5*n),3))
        x/=np.linalg.norm(x,axis=1)[:,None]
        v=x[(x@s)>rng.random(len(x))][:n]
        n-=len(v)
        out.append(v)
    return np.concatenate(out)
def frame(s,a):
    cross=np.cross(s,a)
    k=unit(cross)
    return k,np.cross(k,s)
def update(X,s,a,y,broken=False):
    p=y*a
    if np.linalg.norm(np.cross(s,a))<1e-14:
        return X.copy()
    k,e=frame(s,a)
    z=X@k
    w=np.sqrt(np.maximum(0,1-z*z))
    l=X@e
    c=s@a
    # Linear stretching of a chord segment, not sampling a label.
    if not broken:
        lo,hi=(-c*w,w) if y==1 else (-w,-c*w)
        l=w*(2*(l-lo)/(hi-lo)-1)
    v=np.sqrt(np.maximum(0,w*w-l*l))
    return np.outer(z,k)+np.outer(l,np.cross(k,p))+np.outer(v,p)
def axis(level,word,s):
    if level==0:
        return I[0]
    if level==1:
        return s if word=='+' else -s
    if level==2:
        return unit([2,-1,2]) if word[0]=='+' else unit([1,1,-2])
    if level==3:
        return I[1] if word[-1]=='+' else unit([1,0,2])
    if level==4:
        return unit([-3,2,1]) if word[-2]=='+' else I[2]
    return unit([.37,-.41,1.])
def walk(X,s,rho,word,broken,rows):
    if len(word)==6:
        rows.append(dict(broken=int(broken),word=word,n=N,count=len(X),
                         observed=len(X)/N,expected=np.trace(rho).real))
        return
    a=axis(len(word),word,s)
    signs=np.where(X@a>=0,1,-1)
    for y,label in [(1,'+'),(-1,'-')]:
        A=projector(y*a)
        V=update(X[signs==y],s,a,y,broken)
        walk(V,y*a,A@rho@A,word+label,broken,rows)
s=I[2]
X=initial(s,N)
data=[]
trials=[]
for fail in [False,True]:
    rows=[]
    walk(X,s,projector(s),'',fail,rows)
    data.extend(rows)
    probs=np.array([r['expected'] for r in rows])
    err=np.array([r['observed'] for r in rows])-probs
    assert abs(probs.sum()-1)<1e-12
    assert (max(abs(err))>.004)==fail
    trials.append(dict(broken=int(fail),n=N,max_abs=max(abs(err)),tv=.5*sum(abs(err)),
                       entropy=-sum(p*np.log2(p) for p in probs if p>1e-14)))
checks=[]
for c in [-.9998,-.8,0.,.4,.92,.9998]:
    a=unit([np.sqrt(1-c*c),0,c])
    k,e=frame(s,a)
    for y in [-1,1]:
        p=y*a
        h=(1+y*c)/2
        V=X[X@p>0]
        W=update(V,s,a,y)
        z=W@k
        w=np.sqrt(np.maximum(0,1-z*z))
        new=W@np.cross(k,p)
        old=h*(new+w)+(-c if y==1 else -1)*w
        inv=np.outer(z,k)+np.outer(old,e)+np.outer(np.sqrt(np.maximum(0,w*w-old*old)),s)
        err=np.max(np.linalg.norm(inv-V,axis=1))
        assert err<1e-8 and abs(len(V)/N-h)<.004
        checks.append(dict(c=c,y=y,prob=h,draws=len(V),rate=len(V)/N,
                           inverse=err,mean_square=np.mean((W@p)**2)))
grid=[]
for c in [-.8,0.,.4,.92]:
    a=unit([np.sqrt(1-c*c),0,c])
    k,e=frame(s,a)
    for y in [-1,1]:
        p=y*a
        h=(1+y*c)/2
        def point(l,z):
            q=e*l+k*z+np.sqrt(1-z*z-l*l)*s
            out=update(q[None,:],s,a,y)[0]
            return np.array([out@np.cross(k,p),out@k])
        z=.33
        l=((1-c)/2 if y==1 else (-1-c)/2)*np.sqrt(1-z*z)
        for eps in [1e-2,1e-3,1e-4,1e-5]:
            J=np.array([(point(l+eps,z)-point(l-eps,z))/(2*eps),
                        (point(l,z+eps)-point(l,z-eps))/(2*eps)])
            det=abs(np.linalg.det(J))
            # Off-diagonal derivative tests the slice width as well.
            cross=abs(J[1,0])
            cross0=(1/h-1)*z/np.sqrt(1-z*z)
            if eps==1e-5:
                assert abs(det*h-1)<1e-8 and abs(cross-cross0)<1e-7
            grid.append(dict(c=c,y=y,step=eps,area=det,expected=1/h,
                             cross=cross,expected_cross=cross0))
# An exact dyadic version with a deliberately finite seed in a single plane.
bits=[]
for B in [4,8,12,16]:
    A=np.arange(2**B,dtype=np.int64)
    for depth in range(1,B+5):
        A=2*A
        sign=A>=2**B
        A-=sign*2**B
        bits.append(dict(B=B,depth=depth,p_A=sign.mean(),support=2**min(depth,B),
                         tv=1.-2.**min(B-depth,0),mean_residual=A.mean()/2**B))
        assert sign.mean()==(.5 if depth<=B else 0.)
risk=[dict(B=12,position=13,n=80,limit=12,finite_high=.02,
           projection_low=.48,projection_false=binom.cdf(12,80,.48),
           finite_false=binom.sf(12,80,.02))]
for key,vals in [('data',data),('trials',trials),('inverse',checks),
                 ('grid',grid),('bits',bits),('risk',risk)]:
    save(name+'-'+key,vals)
fig,(a,b)=figure(name,'One stretched chord keeps the next answer fresh',(11.5,4.35))
z=np.linspace(-1,1,500)
w=np.sqrt(1-z*z)
a.fill_betweenx(z,-w,-.4*w,color=orange,alpha=.35)
a.fill_betweenx(z,-.4*w,w,color=blue,alpha=.35)
for v in [-.65,0,.65]:
    w=np.sqrt(1-v*v)
    a.plot([-.4*w,w],[v,v],lw=3,color=blue)
    a.plot([-w,-.4*w],[v,v],lw=3,color=orange)
a.text(-.7,.22,'30%',ha='center')
a.text(.3,.22,'70%',ha='center')
a.set(aspect='equal',xlabel='Along each chord',ylabel='Retained coordinate')
for B,col in [(4,gray),(8,orange),(12,blue),(16,green)]:
    rows=[r for r in bits if r['B']==B]
    b.step([r['depth'] for r in rows],[r['p_A'] for r in rows],where='post',
           label=str(B)+' bits',color=col)
b.set(xlabel='Number of perpendicular readings',ylabel='Probability of upper half',
      ylim=(-.03,.65))
b.legend(fontsize=8,ncol=2)
finish(fig,name)
print(trials,risk)
