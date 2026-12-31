"""Coverage of degenerate signal modes by a contact that conserves bare energy."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import solve_ivp

rng=np.random.default_rng(620101)
def haar(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]

def contact(d,k,N,beta,angles,energies=None,basis=None,random=False):
    # d,k give the ready and accepted multiplicities in corresponding shells.
    energies=np.arange(len(d)) if energies is None else np.array(energies)
    r=sum(d)
    q=np.exp(-beta*np.repeat(energies,d))
    q/=sum(q)
    E=np.r_[4+np.repeat(energies,np.multiply(d,N)),4+np.repeat(energies,k)]
    B=np.zeros((sum(k),N*r),complex)
    a=b=idx=0
    V=np.eye(N) if basis is None else basis
    for m,h,t in zip(d,k,angles):
        if random:
            block=rng.normal(size=(h,N*m))+1j*rng.normal(size=(h,N*m))
            B[a:a+h,b:b+N*m]=block/np.linalg.norm(block,2)*t
        else:
            for j in range(h):
                for l in range(m):
                    B[a+j,b+N*l:b+N*(l+1)]=t*V[idx]/np.sqrt(m)
                    idx+=1
        a+=h
        b+=N*m
    return E,B,q

def generator(E,B):
    H=np.diag(E+0j)
    nr=B.shape[1]
    H[nr:,:nr]=B
    H[:nr,nr:]=B.conj().T
    return H

def run(E,B,q,time=1.,measure=None,broken=False):
    N=B.shape[1]//len(q)
    H=generator(E,B)
    comm=np.linalg.norm((E[:,None]-E[None,:])*H,2)
    if not broken: assert comm<1.e-12
    U=expm(-1j*time*H)
    m=len(q)*N
    assert np.linalg.norm(U.conj().T@U-np.eye(len(U)))<1.e-9
    C=U[m:,:m]
    F=sum(x*block.conj().T@block for x,block in zip(q,np.hsplit(C,len(q))))
    w=np.linalg.eigvalsh(F)
    width=""
    if w[0]>1.e-10 and measure is not None:
        from scipy.linalg import eigvalsh
        J=sum(x*block.conj().T@np.diag(measure)@block for x,block in zip(q,np.hsplit(C,len(q))))
        width=np.ptp(eigvalsh(J,F))
    return dict(floor=w[0],peak=w[-1],rank=np.sum(w>1.e-10),cost=time*sum(np.linalg.svd(B,compute_uv=False)),
                commutator=comm,mean_width=width),U

def optimal(d,k,beta,fraction):
    q=np.exp(-beta*np.arange(len(d)))
    q/=q@d
    p=fraction*min(q/d)
    a=np.arcsin(np.sqrt(np.minimum(1,np.array(d)*p/q)))
    return p,a

sweep,checks,steps=[],[],[]
for d,k in [([2],[2]),([2,2],[1,1]),([1,3],[2,1]),([3,2,1],[1,1,2]),([2,1],[3,1])]:
    n=np.dot(d,k)
    for beta in (0.,np.log(2),1.3):
        for frac in [.4,1.]:
            p,angles=optimal(d,k,beta,frac)
            measure=1+2*np.linspace(0,1,sum(k))
            setup=contact(d,k,n,beta,angles,basis=haar(n))
            w,U=run(*setup,measure=measure)
            assert max(abs(w['floor']-p),abs(w['peak']-p),abs(w['cost']-np.dot(k,angles)),
                       abs(w['mean_width']-2))<1.e-9
            checks.append(dict(d='/'.join(map(str,d)),k='/'.join(map(str,k)),N=n,beta=beta,
                               fraction=frac,target=p,**w))
        for _ in range(15):
            c=contact(d,k,n,beta,rng.uniform(.2,1.5,len(k)),random=True)
            w,_=run(*c,measure=measure)
            weights=np.exp(-beta*np.arange(len(d)))
            weights/=weights@d
            ratio=np.array(d)*w['floor']/weights
            assert max(ratio)<1+1.e-9
            assert w['cost']+1.e-9>=np.dot(k,np.arcsin(np.sqrt(np.clip(ratio,0,1))))
            if w['floor']>1.e-10: assert abs(w['mean_width']-2)<1.e-7
            c=contact(d,k,n+1,beta,rng.uniform(.2,1.5,len(k)),random=True)
            w,_=run(*c)
            assert w['rank']==n and abs(w['floor'])<1.e-9

for b in np.linspace(0,3,101):
    p,t=optimal([2,2],[1,1],b,1.)
    w,_=run(*contact([2,2],[1,1],4,b,t))
    assert abs(w['floor']-1/(4*(1+np.exp(b))))<1.e-9
    sweep.append(dict(beta=b,pmax=w['floor'],cost=w['cost'],low_angle=t[0],high_angle=t[1]))

exact=contact([2],[2],4,0,[np.pi/4])
variants=[]
for split in [0.,1.e-6,.1,1.]:
    for beta in [0.,1.]:
        d=contact([1,1],[1,1],4,beta,[np.pi/4]*2,energies=[0,split])
        for model,S in [('sparse',d),('shared',(d[0],exact[1],d[2]))]:
            w,U=run(*S,broken=(model=='shared'))
            if model=='sparse': assert w['rank']==2
            if model=='shared' and split: assert w['commutator']>0
            if model=='shared' and not split: assert abs(w['floor']-.125)<1.e-9
            variants.append(dict(model=model,split=split,beta=beta,**w))
# Degenerate four-label control with orthogonal Bell rows in each payment channel.
V=np.array([np.eye(4).ravel(),np.roll(np.eye(4),1,axis=0).ravel()])/2
ctrl=(np.full(18,4.),V*np.pi/2,np.full(4,.25))
u,_=run(*ctrl,measure=[1,3])
assert abs(u['floor']-.125)<1.e-9 and u['mean_width']<1.e-9
variants.append(dict(model='four ready states',split=0.,beta=1.,**u))
for label,S in [('single shell',exact),('two shells',contact([2,2],[1,1],4,np.log(2),[np.pi/3,np.pi/4])),('fourfold',ctrl)]:
    _,U=run(*S)
    H=generator(*S[:2])
    for tol in (1.e-5,1.e-8,1.e-12):
        out=solve_ivp(lambda t,y:(-1j*H@y.reshape(H.shape)).ravel(),[0.,1.],
                      np.eye(len(H),dtype=complex).ravel(),rtol=tol,atol=tol*.1,method="DOP853")
        err=np.linalg.norm(out.y[:,-1].reshape(U.shape)-U,2)
        steps.append(dict(model=label,tolerance=tol,operator_error=err))
    assert err<1.e-9

times=[]
for t in np.linspace(0,4,121):
    w,_=run(*exact,time=t)
    assert abs(w['floor']-np.sin(np.pi*t/4)**2/4)<1.e-9
    times.append(dict(time=t,**w))
save("shells-data",sweep)
save("shells-tests",checks)
save("shells-split",variants)
save("shells-steps",steps)
save("shells-time",times)
fig,(a,b)=figure('shells','Two ways a thermal register can limit a receiver')
a.plot([r['time'] for r in times],[r['floor'] for r in times],color=blue,label="Equal energies")
a.axhline(0,color=orange,label="Split pair, exact conservation")
a.plot([1],[.125],'o',color=green)
a.set(xlabel="Duration in chosen time units",ylabel="Worst input success",title="Two ready states, two accepted states",ylim=(-.01,.3))
a.legend(fontsize=8,loc="upper right")
b.plot([r['beta'] for r in sweep],[r['pmax'] for r in sweep],color=green)
b.plot([np.log(2)],[1/12],'o',color=orange)
b.set(xlabel="Energy separation / thermal energy",ylabel="Best guaranteed success",title="Two pairs of ready states, one output per pair",ylim=(0,.14))
finish(fig,"shells")
print("Maximal integration errors, last tolerance",max(x['operator_error'] for x in steps if x['tolerance']==1.e-12))
