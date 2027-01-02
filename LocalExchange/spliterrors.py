"""Sharp finite three-tag stability, with integer certificates and independent LP checks."""
from common import np,save,figure,finish,blue,orange,gray,green
from collections import Counter
from math import gcd
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
name='spliterrors'
def splits(n):
    return [(i,j,n-i-j) for i in range(n+1) for j in range(n-i+1)]
def design(n,k):
    assert 0<k<n and gcd(n,k)==1
    # Signed row counts with denominator 3n. The three vertex weights center the expression.
    D=Counter()
    for j in range(n):
        if j<=n-k:
            D[k,j,n-k-j]+=3
            if j<n-k:D[0,j+k,n-k-j]-=3
        else:
            D[k,0,n-k]+=3
            D[n-j,j,0]+=3
            D[n-j,j+k-n,n-k]-=3
    for v in [(n,0,0),(0,n,0),(0,0,n)]:D[v]-=k
    tallies=np.zeros((3,n+1),dtype=np.int64)
    for key,w in D.items():tallies[np.arange(3),list(key)]+=w
    target=np.zeros_like(tallies)
    target[0,k]=3*n;target[:,n]=-k;target[:,0]=k;target[0,0]-=3*n
    assert np.array_equal(tallies,target) and sum(D.values())==0
    assert sum(max(x,0) for x in D.values())==3*(n+k-1)
    return D
def deviations(n,k):
    # Place values in order of the cycle. All numbers here are integer multiples of 1/n.
    rotation=np.zeros(n+1,dtype=np.int64)
    for a in range(n):rotation[(a*k)%n]=a
    V=np.tile(np.arange(n+1)-rotation,(3,1))
    V[:,n]=0
    V[0,1:n]+=n
    S=[sum(V[i,j] for i,j in enumerate(q)) for q in splits(n)]
    assert min(S)==0 and max(S)==n and V[0,k]==n+k-1
    return V
def constraints(n,omit=False):
    # Independent optimization. Keep all three functions distinct.
    t=splits(n)
    if omit:t=[q for q in t if q[0]!=7]
    k=3*n+1;A=np.zeros((len(t),k))
    for h,l in enumerate(t):
        for i,j in enumerate(l):
            if j:A[h,i*n+j-1]=1.
    A[:,-1]=-1.
    v=np.zeros(k);v[n-1::n]=1.
    # Reject unphysical offsets beyond +/- 3, to give a finite broken-control optimum.
    return dict(A_eq=[v],b_eq=[0.],A_ub=csr_matrix(np.r_[A,-A]),b_ub=np.r_[np.ones(len(t)),np.zeros(len(t))],
                bounds=(-3.,3.),method='highs')
def check():
    A=[];B=[];C=[];E=[]
    for n in [2,3,4,5,6,7,8,9,10,11,12,14,17,23]:
        kwargs=constraints(n)
        for k in range(1,n+1):
            c=np.zeros(3*n+1);c[k-1]=-1
            r=linprog(c,**kwargs);assert r.success
            f=gcd(n,k);b=n//f;a=k//f
            target=(b+a-1)/b if a<b else 2/3
            assert abs(-r.fun-target)<1e-9
            rows=None
            if a<b:
                D=design(b,a);V=deviations(b,a);rows=sum(w!=0 for w in D.values())
                values=np.array([np.interp(np.arange(n+1)/f,np.arange(b+1),v/b) for v in V])
                sums=np.array([sum(values[i,l] for i,l in enumerate(y)) for y in splits(n)])
                assert abs(np.ptp(sums)-1)<1e-11 and abs(values[0,k]-target)<1e-10
            A.append(dict(grid=n,position=k,denominator=b,coefficient=target,LP=-r.fun,
                          difference=-r.fun-target,witness_rows=rows))
    for n in range(2,38):
        for k in range(1,n):
            if gcd(n,k)==1:design(n,k);deviations(n,k)
    n=10;k=7;D=design(n,k);V=deviations(n,k)
    for x,w in sorted(D.items()):
        if w:B.append(dict(first=x[0],second=x[1],third=x[2],signed_count=w,
                          plus=max(w,0)/48,minus=max(-w,0)/48))
    x=np.arange(n+1)/n
    for span in [.0,.005,-.005,.01,-.01]:
        f=x[None,:]/3+span*V/n
        assert np.diff(f,axis=1).min()>=0
        for j in range(n+1):
            C.append(dict(span=span,x=x[j],f0=f[0,j],f1=f[1,j],f2=f[2,j]))
    r=linprog(-np.eye(3*n+1)[k-1],**constraints(n,True))
    assert abs(r.fun+3)<1.e-9
    # Endpoint leakage, omitted target and between-node pulse.
    for tag,fn in [('endpoint',lambda x: .002+(1-.012)*x/3),
                   ('omitted',lambda x:x/3+.009*(x==.7)),
                   ('between',lambda x:x/3+.006*max(0,1-abs(x-.75)/.05))]:
        S=[fn(i/n)+(j+l)/n/3 if tag!='endpoint' else fn(i/n)+fn(j/n)+fn(l/n)
            for i,j,l in splits(n) if tag!='omitted' or i!=7]
        E.append(dict(control=tag,visible_range=np.ptp(S),target_error=fn(.7)-.7/3,
                   between_error=fn(.75)-.75/3,zero=fn(0),full=fn(1)))
    save(name+'-data',A);save(name+'-weights',B);save(name+'-trials',C);save(name+'-broken',E)
    return A,V
def chart(A,V):
    fig,(a,b)=figure(name,'Finite comparisons put an exact price on an error in the probability law',(11.25,4.2))
    X=[t for t in A if t['grid'] in [10,23] and t['position']<t['grid']]
    for n,c,z in [(23,gray,18),(10,blue,36)]:
        R=[v for v in X if v['grid']==n]
        a.scatter([v['position']/n for v in R],[v['LP'] for v in R],label=f'{n} steps',color=c,s=z)
    a.plot([0,1],[1,2],color=gray,ls=':',lw=1)
    a.annotate('70/30 gives 1.6',xy=(.7,1.6),xytext=(.1,1.79),arrowprops={'arrowstyle':'->','color':gray})
    a.set(xlabel='Target squared projection',ylabel='Largest error / total spread',title='Independent maximization')
    a.legend(fontsize=8,loc='lower right')
    for v,c,l in zip(V[:2],[orange,blue],['tag 1','tags 2 and 3']):
        b.plot(np.arange(11)/10,v/10,'-o',ms=4,color=c,label=l)
    b.axhline(0,color=gray,lw=.7)
    b.set(xlabel='Squared projection',ylabel='Signed error / total spread',title='A response that attains the 70/30 bound')
    b.legend(fontsize=8)
    for ax in [a,b]:ax.grid(alpha=.17)
    finish(fig,name)
if __name__=='__main__':chart(*check())
