"""A coherent comparison followed by a separate sequential measurement."""
from common import np,save,figure,finish,blue,orange,green,gray
name='reflectedbins'
rng=np.random.default_rng(76011)


def frame(d,mix=1):
    s=np.ones(d)/np.sqrt(d)
    P=np.array([np.diag(z) for z in np.eye(d)])
    T=2*np.outer(s,s)-np.eye(d)
    U=np.kron(T,np.eye(mix))
    X=np.kron(P,np.eye(mix))
    rho=np.kron(s[:,None],np.diag(np.sqrt(np.arange(1,mix+1)/(mix*(mix+1)/2))))
    return X,U@X@U.T,rho


def power(A,p):
    s,U=np.linalg.eigh(A)
    return (U*s**p)@U.conj().T


def rnd(n,d):
    X=rng.normal(size=(d,n,n))+1j*rng.normal(size=(d,n,n))
    E=X@X.swapaxes(1,2).conj()
    S=power(E.sum(0),-.5)
    return np.array([power(S@e@S,.5) for e in E])


def soft(P,t):
    return np.sqrt(1-t+t/len(P))*P+np.sqrt(t/len(P))*(np.eye(P.shape[1])-P)


def test(A,B,Z,tag,extra=0.,trusted=True):
    # Z denotes a purification matrix, with physical index first.
    d=len(A)
    a=A@Z
    b=B@Z
    p=np.linalg.norm(a,axis=(1,2))**2
    q=np.linalg.norm(b,axis=(1,2))**2
    assert np.isclose(sum(p),1) and np.isclose(sum(q),1)
    R=(a+b)-2*Z/d
    phi=np.array([[1,1],[1,-1]])/np.sqrt(2)
    path=np.stack([a,b])/np.sqrt(2)
    h=np.linalg.norm(np.einsum('ij,jklm->iklm',phi,path)[1])**2
    gap=1-1/d-h
    U=np.vdot(Z,(A+B).sum(0)@Z).real-2.
    # Sequential Born probabilities computed from density matrices.
    state=Z@Z.conj().T
    after=A@state@A.conj().transpose(0,2,1)
    effects=B.conj().transpose(0,2,1)@B
    joint=np.einsum('iab,jba->ij',after,effects).real
    assert abs(joint.sum()-1)<1.e-9 and joint.min()>-1.e-10
    eq=np.trace(joint)
    proxy=(2/d-np.eye(d))**2*q
    g=np.linalg.norm(np.sqrt(np.maximum(joint,0))-np.sqrt(proxy))
    if trusted:
        assert min(gap,U)>-1.e-9
        assert abs(gap-(np.linalg.norm(R)**2/4+U/d))<1.e-9
        assert g*g<=(4+2*d)*gap+1.e-9
        if tag in ['exact','biased bit','unused']:
            assert abs(gap)<1.e-11
            assert abs(eq-(1-2/d)**2)<1.e-9
            if d>2:assert np.max(abs(joint-proxy))+np.max(abs(q-1/d))<1.e-9
    return dict(case=tag,d=d,dimension=A.shape[1],parameter=extra,minus=h,
                gap=gap,unsharp=U if trusted else np.nan,
                same=eq,root_distance=g,conditional_bound=np.sqrt((4+2*d)*max(0,gap)))


data=[]
scan=[]
trans=[]
for d in [2,3,4,7]:
    for m in [1,2]:
        P,Q,Z=frame(d,m)
        data.append(test(P,Q,Z,'exact',m))
        if m==1:
            for i in range(d):
                for j in range(d):
                    val=np.linalg.norm(Q[j]@P[i]@Z)**2
                    trans.append(dict(d=d,i=i,j=j,joint=val,conditional=d*val))
        if d==2:
            data.append(test(P,P[::-1],np.eye(2*m)[:,:1],'biased bit',m))
        for i in range(50):
            n=d*m
            z=rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
            z/=np.linalg.norm(z)
            data.append(test(rnd(n,d),rnd(n,d),z,'unsharp',i))
    P,Q,Z=frame(d)
    # Unused extra space with arbitrary effects on one extra direction.
    P1=np.zeros((d,d+1,d+1))
    Q1=P1.copy()
    P1[:,:d,:d],Q1[:,:d,:d]=P,Q
    P1[:,-1,-1]=1/np.sqrt(d)
    Q1[0,-1,-1]=1
    data.append(test(P1,Q1,np.vstack([Z,[[0.]]]),'unused'))
    for t in np.unique(np.r_[np.linspace(0,1,81),np.geomspace(1.e-6,.01,49)]):
        R=np.eye(d)
        c,s=np.cos(t),np.sin(t)
        R[:2,:2]=[[c,-s],[s,c]]
        scan.append(test(P,R@Q@R.T,Z,'turn',t))
        scan.append(test(soft(P,t),soft(Q,t),Z,'soft',t))
