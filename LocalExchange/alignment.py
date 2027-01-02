"""Test equality and stability from the physical Hamiltonian, with no basis supplied."""
from scipy.linalg import expm
from common import np,save,figure,finish,blue,orange,green

rows,tests=[],[]


def check(name,h,q,broken=False):
    n=len(h)
    q=np.array(q,float)
    link=np.max(abs(q[:,None]-q)[abs(h)>1e-13])
    assert (link>1)==broken
    e=np.eye(n)[:,0]
    span=np.column_stack([np.linalg.matrix_power(h,k)@e for k in range(n)])
    basis=np.linalg.qr(span)[0][:,:np.linalg.matrix_rank(span)]
    j=np.arange(basis.shape[1])
    z,W=np.linalg.eigh(h)
    grid=np.unique(np.r_[q,j])
    short=np.maximum(0,j[None,:]-q[:,None])
    defect=(abs(basis)**2*np.minimum(short,1)).sum(axis=0)
    bad=(abs(basis)**2*(short>=.25)).sum(axis=0)
    for count in (65,129):
        err=excess=gap=0.
        for t in np.linspace(0,2*np.pi,count):
            x=expm(-1j*t*h)@e
            y=W@(np.exp(-1j*z*t)*(W.T.conj()@e))
            p=abs(basis.T.conj()@x)**2
            delta=p@j-abs(x)**2@q
            integral=0.
            for cut,d in zip(grid,np.diff(grid)):
                F=basis[:,j<=cut]
                integral+=d*np.linalg.norm((q<=cut)*x-F@(F.T.conj()@x))**2
            err=max(err,abs(x-y).max())
            gap=max(gap,abs(integral-delta))
            excess=max(excess,p@defect-4*delta,.25*(p@bad)-4*delta,-delta)
            if name=="dark":
                assert abs(p[2]-2/9*(np.cos(2*t)-np.cos(t))**2)<1.e-10
                if abs(t-np.pi)<1e-10:
                    assert abs(delta)<1.e-10 and abs(defect[1]-1/3)<1.e-10
            if count==129 and name in ("dark","near"):
                rows.append(dict(device=name,t_pi=t/np.pi,mean=abs(x)**2@q,
                                 ceiling=p@j,gap=delta,integral=integral,
                                 weighted_error=p@defect,quarter_bad=p@bad,
                                 **{f"p{k}":w for k,w in enumerate(p)}))
        assert err<1e-9
        if broken:
            assert excess>.1 and gap>.1
        else:
            assert max(gap,excess)<1e-9
        tests.append(dict(case=name,points=count,edge=link,identity_error=gap,
                          state_error=err,excess=excess,max_defect=max(defect)))


root=np.sqrt(2)
A=np.diag([root,1,root],1)
A+=A.T.copy()
R=np.eye(4)
R[np.ix_([1,3],[1,3])]=np.array([[1,root],[root,-1]])/np.sqrt(3)
check("dark",R@A@R.T,[0,1,2,.5])
check("near",A,[0,.99,1.98,2.97])
check("aligned",A,[0,1,2,3])
check("repeat",A,[0,1,1,2])
check("over",A,[0,1.55,2,3],True)
q=np.array([0,.22,.66,1,1.4,1.91,2.32])
rng=np.random.default_rng(771)
z=rng.normal(size=(7,7))+1j*rng.normal(size=(7,7))
check("held",(z+z.T.conj())*(abs(q[:,None]-q)<=1)/4,q)
save("alignment-data",rows)
save("alignment-tests",tests)
print(tests[-1])
fig,(a,b)=figure("alignment","A perfect average at one stop can hide unused directions")
d=[r for r in rows if r["device"]=="dark"]
for ax,keys in ((a,("ceiling","mean")),(b,("p0","p2"))):
    for k,label,color in zip(keys,("Ceiling","Actual") if ax is a else ("Index 0","Index 2"),
                             (blue,orange)):
        ax.plot([r["t_pi"] for r in d],[r[k] for r in d],lw=2.1,color=color,label=label)
    ax.set_xlabel("Time / π")
    ax.axvline(1,ls=":",color=green)
    ax.legend(loc="upper right",fontsize=9)
a.set_ylabel("Mean energy / step")
b.set_ylabel("Index probability")
b.set_ylim(-.03,1.33)
a.set_ylim(-.05,2.5)
finish(fig,"alignment")
