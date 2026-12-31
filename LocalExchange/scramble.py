"""Measure contraction on additive observables and invert a weighted path independently."""
from scipy.linalg import null_space
from common import np,save,figure,finish,blue,orange,green

rows,tests=[],[]


def conditional(d,e):
    # Normalized map from centered local readings to their mean given total clock.
    i,j=np.indices((d,e)).reshape(2,-1)
    S=np.eye(d+e-1)[i+j]
    m=S.sum(axis=0)
    X=np.c_[np.sqrt(d)*np.eye(d)[i],np.sqrt(e)*np.eye(e)[j]]
    Z=null_space(np.array([np.r_[np.ones(d),np.zeros(e)],np.r_[np.zeros(d),np.ones(e)],
                           np.r_[np.arange(d)/np.sqrt(d),np.arange(e)/np.sqrt(e)]]))
    A=(S.T@X@Z)/np.sqrt(m[:,None]*d*e)
    gap=1-np.linalg.norm(A,2)**2
    return gap,A,S,i,j


for d in [2,3,4,5,6,7,8,9,10,12,13,17,24,32,48,64]:
    gap,A,S,i,j=conditional(d,d)
    # Count left endpoints after conditioning and drawing a new right endpoint.
    R=np.zeros((d,d))
    for a in range(d):
        for b in range(d):
            lo=max(0,a+b-d+1)
            hi=min(d-1,a+b)
            R[a,lo:hi+1]+=1/(d*(hi-lo+1))
    D=np.diff(np.eye(d),axis=0)
    k=np.arange(1,d)
    L=D.T@np.diag(k*(d-k))@D
    vals=np.linalg.eigvalsh(R)[::-1]
    residual=max(np.max(abs(L@R-(np.eye(d)-1/d))),
                 np.max(abs(vals[1:]-1/(k*(k+1)))),
                 abs(gap-(1 if d==2 else 2/3)))
    assert residual<1e-9
    # Worst-case nonlinear additive reading with unrelated zero offsets.
    x=np.arange(d)-(d-1)/2
    h=x*x-(x*x).mean()
    v=2.1+h[i]+h[j]-.37
    y=i+j
    forecast=(S.T@v/S.sum(axis=0))[y]
    loss=np.mean((v-forecast)**2)
    dist=np.mean((v-v.mean())**2)
    if d>2:
        assert abs(loss/dist-gap)<1e-9
    # Pure relabeling by identity and swap leaves every common nonlinear form invariant.
    swap_gap=1-np.linalg.norm(((v+(2.1+h[j]+h[i]-.37))/2-v.mean()))**2/(d*d*dist) if d>2 else 1.
    assert d==2 or abs(swap_gap)<1e-10
    rows.append(dict(levels=d,gap=gap,quadratic_error=loss,dist_sq=dist,
                     swap_bound=swap_gap,check=residual))
    for z,w in enumerate(vals):
        tests.append(dict(left=d,right=d,mode=z,correlation_eigenvalue=w,gap=gap))

for d,e in [(3,4),(3,9),(4,17),(6,64)]:
    gap,*_=conditional(d,e)
    tests.append(dict(left=d,right=e,mode="",correlation_eigenvalue="",gap=gap))
assert gap<.2
save("scramble-data",rows)
save("scramble-tests",tests)
print(max(x["check"] for x in rows),tests[-4:])
fig,(a,b)=figure("scramble","Equal clocks keep the same protection as the ladders grow")
for key,label,col in [("gap","Mix each total",blue),("swap_bound","Only exchange sides",orange)]:
    a.plot([r["levels"] for r in rows if r["levels"]>2],
           [r[key] for r in rows if r["levels"]>2],"-o",color=col,label=label,ms=4)
a.set_xlabel("Levels on each clock")
a.set_ylabel("Calibration gap")
a.set_ylim(-.075,1.)
a.legend(fontsize=9)
d=[r for r in tests if r["left"]==17 and r["right"]==17 and 1<=r["mode"]<=7]
b.bar([r["mode"] for r in d],[2*r["correlation_eigenvalue"] for r in d],
      color=[green,orange]+[blue]*5)
b.set_xlabel("Polynomial degree of a common reading")
b.set_ylabel("Fraction of variance retained")
b.set_ylim(0,1.12)
b.text(2,.37,"1/3",ha="center")
finish(fig,"scramble")
