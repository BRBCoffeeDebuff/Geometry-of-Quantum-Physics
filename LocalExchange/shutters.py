"""Independent integration of piecewise, Fourier and scanning shutters."""
from common import np,save,figure,finish,blue,orange,green
from scipy.integrate import quad
rng=np.random.default_rng(610131)
rows,tests,cuts=[],[],[]
def cyclic(m):
    return [(i/(3*m),(i+1)/(3*m),i%3) for i in range(3*m)]
def grouped(m):
    # Within each coarse time cell, one third per label. Adjacent colors reverse.
    return [(a,b,c if (i//3)%2==0 else 2-c) for i,(a,b,c) in enumerate(cyclic(m))]
def balance(parts,fun):
    r=np.zeros(3)
    for l,u,k in parts:
        r[k]+=3*quad(fun,l,u,epsabs=1.e-13)[0]
    return r
def early(parts,t):
    r=np.zeros(3)
    for l,u,k in parts:
        r[k]+=3*max(0.,min(u,t)-l)
    return r
def makeK(n):
    z=np.zeros_like(n,float)
    z[n==1]=1.
    high=n>1
    z[high]=1/rng.beta(2.,n[high]-1)
    return z
def profile(K):
    # Independent inversion by bisection for the three pure Stokes vectors.
    H=K.max(axis=1)
    ratio=K.min(axis=1)/np.where(H>0,H,1.)
    lo=np.zeros(len(K))
    hi=np.ones(len(K))/np.sqrt(3.)
    for _ in range(55):
        v=(lo+hi)/2
        s=np.sqrt(1.-2*v*v)
        test=(1-s)/(1-v)<ratio
        lo=np.where(test,v,lo)
        hi=np.where(test,hi,v)
    pol=(np.eye(3)*s[:,None,None]-(1-np.eye(3))*v[:,None,None])
    pol*=np.where(K[:,0]>=K[:,1],1.,-1.)[:,None,None]
    frac=1+np.stack((pol,-pol),axis=-1)
    return frac*(H/(1-v))[:,None,None,None]
N=18000
labels=rng.geometric(1/1.08,(N,2))-1
K,M=makeK(labels),makeK(labels)
L,R=profile(K),profile(M)
def click(w,g,T,d):
    return d+(1-d)*np.minimum(1.,g*np.min(w*T[None,:,None,None],axis=1))
def joint(A,B):
    return np.stack([(1-A)*(1-B),(1-A)*B,A*(1-B),A*B])
def compare(ta,tb,u,v):
    A=click(L,.8,ta,.0001)
    B=click(R,.75,tb,.0001)
    C=.0001+.9999*np.minimum(1.,.8*K[:,None,:]*u)
    D=.0001+.9999*np.minimum(1.,.75*M[:,None,:]*v)
    return max(abs(joint(A,B[:,:,::j])-
                   joint(C,D[:,:,::j])).max() for j in (1,-1))

library={"uniform":lambda x:1.,"half":lambda x:.5,
         "missing middle":lambda x:float(x<1/3 or x>=2/3),
         "ramp steps":lambda x:(.2,.55,.91)[min(2,int(x*3))],
         "harmonic 1":lambda x:.5+.5*np.cos(2*np.pi*x),
         "harmonic 2":lambda x:.6-.4*np.sin(4*np.pi*x),
         "held combination":lambda x:.5+.17*np.cos(2*np.pi*x)+.19*np.sin(4*np.pi*x)}
for name,fun in library.items():
    exact=quad(fun,0.,1.,points=[1/3,2/3],epsabs=1.e-13)[0]
    r=balance(cyclic(3),fun)
    err=abs(r-exact).max()
    assert err<1.e-10
    ce=compare(r,1-r,exact,1-exact)
    assert ce<1.e-9
    tests.append(dict(name=name,mean=exact,T1=r[0],T2=r[1],T3=r[2],error=err,cell_error=ce))
for name,parts,fun,expected in [
    ("two cuts fail",cyclic(1),library["missing middle"],2/3),
    ("outside span",cyclic(3),lambda x:float(x<1/9),1/9),
    ("resonant",cyclic(3),lambda x:.5+.5*np.sin(6*np.pi*x),.5),
    ("reversed cosine",grouped(3),library["harmonic 1"],.5),
    ("reversed sine",grouped(3),library["harmonic 2"],.6)]:
    r=balance(parts,fun)
    err=abs(r-expected).max()
    ce=compare(r,1-r,expected,1-expected)
    if name=="reversed cosine":
        assert err<1.e-10 and ce<1.e-9  # failed negative control, remains balanced
    else:
        assert err>.01 and ce>.001
    tests.append(dict(name=name,mean=expected,T1=r[0],T2=r[1],T3=r[2],error=err,cell_error=ce))
for m in [1,2,3,4,8,16,32,64]:
    C=cyclic(m)
    for l,r,k in C:
        cuts.append(dict(cycles=m,start=l,end=r,group=k))
    grid=np.linspace(0,1,12*m+1)
    err=[]
    for t in grid:
        T=early(C,t)
        gap=abs(T-t).max()
        err.append(gap)
        rows.append(dict(cycles=m,closing_time=t,T1=T[0],T2=T[1],T3=T[2],
                         max_error=gap,TV_one_lab=.8*.08*gap))
    assert abs(max(err)-2/(3*m))<1.e-10
save("shutters-data",rows)
save("shutters-tests",tests)
save("shutters-cuts",cuts)
print([(v["name"],round(v["error"],3)) for v in tests])
fig,(a,b)=figure("shutters","The same shutter can cover one pattern and miss another")
for y,m in [(2,1),(1,3)]:
    for l,r,k in cyclic(m):
        a.barh(y,r-l,left=l,height=.39,color=[blue,orange,green][k],edgecolor="white")
a.axvspan(1/3,2/3,alpha=.22,color="black")
a.text(.5,2.42,"Blocked middle third",ha="center",fontsize=9)
a.set_ylim(.5,2.7)
a.set_yticks([1,2],["Interleaved","Contiguous"])
a.set_xlim(0,1)
a.set_xlabel("Time through pulse")
a.set_title("Each color feeds one integral",fontsize=10)
for m,col in ((1,orange),(3,blue),(8,green)):
    d=[x for x in rows if x["cycles"]==m]
    b.plot([s["closing_time"] for s in d],[s["max_error"] for s in d],
           label=f"{m} cycle" + ("s" if m!=1 else ""),color=col)
b.set_xlabel("Time when a scanning shutter closes")
b.set_ylabel("Largest transmission discrepancy")
b.set_title("A new shutter can break the equality",fontsize=10)
b.legend(fontsize=8)
finish(fig,"shutters")
