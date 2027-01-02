"""Measure actual tails. Reconstruct the ceiling from spectral data alone."""
from scipy.linalg import expm
from common import np, save, figure, finish, blue, orange, gray

rows,tests=[],[]


def run(tag,q,seed,broken=False):
    q=np.array(q,float)
    n=len(q)
    v=np.eye(n)[0]
    rng=np.random.default_rng(seed)
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    h=(z+z.T.conj())/5
    h[abs(q[:,None]-q)>1]=0
    if broken:
        h[0,-1]=h[-1,0]=2
    energy,V=np.linalg.eigh(h)
    amp=V.T.conj()@v
    assert min(abs(amp))>1e-6
    # Construct the Jacobi matrix only from the return frequencies and weights.
    jac=np.zeros((n,n))
    previous=np.zeros(n)
    vec=abs(amp)
    for j in range(n):
        z=energy*vec
        jac[j,j]=vec@z
        z-=jac[j,j]*vec
        if j:
            z-=jac[j,j-1]*previous
        if j<n-1:
            jac[j+1,j]=jac[j,j+1]=np.linalg.norm(z)
            previous,vec=vec,z/jac[j,j+1]
    maximum=np.minimum(q.max(),np.arange(n))
    # Check noncommutation in the physical basis without using the tridiagonal model.
    K=np.linalg.qr(np.column_stack([np.linalg.matrix_power(h,k)@v for k in range(n)]))[0]
    noncomm=np.linalg.norm((K.T.conj()@(q[:,None]*K))*(np.arange(n)[:,None]-np.arange(n)))
    assert noncomm>1.e-4
    cuts=np.unique(np.r_[q,maximum,np.arange(0,q.max(),.125)])
    for count in (41,81):
        worst=err=slack=0.
        for t in np.linspace(0,5,count):
            p=abs(expm(-1j*t*h)@v)**2
            chain=abs(expm(-1j*t*jac)@v)**2
            signal=np.exp(-1j*t*energy)
            err=max(err,abs((expm(-1j*t*jac)@v)[0]-abs(amp)**2@signal))
            for x in cuts:
                j=int(np.floor(x))
                A=abs(amp)[:,None]*np.vander(energy,j+1,increasing=True)
                target=abs(amp)*signal
                fit=np.linalg.lstsq(A,target,rcond=None)[0]
                bound=np.linalg.norm(A@fit-target)**2 if x<q.max() else 0.
                measured=p[q>x].sum()
                attained=chain[maximum>x].sum()
                worst=max(worst,measured-bound)
                slack=max(slack,bound-measured)
                err=max(err,abs(attained-bound))
                if count==81 and tag=="base" and (x==1 or t==2.5):
                    rows.append(dict(time=t,threshold=x,tail=measured,bound=bound,
                                     attaining=attained,mean=p@q,upper_mean=chain@maximum))
        assert err<1e-9 and (worst>.1 if broken else worst<1e-9)
        tests.append(dict(case=tag,seed=seed,points=count,cuts=len(cuts),commutator=noncomm,
                          excess=worst,max_slack=slack,identity=err))


run("base",[0,.45,1,1.35,1.9,2.23,2.85,3.16],341)
run("repeated",[0,0,.7,1,1,1.6,2,2.5,2.5],782)
run("held",[0,.68,.9,1,1.78,2.29,2.98,3.23,4],813)
run("over",[0,.45,1,1.35,1.9,2.23,2.85,3.16],341,True)
save("reach-data",rows)
save("reach-tests",tests)
print(max(r["identity"] for r in tests),tests[-1]["excess"])
fig,(a,b)=figure("reach","One contact and the largest possible receipt tails for its wave history")
for ax,key,value,xx in ((a,"time",2.5,"threshold"),(b,"threshold",1.,"time")):
    for field,col,lab in (("bound",orange,"Attainable ceiling"),("tail",blue,"Test contact")):
        d=[r for r in rows if r[key]==value]
        ax.plot([r[xx] for r in d],[r[field] for r in d],color=col,label=lab,
                drawstyle="steps-post" if ax is a else "default",lw=2)
    ax.set_ylim(-.03,1.04)
a.set_xlabel("Energy threshold / step at time 2.5")
a.set_ylabel("Probability above threshold")
b.set_xlabel("Time at threshold of one step")
b.legend()
finish(fig,"reach")
