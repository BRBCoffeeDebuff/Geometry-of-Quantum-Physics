"""Independent phase cycling before and after exchanging two supplies."""
from common import np,save,figure,finish,blue,orange,green,gray
name='swapsupply'
rng=np.random.default_rng(76015)
I=np.eye(3)
w=np.array([2.,-1.,2.])/3
Z=np.diag([1.,1.,-1.])
a,b=np.indices((3,3)).reshape(2,-1)


def P(v):
    return np.outer(v,v.conj())


W=P(w)
V=np.column_stack([np.kron(I[i],I[2-i]) for i in range(3)])
swap=np.eye(81).reshape((3,)*8).swapaxes(1,3).reshape(81,81)
H=np.diag(np.indices((3,)*4).sum(0).ravel())
assert np.linalg.norm(H@swap-swap@H)<1.e-10
assert np.linalg.norm(swap.T@swap-np.eye(81))<1.e-10


def cross(rho,tau):
    pair=swap@np.kron(rho,tau)@swap.T
    read=np.einsum('ikjk->ij',pair.reshape((9,)*4))
    expected=np.kron(np.einsum('iaja->ij',rho.reshape((3,)*4)),
                     np.einsum('iaib->ab',tau.reshape((3,)*4)))
    assert np.linalg.norm(read-expected)<1.e-10
    return read


def grid(rho,F,n):
    angles=2*np.pi*np.arange(n)/n
    t,s=np.meshgrid(angles,angles,indexing='ij')
    q=np.exp(-1j*(t[:,:,None]*a+s[:,:,None]*b))
    y=np.einsum('ija,ab,ijb,ba->ij',q,rho,q.conj(),F)
    assert abs(y.imag).max()<1.e-10
    return np.clip(y.real,0,1)


def exact(rho,F):
    C=np.zeros((5,5),complex)
    for i,j in np.ndindex(9,9):
        C[(a[i]-a[j])%5,(b[i]-b[j])%5]+=rho[i,j]*F[j,i]
    return C


def analyzer(rho):
    return np.einsum('iaja->ij',rho.reshape((3,)*4))


def show(tag,rho,F):
    C=exact(rho,F)
    err=0.
    for n in [5,9,17]:
        before=grid(rho,F,n)
        A=np.fft.ifft2(before)
        for i,j in np.ndindex(5,5):
            err=max(err,abs(A[i-2,j-2]-C[i-2,j-2]))
    assert err<1.e-10
    prob=grid(rho,F,4)[:,0]
    D=prob@[1,-1,1,-1]/4
    assert abs(D-2*C[2].sum().real)<1.e-10
    return dict(case=tag,real20=C[2,0].real,real2m2=C[2,-2].real,
                outer=2*abs(analyzer(rho)[0,2]),signal=D,err=err)


flag=[np.kron(P(u),P(I[i])) for i,u in enumerate([w,Z@w])]
rho=sum(flag)/2
F=sum(flag)
ref=np.kron(W,np.diag([.5,.5,0]))
G=np.kron(W,I)
rel=V@W@V.T
assert np.max(abs(exact(rho,F)-exact(ref,G)))<1.e-10
assert abs(analyzer(rho)[0,2])<1.e-10
hidden=swap@sum(np.kron(s,s) for s in flag)@swap.T/2
hidden=np.einsum('ikjk->ij',hidden.reshape((9,)*4))
assert np.allclose(hidden,rho)
cases=[('local',ref,G),('joint fixed total',rel,rel),('flagged',rho,F)]
data=[]
for tag,X,E in cases:
    data.append(show(tag,X,E))
    data.append(show(tag+' exchanged',cross(X,X),E))
data.append(show('common flags exchanged',hidden,F))
data.append(show('blind',ref,np.eye(9)/2))
data.append(show('quadrature',np.kron(P(w*np.array([1.,1.,1j])),P(I[0])),G))
save(name+'-data',data)
# Check the bound for random binary effects on an exchanged pair.
rows=[]
for i in range(400):
    states=[]
    for k in [1+i%5,1+i%7]:
        z=rng.normal(size=(9,k))+1j*rng.normal(size=(9,k))
        states.append(z@z.conj().T/np.linalg.norm(z)**2)
    X=cross(*states)
    B,_=np.linalg.qr(rng.normal(size=(9,9))+1j*rng.normal(size=(9,9)))
    B=B[:,:1+i%8]
    E=B@B.conj().T
    # Both rotated quadratures and the norm bound.
    c=exact(X,E)[2].sum()
    p=grid(X,E,8)[:,0]
    quadrature=np.array([p[k::2]@[1,-1,1,-1]/4 for k in [0,1]])
    assert np.linalg.norm(quadrature-2*np.array([c.real,c.imag]))<1.e-10
    lim=2*abs(analyzer(X)[2,0])
    assert 4*abs(c)<=lim+1.e-10
    rows.append(dict(i=i,actual=lim,lower=4*abs(c),certified=2*abs(quadrature[0])))
save(name+'-check',rows)
mesh=[]
for tag,X,E in cases:
    Y=grid(X,E,17)
    for i,j in np.ndindex(17,17):
        mesh.append(dict(case=tag,i=i,j=j,p=Y[i,j]))
save(name+'-mesh',mesh)
n,N=200,20000
cut=.01+np.sqrt(np.log(1000)/(8*n))
trials=[]
for tag,X,E in [('ideal',ref,G),('independent flags',cross(rho,rho),F),
                ('shared flags',hidden,F),('joint after swap',cross(rel,rel),rel),
                ('blind',ref,np.eye(9)/2),('phase leak',np.eye(9)/9,np.eye(9)/2)]:
    prob=grid(X,E,4)[:,0]
    if tag=='phase leak':prob=np.array([.9,.1,.9,.1])
    for bias in [0.,.01]:
        s=np.array([1,-1,1,-1])
        sign=-1 if prob@s>.5 else 1
        y=rng.binomial(n,np.clip(prob+bias*sign*s,0,1),(N,4))
        D=y@s/(4*n)
        trials.append(dict(law=tag,bias=bias,N=N,cut=cut,mean=D.mean(),reject=(D>cut).sum()))
save(name+'-trials',trials)
fig,(l,r)=figure(name,'A complete phase scan can still miss a hidden correlation',(11.9,4.4))
theta=np.linspace(0,2*np.pi,181)
def wave(X,E):
    U=np.exp(-1j*theta[:,None]*a)
    return np.einsum('ia,ab,ib,ba->i',U,X,U.conj(),E).real


for ax,title,use in [(l,'Original partners',False),(r,'Supplies exchanged between independent pairs',True)]:
    for tag,X,E,col,style in [('Local',ref,G,blue,'-'),('Hidden flag',rho,F,orange,'--'),
                              ('Fixed total',rel,rel,green,':')]:
        ax.plot(theta/(2*np.pi),wave(cross(X,X) if use else X,E),color=col,
                ls=style,lw=2.5,label=tag)
    ax.set(xlabel='Memory phase in turns, supply held fixed',ylabel='Middle probability',
           title=title,ylim=(-.025,1.08),xticks=[0,.25,.5,.75,1])
l.text(.5,.68,'All three curves coincide',ha='center')
r.legend(loc='center',bbox_to_anchor=(.5,.73),fontsize=9)
finish(fig,name)
