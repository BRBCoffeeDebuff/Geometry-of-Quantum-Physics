"""A five-state calibration price with exact rational witnesses and interval proof."""
from common import np,save,figure,finish,blue,orange,green,gray
import mpmath as mp
from fractions import Fraction as Q
name='threeanswers'
rng=np.random.default_rng(81013)
def blocks(P,r):
    x,y,a,b,u,d,v=P
    return [[[1,x,y],[x,x/2,(a+b)/2],[y,(a+b)/2,(y+u)/2]],
            [[x/2,(a-b)/2],[(a-b)/2,(y-u)/2]],
            [[1,x,d],[x,x,b*r/2],[d,b*r/2,v]],
            [[2+2*r,(1+r)*y-d],[(1+r)*y-d,(y-v+r*u/2)/2]],
            [[y-v-r*u/2]]]
def vals(q):
    return [[q[0],q[1],1],[q[2],1],[q[3],q[4],1],[q[5],1],[1]]
def apply(A,x):
    return [sum(a*b for a,b in zip(row,x)) for row in A]
def quad(A,x):
    return sum(a*b for a,b in zip(x,apply(A,x)))
def linear(z,q,lam,r):
    return ((z[0]+z[1])/2+
             sum(w*quad(A,v) for A,v,w in zip(blocks(z,r),vals(q),lam)))
def deriv(q,lam,r):
    zero=[0*r]*7
    val=linear(zero,q,lam,r)
    return [linear([int(i==j)+0*r for j in range(7)],q,lam,r)-val for i in range(7)]
def stationarity(*X):
    P,q,lam=X[:7],X[7:13],X[13:]
    r=mp.sqrt(2)
    return [x for A,v in zip(blocks(P,r),vals(q)) for x in apply(A,v)]+deriv(q,lam,r)
mp.mp.dps=70
c=2**-.5
x=.5-.007**2
y=.9851**2
u=.97576*y
b=np.sqrt(x*y)*.61777
a=b+np.sqrt(x*(y-u))
d=np.sqrt(y)*(np.sqrt(x)*c*.61777+np.sqrt(1-x)*.34528)
v=y-c*u
P=[x,y,a,b,u,d,v]
q=[]
for B in blocks(P,2*c):
    D=np.array(B)
    q.extend(np.linalg.solve(D[:-1,:-1],-D[:-1,-1]))
g=np.array(deriv(q,np.zeros(5),2*c))
M=np.array([np.array(deriv(q,lam,2*c))-g for lam in np.eye(5)]).T
lam=np.linalg.lstsq(M,-g,rcond=None)[0]
solution=mp.findroot(stationarity,P+q+list(lam),tol=mp.mpf("1e-53"),maxsteps=35)
best=list(solution[:7]);null=list(solution[7:13]);weights=list(solution[13:])
# A posteriori rational checks. Precision of the candidate does not grant acceptance.
def rat(t):
    return Q(int(mp.nint(t*10**32)),10**32)
x0=[rat(t) for t in solution]
rlo=Q(1414213562373095048801688724209698078569671,10**42)
rhi=rlo+Q(1,10**42)
assert rlo*rlo<2<rhi*rhi
radius=Q(1,10**18)
def minors(B):
    a=B[0][0]
    yield a
    if len(B)>1:
        b,d=B[0][1],B[1][1]
        yield a*d-b*b
    if len(B)>2:
        c,e,f=B[0][2],B[1][2],B[2][2]
        yield a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b
def diagonal_test(z):
    return min(d for r in (rlo,rhi) for A in blocks(z,r) for d in minors(A))
inner=[Q(1,j) for j in [10,10,100,100,100,20,20]]
frac=Q(1,10**22)
inside=[(1-frac)*a+frac*b for a,b in zip(x0[:7],inner)]
assert diagonal_test(inside)>0
LB=(inside[0]+inside[1])/2
def upper(r):
    zero=[Q(0)]*7
    return linear(zero,x0[7:13],x0[13:],r)+sum(abs(t) for t in deriv(x0[7:13],x0[13:],r))
UB=max(upper(rlo),upper(rhi))
assert all(z>0 for z in x0[13:]) and 0<UB-LB<Q(1,10**21)
# Prove there is also an EXACT low-rank maximizer by an interval contraction.
class Box:
    def __init__(self,x,y=None):
        self.lo=Q(x)
        self.hi=Q(x) if y is None else Q(y)
        assert self.lo<=self.hi
    def __add__(a,b):
        b=box(b)
        return Box(a.lo+b.lo,a.hi+b.hi)
    __radd__=__add__
    def __neg__(a):
        return Box(-a.hi,-a.lo)
    def __sub__(a,b):
        return a+-box(b)
    def __rsub__(a,b):
        return box(b)+-a
    def __mul__(a,b):
        b=box(b)
        d=[x*y for x in (a.lo,a.hi) for y in (b.lo,b.hi)]
        return Box(min(d),max(d))
    __rmul__=__mul__
    def __truediv__(a,b):
        assert type(b) is int and b>0
        return a*Q(1,b)
    def size(a):
        return max(abs(a.lo),abs(a.hi))
