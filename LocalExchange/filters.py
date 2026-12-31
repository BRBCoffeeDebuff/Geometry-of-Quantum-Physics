"""All weakly increasing intensity responses reduced to finite signal orders."""
from itertools import combinations_with_replacement,permutations,product
from functools import lru_cache
from fractions import Fraction as F
from scipy.optimize import linprog
from common import np,save,figure,finish,blue,orange,green

@lru_cache(None)
def arms(settings):
    # Rational arrangement of the sign change points on |r_i| in [0,1].
    ts=tuple(F(str(t)) for t in settings)
    assert list(ts)==sorted(set(ts)) and ts[-1]==1 and ts[0]>0
    cuts=sorted(set([F(0),*ts]+[t*u/(t+u) for t in ts for u in ts]))
    reps={}
    for left,right in zip(cuts,cuts[1:]):
        mid=(left+right)/2
        lines=[(F(0),F(0)),(F(0),F(1))]
        for t in ts:
            if mid<t:
                s=1 if mid>t/2 else -1
                lines.append((2*s/t,F(-s)))
        lines.sort(key=lambda p:p[0]*mid+p[1])
        for inds in combinations_with_replacement(range(len(lines)-1),3):
            bottom=[lines[j] for j in inds]
            top=[lines[j+1] for j in inds]
            aa=sum(m*m for m,c in bottom)
            xmin=mid if not aa else min(right,max(left,-sum(m*c for m,c in bottom)/aa))
            sq=lambda z:sum((m*z+c)**2 for m,c in bottom)
            if sq(xmin)>=1:
                continue
            z=mid
            while sq(z)>=1:
                z=(z+xmin)/2
            r0=[m*z+c for m,c in bottom]
            r=[(x+m*z+c)/2 for x,(m,c) in zip(r0,top)]
            while sum(x*x for x in r)>=1:
                r=[(x+y)/2 for x,y in zip(r0,r)]
            key=tuple(int(t*(1+s*x)>2*z) for t in ts for x in r for s in (1,-1))
            assert all(t*(1+s*x)!=2*z for t in ts for x in r for s in (1,-1))
            reps[key]=(float(z),*map(float,r))
    a=np.array(list(reps),dtype=np.int16).reshape(-1,len(ts),6)
    b=np.array(list(reps.values()))
    return a,b

def relabel():
    for perm in permutations(range(3)):
        for flip in product([1,-1],repeat=3):
            yield tuple(2*j+int(f*s<0) for j,f in zip(perm,flip) for s in (1,-1))
G=np.array(list(relabel()))

@lru_cache(None)
def all_b(settings):
    a,reps=arms(settings)
    data=a[:,:,G].transpose(0,2,1,3).reshape(-1,len(settings),6)
    _,keep=np.unique(data.reshape(len(data),-1),axis=0,return_index=True)
    return data[keep],keep

