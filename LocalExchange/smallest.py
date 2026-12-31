"""Autonomous, conserving contacts with the same two-dimensional accepted sector size."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.stats import binom
rng=np.random.default_rng(615131)
curves,tests,integrations=[],[],[]
def pair(n):
    # Each row annihilates a different superposition of the joint incoming states.
    A=np.eye(n)
    B=np.diag(np.exp(2j*np.pi*np.arange(n)/n))
    return np.array([A.ravel(),B.ravel()])/np.sqrt(n)
def system(n):
    # Layout: n*n populated incident coordinates, two fixed and two split outputs.
    L=n*n
    e=np.zeros(L+4)
    e[L:]=[2,2,1,3]
    other=np.r_[np.ones(L)*4,[2,2,3,1]]
    H0=np.diag(e+other)
    interaction=[]
    for j in [L,L+2]:
        H=np.zeros_like(H0,dtype=complex)
        H[j:j+2,:L]=pair(n)
        H+=H.conj().T.copy()
        assert np.linalg.norm(H@H0-H0@H)<1.e-12
        assert abs(np.linalg.norm(H,2)-1)<1.e-12
        interaction.append(H)
    return interaction,e,other
def effect(U,n,weights):
    C=U[n*n:,:n*n].reshape(4,n,n)
    return np.einsum('aij,aik,i->ajk',C.conj(),C,weights)
def integrate(H,end,m):
    # Explicit RK4, using the same constant Hamiltonian, no analytic trajectory.
    V=np.eye(len(H),dtype=complex)
    A=-1j*end/m*H
    for _ in range(m):
        f=A@V
        g=A@(V+f/2)
        h=A@(V+g/2)
        z=A@(V+h)
        V+=(f+2*g+2*h+z)/6
    return V
def avg(n,weights,rot):
    Hs,e,b=system(n)
    L=n*n
    tau=np.pi/2
    q=np.zeros((L+4,n),complex)
    # Purification weights used only for forming the mixed density matrix.
    q[:L]=np.kron(np.diag(np.sqrt(weights)),rot[:,0,None])
    rho=q@q.conj().T
    output=[]
    for H in Hs:
        U=expm(-1j*tau*H)
        final=U@rho@U.conj().T
        probabilities=final.diagonal().real
        assert abs(probabilities.sum()-1)<1.e-10
        assert abs(probabilities@(e+b)-4)<1.e-10
        E=effect(U,n,weights)
        success=E.sum(axis=0)
        mean=np.tensordot(e[L:],E,axes=1)
        assert np.linalg.norm(mean-2*success)<1.e-10
        assert abs(rot[:,0].conj()@success@rot[:,0]-sum(probabilities[L:]))<1.e-10
        output.append(success)
    assert np.linalg.norm(output[0]-output[1])<1.e-10
    return np.linalg.norm(output[0]-2*np.eye(n)/n**2,2)
for n in [4,3,5,8]:
    L=n*n
    Hs,e,b=system(n)
    w=np.ones(n)/n
    dev=0.
    for tag,weights in [('uniform',w),('changed',.8*w+.2*np.eye(n)[0]),('pure',np.eye(n)[0])]:
        rot=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
        err=avg(n,weights,rot)
        if tag=='uniform': assert err<1.e-10
        else: assert err>1.e-3
        tests.append(dict(N=n,ready=tag,max_rate_change=err,
                          rank_one_limit=1/n**2,split_limit=2/n**2))
    grid=np.linspace(0,np.pi,81) if n==4 else np.array([0.,.217,1.,np.pi/2,2.8])
    for t in grid:
        overlaps=[]
        for model,H in zip(['fixed','split'],Hs):
            U=expm(-1j*t*H)
            E=effect(U,n,w)
            Q=E.sum(axis=0)
            first=np.tensordot(e[L:],E,axes=1)
            second=np.tensordot(e[L:]**2,E,axes=1)
            P=2*np.sin(t)**2/n**2
            assert np.linalg.norm(Q-P*np.eye(n))<1.e-10
            assert np.linalg.norm(first-2*Q)<1.e-10
            assert np.linalg.norm(second-(4 if model=='fixed' else 5)*Q)<1.e-10
            overlaps.append(U[:L,:L])
            if n==4:
                curves.append(dict(time=t,model=model,accepted=Q[0,0].real,
                                    mean=first[0,0].real,second=second[0,0].real,
                                    off_center=E[2:,0,0].real.sum()))
        assert np.linalg.norm(overlaps[0]-overlaps[1])<1.e-10
    for H in Hs:
        assert np.linalg.norm(effect(expm(0.*H),n,w))<1.e-12
    for m in [8,16,32,64,128,256]:
        H=Hs[1]
        U=expm(-1j*np.pi/2*H)
        V=integrate(H,np.pi/2,m)
        err=np.linalg.norm(V-U,2)
        integrations.append(dict(N=n,steps=m,amplitude_error=err,unitarity_error=np.linalg.norm(
            V.conj().T@V-np.eye(len(H)),2)))
    assert err<1.e-9
print("midpoint adverse tails",binom.sf(125,2000,.01),binom.cdf(124,2000,.115))
print("largest fine error",max(r['amplitude_error'] for r in integrations if r['steps']==256))
save("smallest-data",curves)
save("smallest-tests",tests)
save("smallest-steps",integrations)
fig,(a,b)=figure("smallest","The same two-state capacity can pay one amount or two",size=(9.9,3.8))
for model,style,col in [('fixed','-',blue),('split','--',orange)]:
    z=[c for c in curves if c['model']==model]
    a.plot([r['time'] for r in z],[r['mean'] for r in z],style,color=col,lw=2.5,label=model.capitalize())
    y=z[40]
    b.bar(np.arange(3)+1+(-.14 if model=='fixed' else .14),
          [y['off_center']/2,y['accepted']-y['off_center'],y['off_center']/2],
          width=.28,color=col,label=model.capitalize())
a.set(xlabel="Interaction angle",ylabel="Mean gain per launch in units of Δ",
      title="Means coincide at every time",xticks=[0,np.pi/2,np.pi],xticklabels=["0","π/2","π"])
a.legend(fontsize=8)
b.set(title="First maximum, all launches counted",xticks=[1,2,3],
      xlabel="Meter gain in units of Δ",ylabel="Joint probability of mark and gain",ylim=(0,.155))
b.legend(fontsize=8,loc='upper right')
finish(fig,"smallest")
