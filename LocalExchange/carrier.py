"""One phase line, two separately conserved readouts. Work in the free rotating frame."""
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from common import np,save,figure,finish,blue,orange,green

meter=np.array([0.,1.,1.25,1.625,2.])
clock=np.array([0.,1.,2.,2.,2.])
s,r=np.indices((5,5)).reshape(2,-1)
v=np.eye(25)[0].astype(complex)
Q=meter[r]
total=2-meter[s]+Q
times=np.linspace(0,np.pi,97)
rows,tests=[],[]


def drive(t,mode):
    if mode=="held":
        return (1+.44*np.cos(2*t))*np.exp(1j*.78*np.sin(4*t)),.39*np.cos(3*t)
    if mode=="phase":
        return np.exp(.47j*t),.3
    return 1.,0.


for case,omega,split in [("primary",5,0),("phase",5,0),("held",7.7,0),("weak_split",5,.45),("resolve",5,1.0)]:
    Ks=omega*(2-clock[s])
    Kr=omega*clock[r]
    extra=split*((r==2).astype(float)-(r==4))
    histories=[]
    for style in ["line","fork"]:
        F=np.zeros((25,25))
        F[6,0]=1/np.sqrt(2)
        if style=="line":
            F[18,6]=1/np.sqrt(2)
        else:
            F[12,6]=F[24,6]=.5
        i,j=np.nonzero(F)
        assert np.max(abs(total[i]-total[j]))<1e-12
        assert max(abs(Ks[i]-Ks[j]+omega))<1e-12
        assert max(abs(Kr[i]-Kr[j]-omega))<1e-12

        def full(t):
            g,d=drive(t,case)
            return g*F+np.conj(g)*F.T+np.diag(d*clock[r]+extra)

        def propagate(tol):
            result=solve_ivp(lambda t,y:-1j*(full(t)@y),(0,np.pi),v,t_eval=times,
                             method="DOP853",rtol=tol,atol=tol*.01)
            assert result.success
            return result.y.T

        y=propagate(2e-12)
        coarse=np.max(abs(y-propagate(2e-6)))
        if case in ("primary","weak_split","resolve"):
            direct=np.array([expm(-1j*t*full(0))@v for t in times])
            assert np.max(abs(direct-y))<1e-9
        p=abs(y)**2
        bands=np.array([p[:,clock[r]==a].sum(axis=1) for a in range(3)]).T
        mean=p@Q
        var=p@(Q**2)-mean**2
        test=np.zeros((3,3))
        test[1,0]=test[2,1]=1/np.sqrt(2)

        def ode(t,x):
            g,d=drive(t,case)
            return -1j*((g*test+np.conj(g)*test.T+np.diag([0,d,2*d]))@x)

        z=solve_ivp(ode,(0,np.pi),np.eye(3)[0].astype(complex),method="RK45",
                    t_eval=times,rtol=1e-12,atol=1e-14).y.T
        mismatch=max(np.max(abs(bands-abs(z)**2)),max(abs(mean-abs(z)**2@[0,1,1.625])))
        if not split or style=="line":
            assert mismatch<1e-9
        else:
            assert mismatch>1e-9
        histories.append((y,bands,mean,var))
        tests.append(dict(case=case,style=style,omega=omega,split=split,
                          coarse=coarse,reduction_error=mismatch,
                          conserved=max(abs(p@total-2)),final_mean=mean[-1],
                          final_var=var[-1]))
        for t,d,e,f in zip(times,bands,mean,var):
            rows.append(dict(case=case,style=style,t_pi=t/np.pi,empty=d[0],one=d[1],
                             two=d[2],mean=e,variance=f))
    a,b=histories
    if not split:
        assert max(np.max(abs(a[k]-b[k])) for k in [1,2])<1e-9
        assert np.max(abs(a[0]@a[0].T.conj()-b[0]@b[0].T.conj()))<1e-9
        assert max(abs(b[3]-a[3]-9/64*a[1][:,2]))<1e-9
    else:
        difference=max(abs(a[2]-b[2]))
        if case=="weak_split":
            assert 1e-9<difference<.05  # failed the initial contrast target
        else:
            assert difference>.05
save("carrier-data",rows)
save("carrier-tests",tests)
print(tests[-1])
fig,(a,b)=figure("carrier","Changing the common phase cannot separate the two contacts")
for ax,case,title in [(a,"held","Common phase and detuning"),(b,"resolve","Resolve the hidden levels")]:
    for style,col,line in [("line",blue,"-"),("fork",orange,"--")]:
        d=[r for r in rows if r["case"]==case and r["style"]==style]
        ax.plot(times/np.pi,[r["mean"] for r in d],line,color=col,label=style.title(),lw=2.3)
    ax.set_xlabel("Time / π")
    ax.set_title(title,fontsize=10)
    ax.set_ylim(-.05,1.75)
    ax.legend(loc="upper left")
a.set_ylabel("Mean meter reading / step")
finish(fig,"carrier")
