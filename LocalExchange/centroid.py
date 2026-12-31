"""Recover an unknown slot mode from port signs and signed time differences."""
from common import np,save,figure,finish,blue,orange,green,gray

def norm(x):return np.asarray(x,complex)/np.linalg.norm(x)
def data(rho,shift=0.,order=6):
    # Physical counts computed via the interferometer and the two clocks.
    n=len(rho)
    u,w=np.polynomial.legendre.leggauss(order)
    q=w*(1+u)**2*3/8             # normalized ramp squared on a slot
    t=shift+np.arange(n)[:,None]+.1*u
    ref=rho.diagonal().real[:,None]*q
    records=[]
    for d in range(n):
        times=shift+np.arange(n+d)[:,None]+.1*u
        diff=times[:,:,None,None]-t[None,None,:,:]
        early=np.eye(n+d,n)
        late=np.roll(early,d,axis=0)
        means=np.zeros(2,complex)
        for phase in (1,1j):
            total=0.
            for sign in (-1,1):
                A=(early+sign*phase*late)/2
                rates=(A@rho@A.conj().T).diagonal().real[:,None]*q
                joint=rates[:,:,None,None]*ref[None,None,:,:]
                total+=joint.sum()
                means+=phase*sign*np.array([joint.sum(),(diff*joint).sum()])
            assert abs(total-1)<1.e-11
        records.append(means)
    return np.array(records).T

def theory(x):
    j=np.arange(len(x))
    m=j@(abs(x)**2)
    return np.array([[v[d:]@x[:len(x)-d].conj() for d in j] for v in (x,x*(j-m))])
def recover(first,second):
    n=len(first)
    if abs(first[-1])<1.e-13:raise ValueError("zero edge")
    mu=n-1-(second[-1]/first[-1]).real
    j=np.arange(n)
    C=np.r_[first[:0:-1].conj(),first]
    M=np.r_[(second-j*first)[:0:-1].conj(),second]
    # The Laurent polynomial identity gives a homogeneous system.
    B=np.column_stack([np.pad((k-mu)*C-M,(k,n-k-1)) for k in j])
    _,s,Vh=np.linalg.svd(B,full_matrices=False)
    x=Vh[-1].conj()
    return x*np.exp(-1j*np.angle(x[0])),s[-1],s[-2]
cases={'plus':[1,1j,1],'minus':[1,-1j,1],'polarity':[1,-1,1],
       'holdout':[1,2j,-1,1-1j],'double':[1,-2,1]}
rows=[]
for name,x in cases.items():
    x=norm(x)
    rho=np.outer(x,x.conj())
    for order in (2,4,8,16):
        for shift in (0,19.35):
            f=data(rho,shift,order)
            z,res,sep=recover(*f)
            err=np.linalg.norm(z-x)
            defect=abs(f-theory(x)).max()
            assert max(err,defect)<1.e-8
            for j,(c,m) in enumerate(f.T):
                rows.append(dict(name=name,nodes=order,shift=shift,delay=j,realC=c.real,imagC=c.imag,
                                 realM=m.real,imagM=m.imag,x=z[j].real,y=z[j].imag,
                                 error=err,defect=defect))
save("centroid-data",rows)
small=[]
for eps in np.geomspace(1,1.e-10,61):
    x=norm([eps,1j,1])
    base=data(np.outer(x,x.conj()))
    for bias in (0.,1.e-6):
        C,M=base.copy()
        M[-1]+=bias
        z,res,sep=recover(C,M)
        small.append(dict(edge=eps,bias=bias,mu_inferred=2-(M[-1]/C[-1]).real,
                          error=np.linalg.norm(z-x),ray=min(np.linalg.norm(z-x*np.exp(1j*np.angle(np.vdot(x,z)))),2.),
                          residual=res,second_singular=sep))
save("centroid-edges",small)
mix=[]
for p in (.25,.75):
    C,M=data(np.diag([p,1-p]))
    mix.append(dict(first_weight=p,dc=C[0].real,c1=abs(C[1]),m0=M[0].real,m1=abs(M[1]),
                    pair_late=p*(1-p),triple_late=p*(1-p)**2))
assert max(np.abs(M))<1.e-12 and abs(C[1])<1.e-12
save('centroid-mixed',mix)
fig,(A,B)=figure('centroid','A timing average can recover a missing phase',size=(10.2,3.65))
for name,col,sign in [('plus',blue,1),('minus',orange,-1)]:
    z=next(v for v in rows if v['name']==name and v['delay']==1)
    A.bar(np.arange(2)-sign*.18,[z['imagC'],z['imagM']],width=.34,color=col,
          label='Middle phase '+('+' if sign==1 else '−')+'90°')
A.axhline(0,color=gray,lw=.8)
A.set_xticks([0,1],['Port sign','Sign × time difference'])
A.set(ylim=(-.46,.65),ylabel='Mean at one slot of delay')
A.legend(fontsize=8)
for b,col in [(0.,blue),(1.e-6,orange)]:
    subset=[r for r in small if r['bias']==b]
    B.loglog([r['edge'] for r in subset],[max(r['ray'],1.e-16) for r in subset],color=col,
             label='No added bias' if not b else 'Bias of one part per million')
B.set(xlabel='Relative amplitude in first slot',ylabel='Reconstruction error')
B.legend(fontsize=8)
finish(fig,'centroid')
print(rows[1],small[-1])
