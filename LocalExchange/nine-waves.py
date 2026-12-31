"""How many scalar probabilities exclude a single accepted output at the flat table?"""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import product
rng=np.random.default_rng(614503)
p=1/8
eps=1/72
data,checks,probes=[],[],[]
def hermitian(n):
    A=np.eye(n)
    mats=[np.outer(v,v) for v in A]
    for i in range(n):
        for j in range(i):
            h=np.outer(A[i],A[j])
            mats.extend([(h+h.T)/np.sqrt(2),1j*(h-h.T)/np.sqrt(2)])
    return np.array(mats)
def response(S,E):
    return np.einsum('aij,ji->a',S,E).real
def operators(V):
    return V[:,:,None]*V[:,None,:].conj()
def probeset(phi):
    return np.array([np.r_[np.roll(np.array([0,1,-np.exp(1j*(phi+2*np.pi*j/3))])/np.sqrt(2),i),0]
                     for i in range(3) for j in range(3)])
X=probeset(0)
S=operators(X)
R=S[:,:3,:3]
basis=hermitian(3)
D=np.array([response(R,B) for B in basis]).T
assert np.linalg.norm(D@D.T-(.75*np.eye(9)+.25))<1.e-9
def invert(u):
    W=(4/3)*np.tensordot(u,R,axes=1)-np.eye(3)*sum(u)/3
    T=np.tensordot(np.linalg.solve(D,u),basis,axes=1)
    assert np.linalg.norm(W-T)<1.e-9
    assert abs(np.trace(W@W).real-(3*np.mean(u)**2+12*np.var(u)))<1.e-9
    return W

def smaller(A):
    """Walk down faces while preserving all probabilities and decreasing trace."""
    E=np.eye(4)*p
    while True:
        val,V=np.linalg.eigh(E)
        I=val>1.e-10
        V=V[:,I]
        t=I.sum()
        if t<=2: break
        B=V@hermitian(t)@V.conj().T
        equations=np.array([response(A,b) for b in B]).T
        null=np.linalg.svd(equations,full_matrices=True)[2][-1]
        H=np.tensordot(null,hermitian(t),axes=1)
        if np.trace(H).real>0: H=-H
        inv=1./np.sqrt(val[I])
        edge=np.linalg.eigvalsh(inv[:,None]*H*inv[None,:])[0]
        assert edge<0.
        E=V@(np.diag(val[I])-H/edge)@V.conj().T
    assert val[0]>-1.e-8 and np.trace(E).real<=.5+1.e-8
    # Single physical accepting row, mixed ready state, no hidden output copy.
    z=np.sqrt(val[I])
    total=z.sum()
    prob=z/total
    C=np.concatenate([np.sqrt(total*a)*col.conj() for a,col in zip(z,V.T)])
    assert np.linalg.norm(C)<=1+1.e-8
    observed=np.array([np.vdot(C.conj(),np.kron(np.diag(prob),rho)@C.conj()).real for rho in A])
    err=np.max(abs(observed-p))
    assert err<1.e-8
    return total,err,E

for n in range(1,9):
    for case in ['pure','mixed','repeated']:
        totals,errors=[],[]
        for _ in range(80):
            z=rng.normal(size=(n,4,4))+1j*rng.normal(size=(n,4,4))
            if case=='mixed': A=z@z.conj().transpose(0,2,1)
            else: A=operators(z[:,:,0])
            if case=='repeated': A[:]=A[0]
            A=A/np.trace(A,axis1=1,axis2=2)[:,None,None]
            total,err,E=smaller(A)
            totals.append(total)
            errors.append(err)
        checks.append(dict(settings=n,model=case,max_trace_root=max(totals),max_error=max(errors),omitted=""))
