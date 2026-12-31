"""Passive settings on several modes. Direct Fock-space cross-check in three modes."""
from scipy.linalg import null_space
from common import np,save,figure,finish,blue,orange,green
rows,tests=[],[]


def bases(m):
    out=[np.eye(m,dtype=complex)]
    if m==2:
        return out+[np.array([[1,x],[1,-x]])/np.sqrt(2) for x in [1.,1j]]
    i,j=np.indices((m,m))
    return out+[np.exp(2j*np.pi*((a*j*j+i*j)%m)/m)/np.sqrt(m) for a in range(m)]


def assess(tag,settings,w):
    m=len(settings[0])
    G=[np.zeros((m,m)) for k in range(6)]
    frame=np.zeros((m*m,m*m),complex)
    for p,U in zip(w,settings):
        assert np.linalg.norm(U@U.T.conj()-np.eye(m))<1e-10
        for u in U:
            v=np.kron(u,u)
            frame+=p*np.outer(v,v.conj())/m
        for q,V in zip(w,settings):
            P=abs(U@V.T.conj())**2
            for k in range(len(G)):
                G[k]+=p*q*P**(k+1)
    B=null_space(np.ones((1,m)))
    L=np.linalg.eigvalsh(B.T@G[0]@B)[-1]
    Q=np.linalg.eigvalsh(G[1])[-1]
    higher=max(np.linalg.eigvalsh(M)[-1] for M in G[2:])
    gap=1-max(L,Q)
    potential=np.linalg.norm(frame)**2
    assert abs(G[1].sum()/m**2-potential)<1.e-10
    limit=min((m-1)/(m+1),(1-w@w)*(1-1/m))
    assert gap<=limit+1e-10 and higher<=Q+1.e-10
    if tag in ("ideal","unequal"):
        assert abs(limit-gap)<1.e-10
    rows.append(dict(case=tag,modes=m,count=len(w),gap=gap,upper=limit,linear=L,quadratic=Q,
                     higher=higher,frame_potential=potential,frame_min=2/m/(m+1)))
    return Q


def configs(n):
    return [(a,b,n-a-b) for a in range(n+1) for b in range(n-a+1)]


def lift(V,n):
    # Act on each normalized occupation vector using creation operators.
    grid=configs(n)
    A=np.zeros((len(grid),len(grid)),complex)
    for col,y in enumerate(grid):
        states={(0,0,0):1.}
        for j,count in enumerate(y):
            for k in range(1,count+1):
                new={}
                for x,c in states.items():
                    for i in range(3):
                        b=list(x)
                        b[i]+=1
                        b=tuple(b)
                        new[b]=new.get(b,0.)+V[i,j]*c*np.sqrt(b[i]/k)
                states=new
        A[:,col]=[states.get(x,0.) for x in grid]
    assert np.linalg.norm(A@A.T.conj()-np.eye(len(grid)))<1e-9
    return A


for m in [2,3,5,7]:
    bs=bases(m)
    for k in range(1,m+2):
        assess("ideal",bs[:k],np.ones(k)/k)
    w=np.arange(1,m+2,dtype=float)
    assess("unequal",bs,w/w.sum())
    assess("repeated",bs[:-1]+[bs[1]],np.ones(m+1)/(m+1))
    modified=bs[-1].copy()
    modified[:,0]*=np.exp(.37j)
    assess("phase",bs[:-1]+[modified],np.ones(m+1)/(m+1))
    assert rows[-2]["gap"]<(m-1)/(m+1)-1e-6
    if m==3:
        target=rows[-4]["gap"]

z=.02
observed=norm=0.
for n in range(12):
    pts=np.array(configs(n))
    values=z*(1+2*(1-1/z)*pts+pts*(pts-1)*(1-1/z)**2/2)
    a=values.sum(axis=1)/np.sqrt(3)
    avg=0.
    for V in bases(3):
        F=lift(V,n)
        avg+=F.T.conj()@(a[:,None]*F)/4
    mass=z**n*(1-z)**3
    norm+=mass*(a@a)
    observed+=mass*(a@a-np.linalg.norm(avg)**2)
    tail=max(0.,1-norm)
    assert abs(observed-target)<=tail+1e-10
    tests.append(dict(cutoff=n,dimension=len(pts),loss=observed,gap=target,omitted_norm=tail))
assert tail<1e-8 and abs(observed-target)<1e-8
save("bases-data",rows)
save("bases-tests",tests)
print(tests[-1])
fig,(a,b)=figure("bases","How many different settings make the prediction test strongest?")
for m,col in [(2,blue),(3,orange),(5,green),(7,"#7b4497")]:
    d=[r for r in rows if r["case"]=="ideal" and r["modes"]==m]
    a.plot([r["count"] for r in d],[r["gap"] for r in d],"-o",color=col,label=f"{m} modes")
a.set_xlabel("Equally likely settings")
a.set_ylabel("Guaranteed fraction of error")
a.legend(fontsize=8)
d=[r for r in rows if r["modes"]==3 and r["count"]==4]
b.bar(["Ideal","Unequal","Repeat","Phase shift"],[r["gap"] for r in d],color=[green,blue,orange,blue])
b.set_ylim(0,.6)
b.set_ylabel("Three-mode gap")
b.tick_params(axis="x",labelsize=9)
finish(fig,"bases")
