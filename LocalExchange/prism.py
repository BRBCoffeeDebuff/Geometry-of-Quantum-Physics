"""Passive thermal two-mode comparison, exact in each selected number sector."""
from math import comb
from functools import lru_cache
from scipy.linalg import expm
from common import np,save,figure,finish,blue,orange,green
rows,tests=[],[]


@lru_cache(None)
def turn(n,eta):
    k=np.arange(1,n+1)
    A=np.diag(np.sqrt(k*(n+1-k)),1)
    return expm(np.arccos(np.sqrt(eta))*(A-A.T))


def settings(eta,m):
    return [(eta,2*np.pi*i/m,1/m) for i in range(m)]


def poly(k,x,z):
    return z**(k/2)*sum(comb(k,j)*np.array([comb(int(i),j) for i in x],float)
                        *(1-1/z)**j for j in range(k+1))


def compare(name,scheme,z,nmax,degree=2,sign=1):
    vectors=np.array([[2*np.sqrt(e*(1-e))*np.cos(phi),2*np.sqrt(e*(1-e))*np.sin(phi),2*e-1]
                      for e,phi,_ in scheme])
    w=np.array([p for e,phi,p in scheme])
    overlap=(1+vectors@vectors.T)/2
    theory=1-w@(overlap**degree+sign*(1-overlap)**degree)@w
    actual=norm=0.
    for n in range(nmax+1):
        i=np.arange(n+1)
        h=poly(degree,i,z)
        score=(h+sign*h[::-1])/np.sqrt(2)
        mean=np.zeros((n+1,n+1),complex)
        for e,phi,p in scheme:
            V=turn(n,e)*np.exp(1j*phi*i)
            mean+=p*V.T.conj()@(score[:,None]*V)
        mass=(1-z)**2*z**n
        norm+=mass*(score@score)
        actual+=mass*(score@score-np.linalg.norm(mean)**2)
    tail=max(0,1-norm)
    assert abs(actual-theory)<=tail+1e-10
    tests.append(dict(case=name,z=z,degree=degree,sign=sign,max_total=nmax,
                      controls=len(w),angular=theory,direct=actual,
                      missed_second_moment=tail,error=abs(actual-theory)))
    if nmax>=44:
        assert tail<1e-8 and abs(actual-theory)<1e-8
    return actual


magic=(1-1/np.sqrt(3))/2
triad=[(1.,0.,1/3),(.5,0.,1/3),(.5,np.pi/2,1/3)]
for cutoff in [8,16,28,44]:
    for a in [1,2,3,7]:
        compare("cone",settings(magic,a),.26,cutoff)
    compare("axes",triad,.26,cutoff)
for k in [1,2,3]:
    for sign in [-1,1]:
        if k==1 and sign==1:
            continue
        compare("held",[(.2,.42,.54),(.78,1.71,.26),(.69,3.8,.20)],.39,64,k,sign)
        compare("axes",triad,.26,44,k,sign)
for eta in np.unique(np.r_[np.linspace(0,1,25),magic,1-magic]):
    gap=compare("scan",settings(eta,3),.26,44)
    s=4*eta*(1-eta)
    assert abs(gap-(s-.75*s*s))<1e-8
    rows.append(dict(transmission=eta,gap=gap,formula=s-.75*s*s))
# A swapped input with unequal geometric weights is not invariant.
z1,z2=.18,.38
u=np.diag([(1-z1)*(1-z2)*z1,(1-z1)*(1-z2)*z2])
v=turn(1,0.)
delta=np.linalg.norm(v@u@v.T-u)
assert delta>.1
save("prism-data",rows)
save("prism-tests",tests)
print("held residual",max(r["error"] for r in tests if r["max_total"]>=44),"unequal",delta)
fig,(a,b)=figure("prism","Three directions expose a curved meter scale")
a.plot([r["transmission"] for r in rows],[r["gap"] for r in rows],color=blue,lw=2.1)
a.scatter([magic,.5,1-magic],[1/3,.25,1/3],color=[green,orange,green],zorder=4)
a.set_xlabel("Splitter power transmission")
a.set_ylabel("Guaranteed fraction of calibration error")
a.set_ylim(-.015,.39)
a.set_yticks([0,.1,.2,.25,1/3],["0","0.1","0.2","1/4","1/3"])
a.text(.5,.206,"Balanced",ha="center",color=orange)
a.text(.5,.355,"Three equally spaced phases",ha="center")
for label,scheme,col in [("Orthogonal",triad,blue),("Balanced",settings(.5,3),orange)]:
    vec=np.array([[2*np.sqrt(e*(1-e))*np.cos(p),2*np.sqrt(e*(1-e))*np.sin(p),2*e-1] for e,p,_ in scheme])
    vals=np.linalg.eigvalsh(vec.T@vec/3)
    b.bar(np.arange(3)+(-.19 if label=="Orthogonal" else .19),vals,width=.37,label=label,color=col)
b.set_ylabel("Mean squared projection")
b.set_xticks(np.arange(3),["Weakest axis","Middle","Strongest"])
b.set_ylim(0,.7)
b.legend(loc="upper left",fontsize=9)
finish(fig,"prism")
