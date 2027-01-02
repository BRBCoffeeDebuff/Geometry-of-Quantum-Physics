"""66C. Two contacts with fresh finite thermal ladders, then one read."""
from common import np,save,figure,finish,blue,orange,green,gray
rng=np.random.default_rng(66003)
pi=np.pi
N=32
z=.95
d=5
initial=np.diag([.5,.5,0,0,0]).astype(complex)
rays=np.exp(2j*pi*np.arange(3)/3)
trine=np.column_stack((np.ones(3),rays))/np.sqrt(2)
energies=np.array([0,0,1,1,1])
orders=[(0,1),(1,2),(2,0)]


def unitary(i,v,n):
    U=np.eye(n*d,dtype=complex)
    # Reflect the normalized difference of the two vectors in each energy sector.
    for k in range(1,n):
        ix=[d*k,d*k+1,d*(k-1)+2+i]
        diff=np.r_[v,-1.]
        U[np.ix_(ix,ix)]-=np.outer(diff,diff.conj())
    E=(np.arange(n)[:,None]+energies[None,:]).ravel()
    assert abs(U*E[None,:]-E[:,None]*U).max()<1.e-10
    assert abs(U.conj().T@U-np.eye(d*n)).max()<1.e-10
    return U


def contact(X,U,bath,reverse=False):
    V=U.conj().T if reverse else U
    n=len(bath)
    joint=V@np.kron(np.diag(bath),X)@V.conj().T
    new=joint.reshape(n,d,n,d).trace(axis1=0,axis2=2)
    before=energies@X.diagonal()+np.arange(n)@bath
    after=energies@new.diagonal()+np.arange(n)@joint.reshape(n,d,n,d).trace(axis1=1,axis2=3).diagonal()
    assert abs(before-after)<1.e-10 and abs(np.trace(new)-1)<1.e-10
    return new


def read(n=N,r=z,V=trine,mode='ordinary'):
    bath=r**np.arange(n)
    bath=bath/bath.sum()
    tau=r**energies
    tau=tau/tau.sum()
    eta=1-bath[0]
    ops=[unitary(i,v,n) for i,v in enumerate(V)]
    for i,U in enumerate(ops):
        assert abs(contact(np.diag(tau),U,bath)-np.diag(tau)).max()<1.e-10
        excited=np.diag(energies*0.)
        excited[i+2,i+2]=1.
        assert abs(contact(excited,U,bath)[i+2,i+2]-bath[-1])<1.e-10
    out=[]
    for i,j in orders:
        X=contact(initial,ops[i],bath,True)
        if mode=='dephase':
            X=np.diag(X.diagonal())
        Y=contact(X,ops[j],bath)
        if mode=='unprotected':
            index=np.arange(d)
            index[[2+i,2+j]]=index[[2+j,2+i]]
            Y=Y[np.ix_(index,index)]
        blank=Y.diagonal()[:2].sum().real
        first,second=Y.diagonal()[[2+i,2+j]].real
        overlap=abs(np.vdot(V[i],V[j]))**2
        if mode=='ordinary':
            assert abs(second-eta*(1-eta*overlap)/2)<1.e-10
            assert abs(first-eta/2)<1.e-10
        assert abs(blank+first+second-1)<1.e-10
        out.append(dict(levels=n,ratio=r,i=i+1,j=j+1,eta=eta,lower=1-bath[-1],
                        overlap=overlap,first=first,second=second,blank=blank))
    return out


def avg(rows):
    return np.mean([x['second'] for x in rows])


data=[]
for n in [2,4,6,8,12,16,24,32,48,64]:
    for r in [1/3,.80,.875,.95,.99]:
        data.extend(read(n,r))
save('secondport-data',data)
trials=[]
for label,V,mode in [('trine',trine,'ordinary'),('dephase',trine,'dephase'),
                     ('identical',trine[[0,0,0]],'ordinary'),
                     ('one angle changed',trine[[0,0,2]],'ordinary'),
                     ('relabel first',trine,'unprotected')]:
    out=read(V=V,mode=mode)
    probs=np.mean([[x['first'],x['second'],x['blank']] for x in out],axis=0)
    obs=rng.multinomial(200000,probs)/200000
    trials.append(dict(case=label,expected=probs[1],first=obs[0],second=obs[1],blank=obs[2],
                       reject=int(obs[1]>1/3+.011)))
assert [x['reject'] for x in trials]==[1,0,0,0,1]
save('secondport-trials',trials)

checks=[]
for i in range(201):
    if i<8:
        h=np.array([int(j) for j in f'{i:03b}'])[:,None]
    else:
        h=rng.random((3,int(rng.integers(2,70))))
    scores=(1-h)*np.roll(h,-1,axis=0)
    assert scores.mean(axis=0).max()<=1/3+1.e-12
    checks.append(dict(case=i,states=h.shape[1],score=scores.mean()))
save('secondport-check',checks)
fig,(a,b)=figure('secondport','Three settings and one final mark test the ready state')
for r,col in zip([.8,.875,.95,.99],[gray,orange,green,blue]):
    pts=[row for row in data if row['ratio']==r and row['i']==1]
    a.plot([x['levels'] for x in pts],[x['second'] for x in pts],'.-',lw=2,c=col,label=str(r))
a.axhline(1/3,c=gray,ls='--')
a.set(xlabel='Thermal ladder levels',ylabel='Second port per launch',ylim=(.205,.392))
a.legend(title='Population ratio',fontsize=8,ncol=2,title_fontsize=8)
b.bar([0,1,2,3],[x['expected'] for x in trials[:4]],color=[blue,gray,gray,orange])
b.axhline(1/3,c=gray,ls='--',label='Stochastic ceiling')
b.set(xticks=np.arange(4),xticklabels=['Trine','Dephase','Aligned','Two alike'],ylabel='Second port per launch',ylim=(0,.46))
b.legend(fontsize=8)
finish(fig,'secondport')
