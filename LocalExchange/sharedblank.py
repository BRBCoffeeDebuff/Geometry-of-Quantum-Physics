"""66B. Terminal marks under sequential activation of a shared blank."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
rng=np.random.default_rng(66002)


def contact(h,j):
    n=len(h)
    L=np.zeros((3*n,3*n))
    for i,rate in enumerate(h):
        k=i+j*n
        L[i,k]=rate
        L[k,i]=3*rate
    return expm(L-np.diag(L.sum(axis=1)))


def equalize(n,i,j):
    L=np.zeros((3*n,3*n))
    L[i,j]=L[j,i]=2.
    L[i,i]=L[j,j]=-2.
    return expm(L)


def experiment(A,B,weights=None,verify=True):
    n=len(A)//3
    p=np.r_[np.ones(n) if weights is None else weights,np.zeros(2*n)]
    p=p/p.sum()
    pi=np.repeat([3.,1.,1.],n)
    Ar=A.T*pi[None,:]/pi[:,None]
    Br=B.T*pi[None,:]/pi[:,None]
    def read(P):
        return (p@P).reshape(3,n).sum(axis=1)
    blank,x,y=read(Ar@B)
    blank_r,z,t=read(Br@A)
    a,b=read(A)[1],read(B)[2]
    v=A[:n,n:2*n].sum(axis=1)
    w=B[:n,2*n:].sum(axis=1)
    ov=p[:n]@(v*w)
    if verify:
        assert max(abs(np.r_[x-a,t-b,y-b+ov,z-a+ov,blank-blank_r]))<1.e-10
        assert abs(Ar.sum(axis=1)-1).max()<1.e-10 and abs(Br.sum(axis=1)-1).max()<1.e-10
    return dict(soloA=a,soloB=b,blank=blank,AB_A=x,AB_B=y,BA_A=z,BA_B=t,
                overlap=ov,penalty=x-z,imbalance=blank-blank_r)

rows=[]
for p in np.linspace(0,1,101):
    a,b=np.array([p,1-p])*1.6+.02
    out=experiment(contact([a],1),contact([b],2))
    assert abs(out['penalty']-np.prod(-np.expm1(-4*np.array([a,b]))/4))<1.e-10
    rows.append(dict(p=p,**out))
save('sharedblank-data',rows)
checks=[]
for _ in range(180):
    n=int(rng.integers(2,10))
    A,B=[contact(rng.uniform(0,1,n),j) for j in [1,2]]
    U,V=[equalize(n,*rng.choice(n,2,replace=False)) for j in range(2)]
    X,Y=U@A,B@V
    out=experiment(X,Y)
    # Physically run the reversed sequence, independently of the weighted adjoint.
    p=np.r_[np.ones(n)/n,np.zeros(2*n)]
    reversed_B=(p@A@U@Y)[2*n:].sum()
    assert abs(out['AB_B']-reversed_B)<1.e-10
    checks.append(dict(size=n,**out))
save('sharedblank-check',checks)
a,b=1.14,.50
A=contact([a,0],1)
B=contact([b,0],2)
D=contact([0,b],2)
U=equalize(2,0,1)
J=np.eye(6)[[1,0,2,3,4,5]]
controls=[]
for case,X,Y,weights,valid in [
    ('aligned',A,B,None,True),
    ('disjoint',A,D,None,True),
    ('overlap',contact([a,.2],1),contact([.3,b],2),None,True),
    ('hidden mixing',U@A,B,None,True),
    ('permutation first',J@A,B,None,True),
    ('biased blank',U@A,B,np.array([.95,.05]),False),
    ('unprotected',A@contact([.02,.02],2),B,None,False)]:
    d=experiment(X,Y,weights,valid)
    n=len(X)//3
    p=np.r_[np.ones(n) if weights is None else weights,np.zeros(2*n)]
    obs=(p@X@Y)[2*n:].sum()/p.sum()
    controls.append(dict(case=case,**d,forward_B=obs))
save('sharedblank-controls',controls)
assert controls[0]['penalty']>.01 and abs(controls[1]['penalty'])<1.e-10
assert abs(controls[-2]['imbalance'])>.01 and abs(controls[-1]['overlap']-controls[-1]['penalty'])>1.e-5
trial=[]
for lab,i,j in [('AB','AB_A','AB_B'),('BA','BA_A','BA_B')]:
    z=rows[70]
    v=rng.multinomial(150000,[z[i],z[j],z['blank']])/150000
    trial.append(dict(order=lab,A=v[0],B=v[1],none=v[2],theory_A=z[i],theory_B=z[j]))
assert abs(trial[0]['A']-trial[1]['A'])>.025
save('sharedblank-trials',trial)
fig,(a,b)=figure('sharedblank','A shared blank stops double marks but the earlier pulse has an advantage')
x=[r['p'] for r in rows]
for key,col,lab in [('AB_A',blue,'A first'),('BA_A',orange,'A second'),('penalty',green,'Difference')]:
    a.plot(x,[r[key] for r in rows],lw=2,c=col,label=lab)
a.set(xlabel='Wave fraction sent to A',ylabel='Final probability of A',ylim=(0,.36))
a.legend(fontsize=8,ncol=2)
for i,key in enumerate(['AB_A','BA_A']):
    b.bar(np.arange(4)+.32*i,[r[key] for r in controls[:4]],width=.31,color=[blue,orange][i],label=['A first','A second'][i])
b.set(xticks=np.arange(4)+.16,xticklabels=['Same','Disjoint','Partial','Mixed'],ylabel='Final probability of A',ylim=(0,.265),xlabel='Access to the hidden blank states')
b.legend(fontsize=8)
finish(fig,'sharedblank')
