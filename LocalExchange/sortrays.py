"""Finite two-mode settings with integer bounds on all projection ranks."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import isqrt
from itertools import permutations
from scipy.stats import binom

name='sortrays'
rng=np.random.default_rng(77018)
T=100000
D=1000000
R=982000
# Integer triples below, normalized exactly, define the actual axes.
def axes(m):
    j=np.arange(m)
    z=1-(2*j+1)/m
    phi=np.pi*(3-np.sqrt(5))*j
    r=np.sqrt(1-z*z)
    return np.rint(T*np.column_stack([r*np.cos(phi),r*np.sin(phi),z])).astype(np.int64)
def directions(K):
    # Include faces of positive sign. Negative antipodes are handled in reverse order.
    a=np.arange(-K,K+1,dtype=np.int64)
    x,y=np.meshgrid(a,a)
    base=np.stack([x.ravel(),y.ravel(),np.full(x.size,K)],axis=1)
    assert K<=512
    squares=(base**2).sum(1)
    def trunc(x):
        u=x**2*T*T//squares
        r=np.array([isqrt(int(v)) for v in u],dtype=np.int64)
        assert ((r*r<=u)&(u<(r+1)**2)).all()
        return np.sign(x)*r
    g=np.stack([trunc(x) for x in base.T],axis=1)
    for i in range(3):
        yield np.roll(g,i,axis=1)
def bounds(A,K):
    m=len(A)
    assert (((A*A).sum(1)>=(T-2)**2)&((A*A).sum(1)<=(T+2)**2)).all()
    min_dot=np.full(m,2*T*T,dtype=np.int64)
    separation=np.min(np.sum((A[:,None,:]-A[None,:,:])**2,axis=2)+np.eye(m,dtype=np.int64)*10*T*T)
    sepok=separation>=(T//20+4)**2
    for face in directions(K):
        for start in range(0,len(face),512):
            proj=face[start:start+512]@A.T
            proj.sort(axis=1)
            min_dot=np.minimum(min_dot,proj.min(0))
            min_dot=np.minimum(min_dot,-proj.max(0)[::-1])
    low=(T*T+min_dot)*D//(2*T*T)
    # Covering in fraction, integer approximation, and possible analyzer error.
    budget=(354000+K-1)//K+30+400
    L=np.maximum(0,low-budget)
    joint=L+L[::-1]
    width=D-int(joint.min())
    ok=(joint.min()>=R+210) and sepok and m>=1000
    result=dict(m=m,net=K,integer_radius=budget,raw_width=int(D-(low+low[::-1]).min()),
                max_width=width,min_chord=(np.sqrt(separation)-4)/T,cap_bound=1/m,passes=bool(ok))
    print(result,flush=True)
    return result,L
grid=[]
for m in [256,512,1024,2048]:
    A=axes(m)
    for K in ([16,32,64,128,256] if m==2048 else [16,32,64,128]):
        result,L=bounds(A,K)
        grid.append(result)
        if result['passes']: break
    if result['passes']:break
save(name+'-grid',grid)
assert result['passes']
num=np.clip(R+L-L[::-1],0,2*R)
assert np.all(num+num[::-1]==2*R)
assert np.all((num==0)|(num+197<=2*L))
q=num/(2*R)
save(name+'-data',[dict(rank=j+1,nx=A[j,0],ny=A[j,1],nz=A[j,2],lower=int(L[j]),upper=int(D-L[-1-j]),
                        numerator=num[j],denominator=2*R,fraction=q[j]) for j in range(m)])
V=A/np.linalg.norm(A,axis=1)[:,None]
U=np.sqrt((1+V[:,2])/2)
W=(V[:,0]-1j*V[:,1])/(2*U)
checks=[]
for tag,inp in [('poles',np.eye(2)),('zero fractions',np.column_stack([W,-U])),
                ('uniform fields',rng.normal(size=(4096,2))+1j*rng.normal(size=(4096,2)))]:
    inp=inp/np.linalg.norm(inp,axis=1)[:,None]
    worst=1.
    for start in range(0,len(inp),128):
        u,v=inp[start:start+128].T
        vals=abs(u[:,None]*U+v[:,None]*W)**2
        vals.sort(axis=1)
        margin=np.minimum(vals-L/D,1-L[::-1]/D-vals)
        worst=min(worst,margin.min())
    assert worst>=-1e-12
    checks.append(dict(inputs=tag,n=len(inp),min_slack=worst))
save(name+'-checks',checks)
brute=[]
for j in [2,3,4,5,6,7]:
    perms=np.array(list(permutations(range(j))))
    agreed=0
    for l in range(100):
        u=np.sort(rng.random(j))
        p=np.sort(rng.random(j))
        rho=rng.uniform(.3,1)
        ok=(p>=rho*u)&(1-p>=rho*(1-u))
        exist=np.any(np.all((p>=rho*u[perms])&(1-p>=rho*(1-u[perms])),axis=1))
        assert np.all(ok)==exist
        agreed+=1
    brute.append(dict(n=j,permutations=len(perms),agreed=agreed))
save(name+'-match',brute)
M=np.mean(V[:,2]**2)
x,y=1-.98*np.array([.98,.94])
g,f=1-.5*np.array([.98,.94])
def both(a,b):
    return 1-(1-M)*(a*a+b*b)/2-M*a*b
rates=.01+.99*np.array([.96*(.98*q+.94*(1-q)).mean()]*2+[both(x,y),both(g,f)])
p=.5+(rates[0]+rates[1]-rates[2]-rates[3])/4
n=30000
cut=int(binom.isf(.001,n,.504))+1
trials=[]
for label,a0 in [('null',.504),('nominal',p),('controlled floor',.99*p-.004)]:
    c=rng.binomial(n,a0,50000)
    trials.append(dict(case=label,second=M,n=n,p=a0,cut=cut,reject=binom.sf(cut-1,n,a0),
                       miss=binom.cdf(cut-1,n,a0),synthetic=np.mean(c>=cut)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Rank the output fractions to reduce the number of optical settings',(11.4,4.12))
a.scatter(np.angle(V[:,0]+1j*V[:,1])*180/np.pi,V[:,2],s=4,c=blue)
a.set(xlabel='Azimuth in degrees',ylabel='Height on the sphere',title=f'{m:,} equally likely analyzer axes')
j=np.arange(1,m+1)
b.plot(j,(D-L-L[::-1])/D*100,color=blue,lw=1,label='Guaranteed width')
b.axhline((D-R-210)/D*100,color=orange,ls='--',label='Allowed width')
b.set(xlabel='Rank of output fraction',ylabel='Range in percentage points',
      ylim=(0,max(2.25,1.1*max((D-L-L[::-1])/D*100))),title='Worst case over all incident directions')
b.legend(fontsize=8,loc='lower center')
finish(fig,name)