for j in range(9):
    total,err,E=smaller(np.delete(S,j,axis=0))
    checks.append(dict(settings=8,model="remove "+str(j+1),max_trace_root=total,max_error=err,
                       omitted=response(S,E)[j]))
    assert abs(response(S,E)[j]-p)>=eps-1.e-9
    # A second, explicit rank-one solution for all omissions.
    exact=.5*S[j]
    assert np.max(abs(response(np.delete(S,j,axis=0),exact)-p))<1.e-9
    assert abs(response(S,exact)[j]-.5)<1.e-9

# 512 vertices of the closed box. The analytic proof treats the full interior.
patterns=np.array(list(product([-1.,1.],repeat=9)))
for i,sign in enumerate(patterns):
    u=p+eps*sign
    W=invert(u)
    vals=np.linalg.eigvalsh(W)
    assert vals[0]>0.
    cost=np.sqrt(vals).sum()
    bound=np.trace(W).real**1.5/np.linalg.norm(W)
    assert cost>=bound-1.e-9 and bound>=1-1.e-9
    data.append(dict(vertex=i,positive=int((sign>0).sum()),mean=u.mean(),bound=bound,trace_root=cost))
for phi in (.14,np.pi/2,1.7):
    v=probeset(phi)
    assert np.linalg.norm(np.abs(v@v.conj().T)**2-(np.eye(9)*.75+.25))<1.e-8
v=np.array([1,1,1,-1])*np.sqrt(p)
coherent=np.outer(v,v)
# A real-only probe cannot see the imaginary couplings of this rank-two control.
real_only=p*np.kron(np.eye(2),np.array([[1,1j],[-1j,1]]))
Z=rng.normal(size=(100,4))
Z/=np.linalg.norm(Z,axis=1)[:,None]
assert np.max(abs(response(operators(Z),real_only)-p))<1.e-10
results={}
for tag,E in [('flat',p*np.eye(4)),('fourth absent',p*np.diag([1,1,1,0])),
              ('hidden',coherent),('real only',real_only),('boundary',np.diag([1,1,1,0])/9)]:
    u=response(S,E)
    assert np.linalg.norm(invert(u)-E[:3,:3])<1.e-8
    results[tag]=u
    for bias in [0.,.002,-.002]:
        adjusted=np.clip(u+bias,0,1)
        freq=rng.binomial(200000,adjusted,size=(20000,9))/200000
        reject=np.mean(np.max(abs(freq-p),axis=1)+.008<eps)
        probes.append(dict(model=tag,bias=bias,minimum=u.min(),maximum=u.max(),
                           fourth=E[3,3].real,rejection=reject))
    print(tag,np.round(u,4),[row['rejection'] for row in probes[-3:]])

save("nine-waves-data",data)
save("nine-waves-tests",checks)
save("nine-waves-probes",probes)
fig,(a,b)=figure("nine-waves","Three pairs of pulses, three phases per pair",size=(10,4.0))
x=np.arange(9)
a.axhspan(p-eps,p+eps,color=green,alpha=.17,label="All nine must lie inside")
for tag,col,m,offset,title in [('flat',blue,'o',-.12,'Flat response'),('hidden',orange,'x',.12,'Hidden sign')]:
    a.plot(x+offset,results[tag],marker=m,color=col,ls='none',label=title)
a.set(xticks=[1,4,7],xticklabels=["2 and 3","3 and 1","1 and 2"],ylim=(-.018,.277),
      ylabel="Acceptance per launch",xlabel="Pulse pair, phases 0°, 120°, 240°",
      title="One coherent imitation fails")
a.legend(fontsize=8,loc='upper center',ncol=2)
static=[c for c in checks if c['omitted']!=""]
b.axhspan(p-eps,p+eps,color=green,alpha=.17)
b.axhline(p,color=blue,lw=1.7,label="Eight observed rates")
b.scatter(x+1,[c['omitted'] for c in static],color=orange,s=27,label="Unobserved ninth rate")
b.set(xticks=x+1,ylim=(-.04,.58),xlabel="Which probe is omitted?",ylabel="Acceptance per launch",
      title="A one-state fit for each shorter list")
b.legend(fontsize=8,loc='upper left')
finish(fig,"nine-waves")
