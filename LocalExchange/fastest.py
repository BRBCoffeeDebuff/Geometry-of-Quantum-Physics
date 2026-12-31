"""At width n use time pi. Compare sites, measured energy bands and launch moments."""
from math import comb
from scipy.linalg import expm
from common import np,save,figure,finish,blue,orange,green

tests,rows=[],[]


def check(name,n,H,q,ideal=False):
    q=np.array(q)
    v=np.eye(len(q))[0]
    e,V=np.linalg.eigh(H)
    weights=abs(V[0])**2
    mask=weights>1e-11
    freq=e[mask]-min(e[mask])
    assert abs(max(freq)-n)<1e-10
    cap=abs(q[:,None]-q)[abs(H)>1e-12].max()
    assert (cap>1)==(name=="jump")
    moms=np.vander(freq/n,n,increasing=True).T@(weights[mask]*np.exp(-1j*np.pi*freq))
    error=0.
    for i,t in enumerate(np.linspace(0,np.pi,81)):
        x=expm(-1j*t*H)@v
        y=V@((V.T.conj()@v)*np.exp(-1j*e*t))
        error=max(error,abs(x-y).max())
        p=abs(x)**2
        tail=p[q>n-1].sum()
        if ideal:
            bins=np.array([sum(p[np.ceil(q)==k]) for k in range(n+1)])
            s=np.sin(t/2)**2
            theory=[comb(n,k)*s**k*(1-s)**(n-k) for k in range(n+1)]
            error=max(error,abs(bins-theory).max())
        rows.append(dict(model=name,n=n,t_pi=t/np.pi,above=tail,mean=p@q,
                         variance=p@q**2-(p@q)**2,overlap=p[0]))
    assert error<1e-9
    if ideal:
        assert max(abs(moms))<1e-10 and abs(tail-1)<1e-10
    elif name=="jump":
        assert abs((abs(expm(-1j*np.pi/n*H)@v)**2)[-1]-1)<1e-10
    else:
        assert tail<.999999
    tests.append(dict(model=name,n=n,cap=cap,width=max(freq),active=mask.sum(),
                      moment=max(abs(moms)),check=error,final=tail,
                      variance=rows[-1]["variance"]))


for n in [1,2,3,5,8,11]:
    j=np.arange(1,n+1)
    A=np.diag(np.sqrt(j*(n+1-j))/2,1)
    H=A+A.T
    phase=np.exp(1j*.27*np.arange(n+1)**2)
    check("rotation",n,phase[:,None]*H*phase.conj(),np.arange(n+1),True)

for name in ["line","fork"]:
    H=np.zeros((5,5))
    H[0,1]=np.sqrt(.5)
    if name=="line":
        H[1,3]=np.sqrt(.5)
    else:
        H[1,2]=H[1,4]=.5
    check(name,2,H+H.T,[0,1,1.25,1.625,2],True)

for name,f,w in [("extra",[0,1,1.61,2,3],[1,3,.5,3,1]),
                 ("spacing",[0,1.2,2,3],[1,3,3,1]),("weights",[0,1,2,3],[1,4,3,1])]:
    V=np.linalg.qr(np.sqrt(np.array(w)[:,None])*np.vander(f,increasing=True))[0]
    H=V.T@(np.array(f)[:,None]*V)
    H[abs(H)<1e-13]=0.
    check(name,3,H,np.arange(len(f)))

check("jump",2,np.array([[0,1],[1,0]]),[0,2])
save("fastest-data",rows)
save("fastest-tests",tests)
print(max(r["check"] for r in tests))
fig,(a,b)=figure("fastest","The fastest crossing fixes a band, yet leaves room inside it")
for n,col in zip([1,3,8],[blue,orange,green]):
    d=[r for r in rows if r["model"]=="rotation" and r["n"]==n]
    a.plot([r["t_pi"] for r in d],[r["above"] for r in d],label=f"{n} steps",color=col,lw=2)
for name,col in zip(["line","fork"],[blue,orange]):
    d=[r for r in rows if r["model"]==name]
    b.plot([r["t_pi"] for r in d],[r["variance"] for r in d],color=col,lw=2,label=name.title())
for ax in (a,b):
    ax.legend()
    ax.set_xlabel("Fraction of minimum time")
a.set_ylabel("Probability beyond the threshold")
b.set_ylabel("Energy variance / step²")
finish(fig,"fastest")