@lru_cache(None)
def make(X,Y):
    a,_=arms(X)
    b,j=all_b(Y)
    # each row is six times [local rates A, local rates B, same and opposite coincidences]
    cells=[]
    for x in a:
        plus=(x@b.transpose(0,2,1)).reshape(len(b),-1)
        minus=(x[:,np.arange(6)^1]@b.transpose(0,2,1)).reshape(len(b),-1)
        cells.append(np.column_stack((np.tile(x.sum(axis=1),(len(b),1)),b.sum(axis=2),plus,minus)))
    D=np.vstack(cells)
    _,idx=np.unique(D,axis=0,return_index=True)
    return D[idx],np.column_stack((idx//len(b),j[idx%len(b)]))

def target(X,Y,mu=.08,a=.8,b=.75,d=.0001):
    u,v=a*np.array(X),b*np.array(Y)
    sa=(1-d)/(1+mu*u)
    sb=(1-d)/(1+mu*v)
    p=1-sa[:,None]-sb+(1-d)**2/(1+mu*(u[:,None]+v-u[:,None]*v))
    return np.r_[1-sa,1-sb,p.ravel(),np.outer(1-sa,1-sb).ravel()]

def separate(X,Y,mu=.08):
    D,_=make(X,Y)
    y=target(X,Y,mu)
    # separating hyperplane with bounded coefficients
    sol=linprog(np.r_[6.,-6*y],np.column_stack((-6*np.ones(len(D)),D)),
                np.zeros(len(D)),bounds=[(0.,None)]+[(-1.,1.)]*len(y),method="highs")
    assert sol.success
    return -sol.fun/6,sol.x,len(D)

def exact(X,Y,mu,d):
    # All rates are rational. Work on the four cells before symmetrization.
    mu=F(str(mu))
    d=F(str(d))
    a=[F(4,5)*F(str(t)) for t in X]
    b=[F(3,4)*F(str(u)) for u in Y]
    silence=lambda u:(1-d)/(1+mu*u)
    A=[1-silence(u) for u in a]
    B=[1-silence(v) for v in b]
    same=[1-silence(u)-silence(v)+(1-d)**2/(1+mu*(u+v-u*v)) for u in a for v in b]
    return A+B+same+[p*q for p in A for q in B]

def fraction_solution(A,b):
    rows=[[F(int(m)) for m in row]+[r] for row,r in zip(A,b)]
    assert len(rows)==len(rows[0])-1
    for j in range(len(rows)):
        h=next(h for h in range(j,len(rows)) if rows[h][j])
        rows[h],rows[j]=rows[j],rows[h]
        rows[j]=[x/rows[j][j] for x in rows[j]]
        for i,row in enumerate(rows):
            if i!=j:
                rows[i]=[x-row[j]*y for x,y in zip(row,rows[j])]
    return [row[-1] for row in rows]

def signed_rep(X,index,perm):
    z,*r=arms(X)[1][index]
    rr=np.array([r[j//2]*(-1 if j%2 else 1) for j in perm[::2]])
    assert np.linalg.norm(rr)<1
    ports=(1+np.column_stack((rr,-rr)).ravel())/2
    assert abs(np.outer(X,ports)-z).min()>1e-12
    return z,rr

def mixture(mu):
    X=(.5,1.)
    D,indices=make(X,X)
    E=np.vstack([np.ones(len(D),int),D.T])
    goal=[F(1)]+[6*r for r in exact(X,X,mu,0.)]
    sol=linprog(np.zeros(len(D)),A_eq=E,b_eq=np.array(goal,float),method="highs")
    assert sol.success
    ix=np.flatnonzero(sol.x>1.e-10)
    weights=fraction_solution(E[:,ix],goal)
    assert min(weights)>0
    assert all(sum(w*int(v) for w,v in zip(weights,row))==r for row,r in zip(E[:,ix],goal))
    all_cells=np.zeros((2,2,6,2,4))
    d=.0001
    for j,w in zip(ix,weights):
        i,k=indices[j]
        za,r=signed_rep(X,i,G[0])
        zb,s=signed_rep(X,k//48,G[k%48])
        mix.append(dict(mu=mu,numerator=w.numerator,denominator=w.denominator,
                        theta_A=za,Ax=r[0],Ay=r[1],Az=r[2],theta_B=zb,Bx=s[0],By=s[1],Bz=s[2]))
        # Explicit port probabilities for every signed permutation and every pair of transmissions.
        def read(v,z):
            frac=(1+np.column_stack((v,-v)).ravel())/2
            click=d+(1-d)*(np.array(X)[:,None,None]*frac[G]>z)
            return click
        A=read(r,za)[:,None,:,:]
        B=read(s,zb)[None,:,:,:]
        for opposite in (0,1):
            R=B[:,:,:,np.arange(6)^opposite]
            all_cells[:,:,:,opposite,:]+=float(w)*np.stack(
                [(1-A)*(1-R),(1-A)*R,A*(1-R),A*R],axis=-1).mean(axis=2)
    rates=np.array(exact(X,X,mu,d),float)
    err=0.
    for h,l,op in product(range(2),repeat=3):
        p,q,j=rates[h],rates[2+l],rates[4+4*op+2*h+l]
        err=max(err,abs(all_cells[h,l,:,op,:]-[1-p-q+j,q-j,p-j,j]).max())
    assert err<1.e-10
    print("exact half-power mixture",mu,len(ix),err)
    return err

mix,rows,tests=[],[],[]
for mu in (.08,.02,.37):
    err=mixture(mu)
    tests.append(dict(test="cell replay",mu=mu,actual=err,limit=1.e-10))

quarter=np.array([0,0,3,-4,4,0,1,4,-6,4,0,-8])
simple=np.array([0,0,0,0,2,0,0,0,0,0,-2,-1])
for t,u,c in [(.25,.25,quarter),(.17,.5,simple)]:
    X,Y=(t,1.),(u,1.)
    D,_=make(X,Y)
    assert (D@c).max()==0
    for mu in (.08,.02,.37):
        value=sum(w*int(z) for w,z in zip(exact(X,Y,mu,.0001),c))
        print("integer witness",t,u,mu,value,float(value))
        assert abs(target(X,Y,mu)@c-float(value))<1.e-12
        tests.append(dict(test=f"excess {t} {u}",mu=mu,actual=float(value),limit=0.))

settings=[(.5,.5),(.25,.25),(.25,.5),(.267,.5),(.25,.6),(.267,.55),(.267,.6),
          (.17,.5),(.15,.5),(.21,.5),(.265,.265),(.175,.65),(.21,.6),(.2,1.),
          (.25,1.),(.267,1.),(.1,.5),(.145,.5),(.13,.5),(.15,.55),(.1715,.585),
          (.17,.6),(.171,.7),(.17,.75),(.171,.51),(.175,.5),(.171,.5),(.17,.17)]
for t,u in settings:
    X,Y=(t,1.),tuple(sorted({u,1.}))
    score,c,N=separate(X,Y)
    D,_=make(X,Y)
    residual=(D@c[1:]).max()/6-c[0]
    assert residual<1.e-8
    rows.append(dict(t=t,u=u,tables=N,score=max(0.,score),residual=residual,
                     offset=c[0],coefficients=" ".join(f"{x:.8g}" for x in c[1:])))

# Independent random fields and thresholds, checking settings against the enumerated sets.
rng=np.random.default_rng(6136)
for t in (.17,.25,.5):
    X=(t,1.)
    a,_=all_b(X)
    good=set(tuple(z) for z in a.reshape(len(a),-1))
    for count in (200,5000,25000):
        v=rng.normal(size=(count,3))
        v/=np.linalg.norm(v,axis=1)[:,None]
        v[:count//2]*=rng.uniform(0.,1.,size=(count//2,1))
        ports=(1+np.stack((v,-v),axis=-1).reshape(count,6))/2
        outcomes=ports[:,None,:]*np.array(X)[None,:,None]>rng.uniform(0.,1.,(count,1,1))
        misses=sum(tuple(z) not in good for z in outcomes.reshape(count,-1))
        assert misses==0
        tests.append(dict(test=f"random {t} {count}",mu="",actual=misses,limit=0))
assert (make((.5,1.),(.5,1.))[0]@quarter).max()>0
save("filters-mixture",mix)
save("filters-data",rows)
save("filters-tests",tests)
fig,(a,b)=figure("filters","What changing the two filters can rule out")
plot=rows[:13]
a.barh(range(len(plot)),[1000*z["score"] for z in plot],color=blue)
a.set_yticks(range(len(plot)),[f"{z['t']:g} / {z['u']:g}" for z in plot],fontsize=8)
a.invert_yaxis()
a.set_xlabel("Optimized gap × 1,000")
a.set_title("Exploratory search, mean 0.08",fontsize=10)
a.set_ylabel("A / B transmission")
x=np.linspace(0,.14,201)
for t,u,c,lab,col in [(.25,.25,quarter,"Quarter on both",orange),(.17,.5,simple,"17% and 50%",blue)]:
    b.plot(x,[1000*target((t,1.),(u,1.),mu)@c/abs(c).sum() for mu in x],label=lab,color=col,lw=2)
b.axhline(0.,color=green,ls="--",lw=1)
b.axvline(.08,color=green,ls=":",lw=1)
b.set_xlabel("Mean photons per mode")
b.set_ylabel("Score × 1,000")
b.set_title("Fixed scores, unit sum of absolute weights",fontsize=10)
b.legend(fontsize=8)
finish(fig,"filters")
