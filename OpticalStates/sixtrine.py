"""Six inputs, one trine and a completely arbitrary reader of a cosine record."""
import itertools
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import kron,eye,csr_matrix,hstack
from scipy.integrate import quad
from common import save

rng=np.random.default_rng(55709)
rows=[]
pi=np.pi
a=np.arange(3)*2*pi/3
axes=np.c_[np.cos(a),np.sin(a),np.zeros(3)]
pairs=list(itertools.permutations(range(3),2))
X=np.array([(axes[i]-axes[j])/np.sqrt(3) for i,j in pairs])
pays=np.array([[0 if k==i else -1 if k==j else 1 for k in range(3)]
               for i,j in pairs])
base=X@axes.T
critical=np.sqrt(3)/2


def put(case,n,v,value,reference,extra="",se="",x="",label=""):
    rows.append(dict(case=case,n=n,v=v,value=value,reference=reference,extra=extra,se=se,x=x,label=label))


def uniform(phi):
    return .5*np.maximum(0,X[:,:2]@np.array([np.cos(phi),np.sin(phi)]))


def integrate():
    # Maximize directly over outputs at each angle.
    def highest(t):
        return np.max(uniform(t)@pays)/6
    areas=[quad(highest,j*pi/6,(j+1)*pi/6,epsabs=1e-13)[0] for j in range(12)]
    assert abs(sum(areas)-.25)<1e-10
    put("pointwise",12,1,sum(areas),.25)


def grid(n):
    # Six cosine supports all have their zeros at cell boundaries.
    assert n%12==0
    angles=(np.arange(n)+.5)*2*pi/n
    P=uniform(angles)*2*np.sin(pi/n)
    assert np.max(abs(P.sum(1)-1))<1e-12
    K=P.T@pays/6
    # An arbitrary coin at every cell. No presumed response pattern.
    A=kron(eye(n),np.ones((1,3)),format="csr")
    opt=linprog(-K.ravel(),A_eq=A,b_eq=np.ones(n),bounds=(0,1),method="highs")
    assert opt.success and abs(-opt.fun-.25)<1e-8
    L=kron(csr_matrix(P),eye(3),format="csr")
    C=hstack([A,csr_matrix((n,1))])
    D=hstack([L,csr_matrix(-base.ravel()[:,None]/3)])
    from scipy.sparse import vstack
    fit=linprog(np.r_[np.zeros(3*n),-1.],A_eq=vstack([C,D]),
                b_eq=np.r_[np.ones(n),np.full(18,1/3)],bounds=(0,1),method="highs")
    assert fit.success and abs(-fit.fun-critical)<1e-8
    put("LP",n,-fit.fun,-opt.fun,.25,2*pi*pi/(3*n))


def spinor(theta):
    return np.array([1,np.exp(1j*theta)])/np.sqrt(2)


def quantum(v):
    # A three by two isometry and independent random relabeling.
    U=np.sqrt(2/3)*np.array([spinor(t).conj() for t in a])
    assert np.max(abs(U.conj().T@U-np.eye(2)))<1e-12
    raw=np.array([abs(U@spinor(np.arctan2(y,x)))**2 for x,y,_ in X])
    pr=v*raw+(1-v)/3
    assert np.max(abs(pr-(1+v*base)/3))<1e-12
    return pr


def sample():
    n=180000
    for l,x in enumerate(X):
        t=rng.uniform(0,2*pi,n)
        u=rng.random(n)
        y=np.cross([0,0,1],x)
        R=np.outer(np.sqrt(1-u),x)+np.outer(np.sqrt(u)*np.cos(t),y)
        R[:,2]=np.sqrt(u)*np.sin(t)
        ranks=R@axes.T
        # Trine by testing a randomly chosen edge. Also try the nearest vertex.
        i=rng.integers(0,3,n)
        j=(i+1)%3
        labels=np.where(ranks[np.arange(n),i]>=ranks[np.arange(n),j],i,j)
        for case,out in [("mixed",labels),("nearest",ranks.argmax(1)),
                         ("bypass",rng.choice(3,n,p=quantum(1)[l]))]:
            for k in range(3):
                v=(out==k).mean()
                pr=quantum(1 if case=="bypass" else critical)[l,k]
                se=np.sqrt(pr*(1-pr)/n)
                if case!="nearest":
                    assert abs(v-pr)<=6*se+5/n
                put(case,n,1 if case=="bypass" else critical,v,pr,"",se,l,k)


def planning():
    n=100000
    threshold=.25+.005+np.sqrt(2*np.log(1/.004)/n)
    for v in np.linspace(0,1,101):
        p=quantum(v)
        score=np.sum(p*pays)/6
        assert abs(score-v*np.sqrt(3)/6)<1e-10
        put("curve",n,v,score,.25,threshold)
    for v in [.8,.95,.99,1.]:
        for eff in [.95,.99,1.]:
            p=eff*quantum(v)
            prob=np.array([np.sum(p[pays==i])/6 for i in [-1,0,1]])
            prob[0]+=1-eff
            mean=prob[2]-prob[0]
            sd=np.sqrt((prob[0]+prob[2]-mean**2)/n)
            m=10000
            mns=rng.multinomial(n,prob,size=m)@np.array([-1.,0.,1.])/n
            assert abs(mean-mns.mean())<6*sd/np.sqrt(m)
            fraction=(mns>threshold).mean()
            put("power",n,v,mean,threshold,eff,sd,fraction,m)
            if v==.99:
                print("efficiency,mean,threshold,se,power",eff,mean,threshold,sd,fraction)


integrate()
for m in [12,24,48,96,192,384,768]:
    grid(m)
sample()
planning()
for j in range(361):
    t=2*pi*j/360
    val=uniform(t)@pays/6
    put("density",0,t,*val)
nearest=[u for u in rows if u["case"]=="nearest"]
print("nearest gap",max(abs(u["value"]-u["reference"]) for u in nearest))
save("sixtrine-data",rows)
print(len(rows),"rows")