def box(x):
    return x if isinstance(x,Box) else Box(x)
def system(X,r):
    P,q,L=X[:7],X[7:13],X[13:]
    return [t for A,v in zip(blocks(P,r),vals(q)) for t in apply(A,v)]+deriv(q,L,r)
def jac(X,r):
    # Degree <= 2 in each variable separately. Unit central differences are exact.
    cols=[]
    for j in range(18):
        plus,minus=list(X),list(X)
        plus[j]=plus[j]+1
        minus[j]=minus[j]-1
        cols.append([(a-b)/2 for a,b in zip(system(plus,r),system(minus,r))])
    return list(zip(*cols))
R=Box(rlo,rhi)
wide=[Box(x-radius,x+radius) for x in x0]
assert min(t.lo for t in wide[13:])>0
for A in blocks(wide[:7],R):
    assert all(box(t).lo>0 for t in list(minors(A))[:-1])
J=jac(wide,R)
C=np.linalg.inv(np.array(jac(x0,rlo),float))
B=[[Q(round(float(x)*10**13),10**13) for x in row] for row in C]
step=max(v.size() for v in apply(B,system([Box(x) for x in x0],R)))
contract=max(sum((box(int(i==j))-sum(b*t for b,t in zip(row,col))).size()
                 for j,col in enumerate(zip(*J))) for i,row in enumerate(B))
assert contract<Q(1,2) and step<radius/2
print(float(step),float(contract),float(UB-LB),float(diagonal_test(x0[:7])))
# Recover a concrete mixer at ordinary numeric precision, using the certified ranks.
names=['x','y','a','b','u','d','v','K1','K2','L1','D1','D2','N1','wK','wL','wD','wN','wF']
cert=[dict(quantity=nm,exact=str(v),decimal=float(v)) for nm,v in
      list(zip(names,x0))+[('lower',LB),('upper',UB),('gap',UB-LB),('radius',radius),
      ('roundoff_minor',diagonal_test(x0[:7])),('displacement',step),('contraction',contract)]]
s,z=np.sqrt([(1-c)/2,(1+c)/2])
rays=np.array([[1.,0],[s,z],[s,-z],[z,-s],[z,s]])
def construct(P):
    x,y,a,b,u,d,v=P
    K=np.array([[1,x,x,y,y],[x,x,0,a,b],[x,0,x,b,a],
                [y,a,b,y,u],[y,b,a,u,y]])
    D=np.array([[s*s,s*x,s*d],[s*x,x,c*b],[s*d,c*b,v]])
    f=z*y-s*d
    E=np.array([[c,f,f],[f,y-v,c*u],[f,c*u,y-v]])
    def root(A):
        l,V=np.linalg.eigh(A)
        keep=l>1e-8
        assert min(l)>-1e-9
        for j in range(len(V)):
            if V[np.argmax(abs(V[:,j])),j]<0:
                V[:,j]*=-1
        return np.sqrt(l[keep,None])*V[:,keep].T
    tags=root(K)
    tgt=np.zeros((5,5))
    tgt[:2,[0,1,4]]=root(D)
    tgt[2:4,[0,2,3]]=root(D)
    tgt[4:,[0,3,4]]=root(E)
    q=np.sqrt(K.diagonal())
    tgt=tgt/q
    tags=tags/q
    incoming=np.stack([np.kron(t,r) for t,r in zip(tags.T,rays)],axis=1)
    assert incoming.shape==(6,5) and np.linalg.matrix_rank(incoming)==5
    C=tgt@np.linalg.pinv(incoming)
    other=np.linalg.svd(incoming.T,full_matrices=True)[2][-1]
    if other[np.argmax(abs(other))]<0:
        other=-other
    C=np.vstack([C,other])
    err=max(np.linalg.norm(C@C.T-np.eye(6)),np.linalg.norm((C@incoming)[:5]-tgt),
            np.linalg.norm((C@incoming)[5]),np.linalg.norm(tags.T@tags-K/np.outer(q,q)))
    return C,tags,incoming,err
