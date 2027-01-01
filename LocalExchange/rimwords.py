"""Four settings including two balanced tests. Integer polynomial certificate."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import linprog
from itertools import product
name='rimwords'
pi=np.pi
rng=np.random.default_rng(81005)
def tab(p):
    X=np.array(list(product([0,1],repeat=len(p))),dtype=bool)
    demand=np.where(X,1-p,p)
    A=X[:,None,:]^X[None,:len(X)//2,:]
    cost=(A*demand[:,None,:]).max(2)+((~A)*demand[:,None,:]).max(2)
    return X,cost
def fractions(p,a,n=1024):
    theta=np.arange(n)[:,None]*(2*np.pi/n)
    c=1-2*p
    g=np.maximum(0,np.cos(theta-a))**2*(1-c*c)
    high=g/np.maximum(g+c*c,1e-24)
    order=np.argsort(-high,axis=1)
    hi=np.take_along_axis(high,order,axis=1)
    codes=2**(len(p)-1-order)
    row=((hi[:,:-1]-hi[:,1:]))
    out=np.bincount(np.cumsum(codes,axis=1).ravel(),
                    np.c_[row,hi[:,-1]].ravel(),minlength=2**len(p))
    out[0]=n-out[1:].sum()
    return out/n
from itertools import permutations
def rimcycles():
    # cycle determined by a starting mask and one permutation
    ans=set()
    for perm in permutations([1,2,4,8]):
        for w in range(8):
            d=[]
            for bit in perm:
                d.append(min(w,15-w))
                w^=bit
            ans.add(tuple(sorted(d)))
    return sorted(ans)
def erase(p,masks,dbg=False):
    X,V=tab(p)
    words=np.array([[r,w] for m in masks for r in (m,15-m) for w in range(16) if (w&r)==w])
    r,w=words.T
    A=np.array([(r==m)*1-(r==15-m) for m in masks])
    EQ=np.vstack([X[w].T,A,np.ones(len(w))])
    res=linprog(np.r_[np.zeros(len(w)),-1],np.c_[-V[w].T,np.ones(8)],np.zeros(8),np.pad(EQ,((0,0),(0,1))),np.r_[p,0,0,0,0,1])
    assert res.success
    return -res.fun
def prove(E=1,den=1024):
    # Integer homogeneous coefficients for the two choices of t and M.
    out=[]
    def certify(region,T,level=0):
        success=True
        worst=1.
        for end in [0,1]:
            sums={}
            for ids in product(range(3),repeat=4):
                (a,b),(c,d),(p,q),(u,v)=[T[i] for i in ids]
                # B + 8e and K - 4e, each homogenized to degree two
                B=-9*a*c-a*d-10*b*d+den*(6*a+7*b-2*den)+(4*b-2*den)*end*c+8*E*den
                K=2*den*den-5*(a+b)*den+6*a*c+4*a*d+6*b*d-2*(a+b)*end*c-4*E*den
                H=den if region else 2*(den-p-q)
                term=p*(den+u-v)*K-H*den*B
                key=tuple(sorted(ids))
                sums[key]=sums.get(key,0)+term
            if min(sums.values())<=0:
                success=False
                break
            worst=min(worst,min(sums.values())/den**4)
        if success:
            out.append(dict(region=region,level=level,corner_units=str(T),den=den,
                            min_unscaled=worst))
            return
        assert level<8
        X,Y,Z=T
        def mid(a,b):
            assert all((t+s)%2==0 for t,s in zip(a,b))
            return tuple((t+s)//2 for t,s in zip(a,b))
        A=mid(X,Y); B=mid(Y,Z); C=mid(Z,X)
        for t in [(X,A,C),(A,Y,B),(C,B,Z),(A,B,C)]:
            certify(region,t,level+1)
    h=den//2
    m=den//4
    certify(0,((0,0),(0,h),(m,m)))
    certify(1,((0,h),(m,m),(h,h)))
    return out
def bounds(p,q,t):
    d=q-p
    b0=-4*p*p+p*q-p*t+2.5*p-5*q*q+4*q*t+3.5*q-2.5*t-1
    b1=-5*p*p-2*p*q+p*t+3.5*p-5*q*q+q*t+3.5*q-1
    EW=(1-p-q)*(1-p-q+t)+.5*(p+q-2*t)
    g=(EW-b1)/np.maximum(1,2*(1-p-q))
    return b0,b1,b0+b1+(.5-q)*t-p*(1-d)*g,g

certs=prove()
assert len(certs)==17
# A unit mass table of erased rim responses with exactly paired opposite sectors.
integer=[(1,1,1165),(14,6,526),(14,8,553),(14,10,86),(3,2,3),(3,3,1177),
         (12,8,861),(12,12,319),(4,4,1181),(11,9,947),(11,10,214),(11,11,20),
         (5,4,282),(5,5,1192),(10,2,1474)]
margin=np.zeros(16,int)
words=np.zeros(16,int)
for u,v,count in integer:
    assert (u&v)==v
    margin[u]+=count
    words[v]+=count
assert (1,3,4,5) in rimcycles() and all(margin==margin[::-1]) and margin.sum()==10000
pr=words@tab(np.zeros(4))[0]/10000
minimum=min(words@tab(pr)[1])/10000
assert minimum>1.025 and max(pr)<.5 and words[0]==0
rims=[dict(rim=u,inside=v,count=k,den=10000) for u,v,k in integer]
relaxed=[]
for prob in [[.3,.35,.35,.45],[.25,.35,.4,.45],[.275,.317,.396,.45],[.2,.3,.4,.5]]:
    for m in rimcycles():
        relaxed.append(dict(p=str(prob),cycle=str(m),optimum=erase(np.array(prob),m)))
# Direct all-wiring comparison with the algebra for random non-geometric laws.
X=np.array(list(product([0,1],repeat=4)),dtype=bool)
for _ in range(1000):
    p,q=sorted(rng.uniform(0,.5,2))
    t=rng.uniform(0,p)
    d=np.array([1-p-q+t,q-t,p-t,t])
    table=d[:,None]*rng.dirichlet(np.ones(4),4)
    P=table.ravel()
    Y=2*X[:,2:].astype(int)-1
    i,j=X[:,:2].T
    b0,b1,_,_=bounds(p,q,t)
    masks=tab(np.array([p,q,.5,.5]))[1]
    for s,b in enumerate([b0,b1]):
        L=np.array([-q,.5-p,.5-q,.5]) if s==0 else np.array([q-p,-.5,.5,0.])
        W=np.array([1-q,.5-p,.5-q,.5]) if s==0 else np.array([1-p-q,.5,.5,0.])
        G=np.repeat(L,4)
        V=np.repeat(W,4)
        a=P@masks[:,4*s:4*s+4]
        assert abs(4*(a.mean()-1)-b)<1e-10
        assert abs((a[2]+a[3]-a[0]-a[1])-P@(Y[:,0]*G))<1e-10
        assert abs((a[1]+a[2]-a[0]-a[3])-P@(Y.prod(axis=1)*V))<1e-10
# Uniform disk and direct signs, including repeated or exactly balanced controls.
grid=[]
trials=[]
N=360000
r=np.sqrt(rng.random(N))
phi=rng.uniform(0,2*pi,N)
P=np.stack([r*np.cos(phi),r*np.sin(phi),np.sqrt(1-r*r)],axis=1)
for case,p,q,a in [
    ('identical',.2,.4,[.1,.9,0.,0.]),('quadrants',.3,.32,[.9,3.8,0.,pi/2]),
    ('oblique',.22,.39,[.6,3.67,-.12,.91]),('zero',0.,.28,[0.,1.,0.,.71]),
    ('fair',.5,.5,[.8,2.1,3.,4.]),('two_adjusted',.27488225,.3169225,
                            [5.02087742,2.15389648,0.,4.01640049])]:
    p4=np.array([p,q,.5,.5])
    a=np.array(a)
    C=tab(p4)[1]
    v=2*np.sqrt(p4*(1-p4))
    Nrm=np.stack([v*np.cos(a),v*np.sin(a),2*p4-1])
    raw=P@Nrm>0
    code=raw@[8,4,2,1]
    est=np.bincount(code,minlength=16)@C/N
    for n in [512,4096,32768]:
        mass=fractions(p4,a-pi/n,n)
        exact=mass@C
        grid.append(dict(case=case,n=n,best=min(exact),sim_error=max(abs(exact-est))))
    assert min(exact)<1-1/1024 and max(abs(est-exact))<.004
    u=(np.abs(raw[:,0]@(2*raw[:,2:].astype(float)-1))/N).max()
    gamma=np.arccos(abs(np.cos(a[2]-a[3])))/pi
    assert u>=p*gamma-.004
    trials.append(dict(case=case,n=N,p=p,q=q,angle=gamma,lower=p*gamma,
                       corr=u,numerical=min(exact),simulated=min(est)))
data=[]
for q in np.arange(0,101)/200:
    for p in np.arange(round(q*200)+1)/200:
        vals=[]
        for t in (0.,p):
            b0,b1,error,g=bounds(p,q,t)
            score=-error/(8+4*p*(1+p-q)/max(1,2*(1-p-q)))
            vals.append(score)
        data.append(dict(p=p,q=q,spare=min(vals)))
for k,rows in [('data',data),('trials',trials),('grid',grid),('proof',certs),
               ('relaxation',relaxed),('bad',rims)]:
    save(name+'-'+k,rows)
fig,(a,b)=figure(name,'Two balanced directions leave too little freedom',(11.15,4.15))
theta=np.linspace(0,2*pi,256)
a.fill(np.cos(theta),np.sin(theta),color=blue,alpha=.07)
for alpha in [-.55,.55]:
    v=np.array([-1.,1.])
    a.plot(v*np.sin(alpha),v*np.cos(alpha),color=blue,lw=1.8)
    a.arrow(0,0,.8*np.cos(alpha),-.8*np.sin(alpha),width=.008,color=blue)
g=np.linspace(-pi/2,pi/2,250)
a.fill(np.r_[.4*np.cos(g),np.cos(g[::-1])],np.r_[np.sin(g),np.sin(g[::-1])],
       color=orange,alpha=.38)
a.set(aspect='equal',xticks=[],yticks=[],xlabel='Tilted cut and two balanced directions')
im=b.tricontourf([w['p'] for w in data],[w['q'] for w in data],
                 [100*w['spare'] for w in data],levels=18,cmap='viridis')
b.set(xlabel='First rare probability',ylabel='Second rare probability',aspect='equal')
fig.colorbar(im,ax=b,label='Certified slack estimate on grid (%)')
finish(fig,name)
print(len(certs),pr,minimum,min(x['spare'] for x in data))