save(name+'-data',data)
save(name+'-joint',trans)
save(name+'-scan',scan)
P,Q,Z=frame(3)
fakes=[test(P,-P,Z,'sign reversal',trusted=False)]
angle=np.arccos(-1/3)
fakes.append(test(P,np.exp(1j*angle)*P,Z,'common phase',trusted=False))
# Different unitary (cyclic permutation) applied after each first label.
unitary=np.roll(np.eye(3),1,axis=0)
change=np.array([np.linalg.matrix_power(unitary,j)@a for j,a in enumerate(P)])
fakes.append(test(change,Q,Z,'conditional operation',trusted=False))
# Wrong coherent label map, with frequencies unchanged.
fakes.append(test(P,np.roll(Q,1,axis=0),Z,'wrong bin order'))
save(name+'-controls',fakes)

n,m=200000,5000
sys=.002
alpha=.001
e=np.sqrt(np.log(1/alpha)/(2*n))+sys
f=np.sqrt(np.log(1/alpha)/(2*m))+sys
N=20000
trials=[]
for tag,h,re in [('reflected',2/3,1/9),('adverse true',2/3+sys,1/9+sys),
                 ('false phase',2/3,1.),('adverse phase',2/3-sys,1.-sys)]:
    observed=rng.binomial(n,h,N)/n
    same=rng.binomial(m,re,N)/m
    upper=np.minimum(1,(1/3+np.sqrt(10*np.maximum(0,2/3-observed+e)))**2)
    reject=(same-f>upper)|(observed-e>2/3)
    trials.append(dict(case=tag,N=N,n=n,m=m,rejections=sum(reject),
                       median_upper=np.median(upper),median_lower=np.median(same-f)))
save(name+'-trials',trials)
fig,(l,r)=figure(name,'One interference reading predicts a different experiment',(11.7,4.32))
t=np.array([z['conditional'] for z in trans if z['d']==3]).reshape(3,3)
l.imshow(t,cmap='Blues',vmin=0,vmax=.55)
for i,j in np.ndindex(3,3):
    l.text(j,i,'1/9' if i==j else '4/9',ha='center',va='center',fontsize=14,
           color='white' if i!=j else gray)
l.set(xticks=range(3),xticklabels=['1','2','3'],yticks=range(3),yticklabels=['1','2','3'],
      xlabel='Second reading',ylabel='First reading',title='At the maximum, each row is fixed')
x=np.linspace(.61,2/3,251)
r.fill_between(x,np.maximum(0,1/3-np.sqrt(10*(2/3-x)))**2,
               np.minimum(1,(1/3+np.sqrt(10*(2/3-x)))**2),
               color=blue,alpha=.11,label='Allowed by the bound')
for tag,col,caption in [('turn',blue,'Rotated basis'),('soft',green,'Unsharp labels')]:
    v=[z for z in scan if z['d']==3 and z['case']==tag and z['minus']>=.61]
    r.plot([z['minus'] for z in v],[z['same'] for z in v],'.',color=col,label=caption)
r.scatter([2/3],[1],color=orange,s=60,marker='x',lw=2,label='Hidden phase')
r.scatter([2/3],[1/9],color=blue,s=55,label='Reflection')
r.set(xlim=(.609,.67),ylim=(-.03,1.05),xlabel='Fraction at the minus exit',
      ylabel='Chance of matching labels',title='The same interference can be faked')
r.legend(fontsize=8,loc='center right',bbox_to_anchor=(1.01,.67))
finish(fig,name)
