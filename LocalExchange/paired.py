"""All pump trials. Compare the joint record with a direct four-mode number calculation."""
from scipy.linalg import expm
from common import np,save,figure,finish,blue,orange,green

rows,tests=[],[]
primary=(.08,.80,.75,.0001,.0001)
held=(.37,.54,.93,.002,.0004)


def cells(config,u,v,phi):
    mu,a,b,x,y=config
    A=(1-x)/(1+mu*a)
    B=(1-y)/(1+mu*b)
    d=1+mu*(a+b-a*b)
    c=mu*(1+mu)*a*b
    h=d+c*np.sin(u-v)**2
    k=c*np.sin(2*u)*np.sin(2*v)
    p=(1-x)*(1-y)/(h+k*np.sin(phi/2)**2)
    q=(1-x)*(1-y)/np.sqrt(h*(h+k))
    def table(z):
        return np.stack([z,A-z,B-z,1-A-B+z],axis=-1)
    return table(p),table(q)


def sector(config,u,v,phi,limit,rng):
    mu,a,b,x,y=config
    z=mu/(1+mu)
    t=np.zeros((2,2,2))
    for n in range(limit+1):
        j=np.arange(n+1)
        J=np.diag(np.sqrt(j[1:]*(n+1-j[1:])),1)
        J-=J.T.copy()
        U=expm(u*J)*np.exp(1j*n*rng.uniform(-np.pi,np.pi))
        V=expm(v*J)*np.exp(1j*n*rng.uniform(-np.pi,np.pi))
        pure=abs((U*np.exp(1j*j*phi))@V.T)**2
        mix=abs(U)**2@(abs(V)**2).T
        sa=(1-x)*(1-a)**j
        sb=(1-y)*(1-b)**j
        left=np.stack([sa,1-sa])
        right=np.stack([sb,1-sb])
        for r,M in enumerate((pure,mix)):
            t[r]+=(1-z)**2*z**n*(left@M@right.T)
    tail=z**(limit+1)*(limit+2-(limit+1)*z)
    return t.reshape(2,4),tail


rng=np.random.default_rng(29611)
for case,config in [("main",primary),("held",held),("lost",(.2,0,.9,.02,.01)),
                    ("vacuum",(0.,.8,.8,.01,.01))]:
    best=2*abs(np.subtract(*cells(config,np.pi/4,np.pi/4,0.))[0])
    for size in (19,45,83):
        grid=np.linspace(0,np.pi/2,size)
        z=0.
        for angle in (0.,np.pi,.32,2.26):
            p,q=cells(config,grid[:,None],grid[None,:],angle)
            z=max(z,np.max(abs(p-q).sum(axis=-1)/2))
        assert abs(z-best)<1e-9
        tests.append(dict(case=case,method="axes",size=size,value=z,bound=best))
    for u,v,phi in [(np.pi/4,np.pi/4,0.),(.45,.77,.38),(.6,1.18,2.03),(0.,.56,1.2)]:
        ref=np.array(cells(config,u,v,phi))
        assert min(ref.ravel())>-1e-13
        for cutoff in (5,15,32):
            num,tail=sector(config,u,v,phi,cutoff,rng)
            err=abs(num-ref).max()
            assert err<=tail+1e-11 and (cutoff<32 or err<1e-9)
            tests.append(dict(case=case,method=f"Fock {u:.3g} {v:.3g} {phi:.3g}",
                              size=cutoff,value=err,bound=tail))
        for m in [2,4,16,64]:
            y,_=cells(config,u,v,phi+2*np.pi*np.arange(m)/m)
            err=abs(y.mean(axis=0)-ref[1]).max()
            assert m<64 or err<1e-9
            tests.append(dict(case=case,method=f"phase {u:.3g} {v:.3g} {phi:.3g}",
                              size=m,value=err,bound=0.))
    for phase in np.linspace(0,2*np.pi,129):
        p,q=cells(config,np.pi/4,np.pi/4,phase)
        assert abs((p[0]+p[1])-(q[0]+q[1]))<1e-11
        assert abs((p[0]+p[2])-(q[0]+q[2]))<1e-11
        for model,z in zip(("coherent","dephased"),(p,q)):
            rows.append(dict(case=case,model=model,phase_pi=phase/np.pi,
                             quiet=z[0],only_B=z[1],only_A=z[2],both=z[3],tv=abs(p-q).sum()/2))
save("paired-data",rows)
save("paired-tests",tests)
print(rows[:2])
fig,(a,b)=figure("paired","Two local mixers reveal a relative phase in the joint record")
for ax,case,lab in [(a,"main","Mean per mode 0.08"),(b,"held","Unequal efficiencies, mean 0.37")]:
    for model,col,ls in [("coherent",blue,"-"),("dephased",orange,"--")]:
        d=[x for x in rows if x["case"]==case and x["model"]==model]
        ax.plot([x["phase_pi"] for x in d],[100*x["both"] for x in d],
                ls,color=col,label=model.title(),lw=2)
    ax.set_title(lab,fontsize=10)
    ax.set_xlabel("Relative phase / π")
    ax.set_ylim(bottom=0)
    ax.legend(loc="upper center",fontsize=9)
a.set_ylabel("Both counters fire (% of all trials)")
finish(fig,"paired")
