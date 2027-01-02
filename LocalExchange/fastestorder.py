"""91Q. A clock-order bound on single-spare phase programs."""
from common import np, save, figure, finish, blue, green, orange, gray
from math import isqrt
from itertools import permutations
from scipy.linalg import dft,hadamard
from scipy.optimize import brentq
name="fastestorder"
rng=np.random.default_rng(91017)
V=1-(1+1/np.sqrt(2))**2/4
D=10**9
a=426776695


def cost(q,n):
    # Upward bound in units 1/D^2, including exact squares.
    return max(0,1+isqrt((D*D*q)//n)-a)**2


def baseline(qs,n):
    return a*a+sum(cost(q,n) for q in qs)


def ceiling(n):
    # Supremum for integer triples in the only difficult regime.
    q=[cost(i,n) for i in range(n+1)]
    best=-1
    arg=(0,0,0,0)
    for j in range(435*n//1000+1,n//2+1):
        d=n-2*j
        for k in range(n//4+1,n//3+1):
            if 2*(2*k-j)**2>d*(n-j):
                continue
            for l in range(n//4,0,-1):
                if 4*max(k+l-j,0)**2>d*(d+2*k-2*l):
                    continue
                b=0 if 100*l>=23*n else min(l,n//5)
                value=a*a+q[j]+q[k]+q[l]+q[b]
                if value>best:
                    best=value
                    arg=(j,k,l,b)
                if b:
                    break
    return best,arg


def cover(m):
    # Enclose two continuous variables by boxes of side 1/m.
    assert m%1000==0
    q=[cost(i,m) for i in range(m+1)]
    best=0
    small=0
    count=0
    for j in range(435*m//1000,m//2):
        d=m//2-j
        last=min(m//3,(j+1+isqrt(d*(m-j)))//2)
        for k in range(m//4,last+1):
            # (l+k-j-1)^2 <= d(d+k+1-l) when left base is positive.
            top=(2*(j+1-k)-d+isqrt(5*d*d+4*d*(2*k-j)))//2
            l=min(top+1,m//4)
            assert l>=0
            common=a*a+q[j+1]+q[k+1]
            best=max(best,common+q[l])
            small=max(small,common+q[min(l,23*m//100)]+q[m//5])
            count+=1
    val=max(best,small)
    return dict(mesh=m,boxes=count,large_s=best/D**2,small_s=small/D**2,
                numerator=val,denominator=D**2,upper=val/D**2)


assert max(baseline([1305,1000,750,600],3000),
           baseline([50,25,23,20],100))<27144660*10**10
grid=[cover(m) for m in [1000,2000,5000,10000,20000]]
assert grid[-1]['numerator']<2718*10**14
save(name+'-cover',grid)
cert=[]
for n in range(4,257):
    z,(j,k,l,b)=ceiling(n)
    good=z<27144660*10**10
    if n<240:
        assert good
    cert.append(dict(n=n,candidate=int(z>=0),r_count=j,t_count=k,s_count=l,
                     fourth_cap=b,upper_hard_case=max(0,z)/D**2,
                     numerator=max(0,z),denominator=D**2,certified=int(good)))
save(name+'-integer',cert)


def value(lengths):
    r=np.sqrt(np.array(lengths)/n)
    t=brentq(lambda x:np.sum(np.maximum(0,r/x-1))-1,1.e-8,1)
    p=np.maximum(0,1-t/r)
    return p@(r*r),p


def sorted_lengths(U):
    rel=U[:,1:]/U[:,:1]
    bad=abs(rel-rel[-1])>1.e-8
    return np.sort(n-np.max(bad*np.arange(1,n+1)[:,None],axis=0))[::-1]


results=[]
for n in (4,8,12,16,32,64):
    F=dft(n)
    order=sorted(range(n),key=lambda x:(x%2==0,x%4==0))
    cases=[('natural Fourier',F),('ordered Fourier',F[order])]
    if n!=12:
        cases.append(('binary',hadamard(n)))
    if n==8:
        H=hadamard(4)
        A=np.diag(np.exp(2j*np.pi*np.sqrt(2)*np.arange(4)))@H
        W=np.block([[H,A],[H,-A]])
        cases.append(('deformed',W))
    for tag,U in cases:
        assert np.max(abs(U.conj().T@U-n*np.eye(n)))<1e-8
        for j in range(20):
            X=U if j==0 else U[rng.permutation(n)]
            lengths=sorted_lengths(X)
            v,p=value(lengths)
            assert v<=V+1e-8
            if not j and tag in ('binary','ordered Fourier'):
                assert abs(v-V)<1e-8
            results.append(dict(n=n,family=tag,trial=j,score=v,mean=n-v*n/(n-1),
                                lengths=' '.join(map(str,lengths))))
save(name+'-data',results)

n=8
allorders=[]
for label,U in [('Fourier',dft(n)),('binary',hadamard(n)),('deformed',W)]:
    freq={}
    for perm in permutations(range(n)):
        ls=tuple(sorted_lengths(U[list(perm)]))
        freq[ls]=freq.get(ls,0)+1
    for ls,num in sorted(freq.items()):
        v,p=value(ls)
        assert v<=V+1e-8
        allorders.append(dict(family=label,count=num,lengths=' '.join(map(str,ls)),
                              score=v,mean=8-v*8/7))
save(name+'-all',allorders)

N=50000
crit=.01+14*np.sqrt(np.log(400)/(2*N))
power=[]
for eta in [1,.95,.9,.8,.75,.5]:
    saved=[]
    for order in [range(8),[1,3,5,7,2,6,0,4]]:
        lengths=sorted_lengths(dft(n)[list(order)])
        val,p=value(lengths)
        prob=eta*p/7
        saved.append(rng.multinomial(N,np.r_[prob,1-sum(prob)],size=25000)[:,:7]@lengths/N)
    gaps=saved[1]-saved[0]
    reject=gaps>crit
    power.append(dict(N_per_arm=N,eta=eta,expected=eta*(8*V/7-.125),threshold=crit,
                      sample=gaps.mean(),power=reject.mean(),mc_se=reject.std()/np.sqrt(len(reject))))
save(name+'-power',power)
fig,(ax,bx)=figure(name,'Reordering the same eight slots changes the wait',(10.5,3.85))
for i,(family,col) in enumerate(zip(['Fourier','binary','deformed'],[blue,green,orange])):
    data=[r for r in allorders if r['family']==family]
    ax.scatter([r['mean'] for r in data],[2-i]*len(data),s=[r['count']/75 for r in data],
               color=col,alpha=.86)
ax.set(yticks=[0,1,2],yticklabels=['Deformed','Signs','Fourier'],
       xlabel='Mean answer slot',xlim=(7.66,7.91),ylim=(-.5,2.5),title='Circle area counts slot orders')
ix=np.arange(len(grid))
bx.plot(ix,[r['upper'] for r in grid],color=blue,marker='o',label='Upper certificate')
bx.axhline(V,ls='--',color=green,label='Achieved')
bx.set(xticks=ix,xticklabels=[str(r['mesh']) for r in grid],xlabel='Subdivisions per unit',
       ylabel='Normalized saving',title='Any number of slots and phases')
bx.ticklabel_format(axis='y',useOffset=False)
bx.legend(fontsize=8)
finish(fig,name)
