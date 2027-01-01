"""Compare all eight path and Walsh output records, then optimize two analyzer costs."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import hadamard,dft
from scipy.optimize import linprog
from itertools import permutations
rng=np.random.default_rng(77026)
name='priceofquiet'
tol=1e-9
def haar(n):
    q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q*(np.diag(r)/abs(np.diag(r)))
def marks(a):
    return abs(a)**2 >= 1-1e-12
def candidate(x,y):
    z=np.vdot(x,y)
    b=y if abs(z)<1e-15 else y*z.conjugate()/abs(z)
    return (x+b)/(1+abs(z))
d=8
H=hadamard(d)/np.sqrt(d)
I=np.eye(d)
r=np.ones(d)/np.sqrt(d)
X=np.array([candidate(x,r) for x in I])
E=np.linalg.norm(X[0])**2
direct=abs(X)**2
assert np.array_equal(marks(X),I.astype(bool))
representation=[dict(path=j,field=X[0,j],direct=direct[0,j],check_at_zero=abs((H@X[0])[j])**2) for j in range(d)]
save(name+'-data',representation)
records=[]
for rev in [1,-1]:
    for target in range(8):
        U=H@(np.diag(hadamard(d)[target]*rev))
        classical=X@U.T
        target_energy=abs(classical[:,target])**2
        outside=np.sum(abs(classical)**2,axis=1)-target_energy
        quantum=abs(U@r)**2
        assert max(abs(target_energy-1))<tol
        assert np.array_equal(marks(classical),np.tile(I[target],(8,1)))
        assert max(abs(quantum-marks(classical).mean(axis=0)))<tol
        records.append(dict(reversal=rev,target=target,incident=E,paid=1.,
                 missing=outside.mean(),largest_unreported=np.max(abs(np.delete(classical,target,axis=1))**2),
                 quantum_target=quantum[target],coincidences=np.sum(marks(classical).sum(axis=1)>1)))
save(name+'-patterns',records)
# Full branch laws using statuses 0=blank, 1..8=reported port. Add common later noise.
laws=[]
for delivery,reading in [(1.,1.),(.60,.79)]:
    for k in range(-1,d):
        transform=I if k==-1 else H@np.diag(hadamard(8)[k])
        delivered=X@transform.T
        flag=marks(delivered)
        ref=abs(transform@r)**2
        law=np.zeros((d+1,2))
        for j in range(8):
            port=np.flatnonzero(flag[j])
            assert len(port)==1
            meter=int(k>=0 and abs(delivered[j,k])**2>1e-12)
            law[port[0]+1,meter]+=delivery*reading/8
            law[0,meter]+=delivery*(1-reading)/8
        law[0,0]+=1-delivery
        target=np.zeros_like(law)
        target[1:,int(k>=0)]=delivery*reading*ref
        target[0,int(k>=0)]=delivery*(1-reading)
        target[0,0]+=1-delivery
        assert np.max(abs(law-target))<tol
        laws.append(dict(delivery=delivery,reading=reading,target=k,
            blank_zero=law[0,0],blank_one=law[0,1],marked=law[1:].sum(),tv=.5*abs(law-target).sum()))
save(name+'-laws',laws)
# Spectral lower bound independent of phase alignment in the construction.
checks=[]
for n in (2,3,4,8,16):
    for label,A in [('Fourier',dft(n,scale='sqrtn')),('complex',haar(n))]:
        pairs=0
        err=0
        slack=1
        for i in range(n):
            for j in range(n):
                x=np.eye(n)[:,i]
                y=A[:,j]
                v=candidate(x,y)
                eig=np.linalg.eigvalsh(np.outer(x,x)+np.outer(y,y.conj()))[-1]
                cost=2/eig
                u=A.conj().T@v
                assert np.array_equal(marks(v),np.arange(n)==i)
                assert np.array_equal(marks(u),np.arange(n)==j)
                err=max(err,abs(np.vdot(v,v).real-cost),abs(abs(v[i])**2-1),abs(abs(u[j])**2-1))
                slack=min(slack,1-max(abs(np.delete(v,i))**2),1-max(abs(np.delete(u,j))**2))
                pairs+=1
        assert err<tol
        checks.append(dict(paths=n,case=label,pairs=pairs,error=err,off_target_slack=slack))
save(name+'-checks',checks)
# Doubly stochastic marginal transport, independent exhaustive permutations for the uniform case.
costs=[]
for n in (2,3,4,5,6,7):
    A=haar(n)
    cost=2/(1+abs(A))
    mat=np.vstack([np.kron(np.eye(n),np.ones((1,n))),np.kron(np.ones((1,n)),np.eye(n))])
    opt=linprog(cost.ravel(),A_eq=mat,b_eq=np.full(2*n,1/n),method='highs')
    assert opt.success
    brute=min(sum(cost[i,j] for i,j in enumerate(perm))/n for perm in permutations(range(n)))
    assert abs(brute-opt.fun)<tol
    costs.append(dict(d=n,transport=opt.fun,permutations=brute,independent_uniform=cost.mean()))
save(name+'-transport',costs)
# If the selected rays are shared with the opposite basis, two different labels cannot both be sole marks.
shared=candidate(np.eye(2)[0],np.eye(2)[1])
assert sum(marks(shared))==2
X2=np.array([candidate(np.eye(2)[:,i],hadamard(2)[:,j]/np.sqrt(2)) for i in range(2) for j in range(2)])
Y=np.array([[1,1],[1j,-1j]])/np.sqrt(2)
assert not marks(X2@Y.conj()).any()
save(name+'-controls',[dict(test='same basis contradictory outputs',n=1,min_marks=2,max_marks=2),
     dict(test='third basis complex Y',n=4,min_marks=0,max_marks=0)])
n=262144
k=rng.integers(0,8,n)
on=rng.random(n)<.6
record=rng.random(n)<.79
observed=on&record
samples=[]
for m in [4096,32768,n]:
    freq=np.bincount(k[:m][observed[:m]],minlength=8)/m
    samples.append(dict(launches=m,marks=observed[:m].mean(),expected=.474,
            max_path_error=np.max(abs(freq-.474/8)),wave_mean=on[:m].mean()*E,
            quantum_mean=on[:m].mean(),excess_target=.6*(E-1)))
save(name+'-trials',samples)
fig,(a,b)=figure(name,'Identical marks can hide a larger incoming wave',(11.25,4.06))
z=np.arange(8)
a.bar(z,direct[0],color=[blue]+[orange]*7)
a.axhline(1,ls='--',lw=1.2,c=gray)
a.text(3.5,1.025,'One-unit threshold',ha='center',fontsize=9)
a.text(4,.29,'Seven quiet receivers still get\n0.478 unit between them',ha='center',color=orange,fontsize=10)
a.set(ylim=(0,1.19),xlabel='Receiver',xticks=z,ylabel='Incident action',title='One funded mark on a delivered trial')
u=np.linspace(0,1,201)
b.plot(u,2/(1+u),c=blue)
b.scatter([1/np.sqrt(8)],[E],color=orange,zorder=3)
b.annotate('Eight equal paths',(1/np.sqrt(8),E),xytext=(.47,1.74),fontsize=9,arrowprops=dict(arrowstyle='-',color=gray))
b.axhline(1,color=gray,lw=1,ls='--')
b.set(xlim=(0,1),ylim=(.94,2.06),xlabel='Amplitude overlap of the two selected rays',
      ylabel='Least action needed',title='Cost of funding either analyzer on demand')
finish(fig,name)