P=np.array(best,float)
C,tags,incoming,err=construct(P)
print(err,C,tags)
assert err<1e-7
l,h=s*s,z*z
F=(C@incoming)**2
out=np.stack([F[:2].sum(0),F[2:4].sum(0),F[4:].sum(0)])
assert np.max(abs(out[:,0]-[l,l,c]))<1e-8
assert max(abs(1-out[0,1]),abs(1-out[1,2]),out[0,3],out[1,4])<1e-8
# Reconstruct input overlaps and branch probabilities independently of the dual.
labels=['target','plus1','plus2','minus1','minus2']
data=[dict(state=lab,overlap=(tags[:,0]@tags[:,i])**2,
            first=out[0,i],second=out[1,i],neither=out[2,i],
            tag1=tags[0,i],tag2=tags[1,i],tag3=tags[2,i]) for i,lab in enumerate(labels)]
gate=[dict(port=i+1,**{'v'+str(j+1):x for j,x in enumerate(row)}) for i,row in enumerate(C)]
# Independent nonlinear search with amplitudes. A different parametrization
# of the even and odd components of the two auxiliary modes.
from scipy.optimize import minimize
def constraints(X):
    a,y,t,b,u=X
    x=np.sqrt(.5-a*a)
    return [s*(x*c*t+np.sqrt(1-x*x)*b)+np.sqrt(c*max(0,(1-c*c*t*t-b*b+c*u)/2))-z*y,
            1-c*c*t*t-b*b-c*u,
            t-x*y+a*np.sqrt(max(0,(1+u)/2-y*y))+.5*np.sqrt(max(0,1-u)),1+u-2*y*y]
alt=minimize(lambda v:(v[0]**2-.5-v[1]**2)/2,[.001,.985,.62,.345,.975],
        constraints=dict(type='ineq',fun=constraints),tol=2e-13,
        bounds=[(0,.5),(0,1),(0,1),(0,1),(0,1)])
assert alt.success and abs(alt.fun+float(LB))<1e-8 and min(constraints(alt.x))>-1e-8
compare=[dict(method='amplitude',value=-alt.fun),dict(method='certified',value=float(LB)),
         dict(method='unphysical',value=.5+np.sqrt(2)/6)]
assert compare[-1]['value']>float(UB)
trials=[]
for N in [50000,200000,800000]:
    which=rng.integers(5,size=N)
    ports=(np.cumsum(F,axis=0).T[which]<rng.random((N,1))).sum(1)
    branch=ports//2
    u=rng.random(N)
    A=np.choose(branch,[h+l*u,l*u,l+c*u])
    B=1-A
    j=rng.integers(2,size=N)
    plus=branch==j
    credit=np.where(j==0,l,h)
    left=plus^(j==1)
    paid=np.where(left,A+credit,B+1-credit)
    target=which==0
    match=(which>0)&((which-1)%2==j)
    mismatch=np.sum(plus[match]!=(which[match]<=2))
    assert min(paid)>1-1e-10 and not mismatch
    for i in range(5):
        sel=which==i
        obs=[np.mean(branch[sel]==j) for j in range(3)]
        trials.append(dict(n=N,state=labels[i],first=obs[0],second=obs[1],neither=obs[2],
                     worst_error=max(abs(out[:,i]-obs)),mean_left=A[sel].mean(),
                     mean_total=(A[sel]+B[sel]).mean(),minimum_paid=paid[sel].min(),
                     matched_failures=np.sum((match&sel)&(plus!=(which<=2)))))
        if N==800000:
            assert trials[-1]['worst_error']<.004
for tag,rows in [('data',data),('gate',gate),('certificate',cert),
                 ('checks',compare),('trials',trials)]:
    save(name+'-'+tag,rows)
fig,(a,b)=figure(name,'Keeping one spare pulse on every launch',(11.35,4.3))
labs=['Target','Plus 1','Plus 2','Minus 1','Minus 2']
x=np.arange(5)
for i,(text,col) in enumerate(zip(['First ready','Second ready','Neither high'],[blue,green,orange])):
    a.barh(x,out[i],left=out[:i].sum(axis=0),color=col,height=.65,label=text)
a.set(yticks=x,yticklabels=labs,title='The early reserve record',xlabel='Probability',xlim=(0,1))
a.invert_yaxis()
a.legend(fontsize=8,loc='lower center',bbox_to_anchor=(.5,-.32),ncol=3)
b.set(title='Which waveform gives away the label?',xticks=x[1:],xticklabels=labs[1:],
      ylabel='Squared overlap with the target mode',ylim=(0,1.19))
b.bar(x[1:],[d['overlap'] for d in data[1:]],width=.57,color=[blue,green,blue,green])
b.axhline(float(LB),color=gray,ls='--',label='Best possible mean')
b.legend(fontsize=8,loc='upper center')
finish(fig,name)
print(trials[-5:],compare)
