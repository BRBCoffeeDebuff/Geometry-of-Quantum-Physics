"""Phase matching for a detuned real three-site path, with no leaf-to-leaf link."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from pathlib import Path
import csv

def setup(a,b,k):
    c=np.sqrt(1-a-b)
    u=np.sqrt([a,b])/(1+c)
    L=u[1]**2/(1-u@u)
    w=np.r_[u,-1.]
    S=np.eye(3)-2*np.outer(w,w)/(w@w)
    z=np.array([L,1+L])+1j*k
    D=np.diag(np.r_[z.conj()/np.abs(z),1.])
    V=D@S@D
    H=np.diag([0.,1.,0.])
    H[-1,:2]=H[:2,-1]=u*np.abs(z)
    assert np.linalg.norm(H@V-V@H)<1.e-9
    E,O=np.linalg.eigh(H)
    diag=np.diag(O.T@V@O)
    assert np.max(np.abs(abs(diag)-1))<1.e-9
    angles=-np.angle(diag[1:]/diag[0])
    return H,V,E[1:]-E[0],angles

def search(a,b):
    knots=np.linspace(.04,8.,401)
    A=np.array([np.r_[g,f] for g,f in (setup(a,b,k)[2:] for k in knots)])
    turns=np.unwrap(A[:,2:],axis=0)
    assert np.max(abs(np.diff(turns,axis=0)))<.5
    # Find a sign-changing bracket for the second phase, not the smallest possible time.
    for n in range(1,1001):
        t=(turns[:,0]+2*np.pi*n)/A[:,0]
        F=(A[:,1]*t-turns[:,1])/(2*np.pi)
        for j in np.where(np.diff(np.floor(F))!=0)[0]:
            m=int(np.ceil(min(F[j:j+2])))
            def evalF(k,details=False):
                H,V,g,f=setup(a,b,k)
                theta=f+2*np.pi*np.rint((turns[j]-f)/(2*np.pi))
                T=(theta[0]+n*2*np.pi)/g[0]
                residual=(T*g[1]-theta[1])/(2*np.pi)-m
                return (H,V,T,residual) if details else residual
            x,y=knots[j:j+2]
            fx,fy=evalF(x),evalF(y)
            if fx*fy>=0: continue
            k=brentq(evalF,x,y,xtol=1.e-14)
            H,V,T,err=evalF(k,True)
            assert abs(err)<1.e-10 and T>0
            return H,V,T,dict(n=n,m=m,left=x,right=y,fl=fx,fr=fy,kappa=k)
    raise ValueError("No bracket found")

def probs(U): return abs(U[[2,2,1],[0,1,0]])**2
solutions,steps,tests,curves=[],[],[],[]
for label,a,b in [('primary',3/16,3/8),('reflected',3/8,3/16),('equal',.25,.25),
                  ('asymmetric',3/16,.75),('small',.02,.61),('near',.35,.649)]:
    H,V,T,info=search(a,b)
    U=expm(-1j*T*H)
    c=np.sqrt(1-a-b)
    z=a*b/(1+c)**2
    prob=probs(U)
    expected=np.array([a,b,z])
    error=np.max(abs(prob-expected))
    gate=np.linalg.norm(U-np.trace(V.conj().T@U)/3*V)
    assert max(gate,error)<1.e-9
    half=probs(expm(-.5j*T*H))[0]
    sols=dict(case=label,a=a,b=b,minimum=z,g=H[0,2],h=H[1,2],time=T,
              angle=T*np.linalg.norm(H[:2,2]),error=error,gate_error=gate,half_a=half,**info)
    solutions.append(sols)
    for tol in [1.e-6,1.e-9,1.e-12]:
        ans=solve_ivp(lambda t,u:-1j*(H@u.reshape(3,3)).ravel(),[0.,T],
                      np.eye(3,dtype=complex).ravel(),method='DOP853',rtol=tol,atol=tol/10)
        err=np.linalg.norm(ans.y[:,-1].reshape(3,3)-U)
        steps.append(dict(case=label,tolerance=tol,steps=len(ans.t)-1,error=err))
    assert err<1.e-8
    for rel in [-.01,-.001,0.,.001,.01]:
        f=probs(expm(-1j*T*(1+rel)*H))
        gap=f[2]-f[0]*f[1]/(1+np.sqrt(max(0.,1-f[0]-f[1])))**2
        assert gap>-1.e-9
        tests.append(dict(case=label,relative_time_change=rel,a=f[0],b=f[1],cross=f[2],excess=gap))
    if label=='primary':
        for r in np.linspace(0,1.08,541):
            f=probs(expm(-1j*T*r*H))
            gap=f[2]-f[0]*f[1]/(1+np.sqrt(max(0.,1-f[0]-f[1])))**2
            curves.append(dict(fraction=r,a=f[0],b=f[1],cross=f[2],excess=gap))
with (Path(__file__).resolve().parent/"detuned-data.csv").open() as fp:
    row=next(x for x in csv.DictReader(fp) if float(x["split"])==1.)
H=np.diag([0.,1.,0.])
H[-1,:2]=H[:2,-1]=[float(row['g00']),float(row['g01'])]
f=probs(expm(-1j*H))
gap=f[2]-f[0]*f[1]/(1+np.sqrt(1-f[0]-f[1]))**2
assert gap>1.e-6
tests.append(dict(case="unit duration 62B",relative_time_change=0.,a=f[0],b=f[1],cross=f[2],excess=gap))
save("late-data",solutions)
save("late-tests",tests)
save("late-steps",steps)
save("late-time",curves)
fig,(a,b)=figure("late","A static detuned contact can reach the optical lower limit")
x=[r["fraction"] for r in curves]
for name,color,title in [('a',blue,'First input'),('b',orange,'Second input')]:
    a.plot(x,[r[name] for r in curves],color=color,label=title)
    a.scatter([1],[solutions[0][name]],color=color,zorder=4)
a.set(xlabel="Time / selected time",ylabel="Probability of acceptance",title="Two prescribed transfers")
a.legend(fontsize=8,ncols=2)
b.plot(x,[r["excess"] for r in curves],color=green)
b.scatter([1],[0],color=orange,zorder=4)
b.set(xlabel="Time / selected time",ylabel="Excess transition probability",title="Between the two starting states")
for ax in (a,b):
    ax.axvline(1,ls=':',color=gray,lw=1)
finish(fig,"late")
print(solutions[0])
