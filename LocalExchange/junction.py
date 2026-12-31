"""Direct star graph with optional explicit bits. Compare amplitudes including a reference."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh_tridiagonal
# SciPy 1.17 expm_multiply can estimate power norms via onenormest.
# That estimator uses the legacy NumPy stream, separate from the probe.
np.random.seed(621232)
rng=np.random.default_rng(621232)
def projector(v): return np.outer(v,v.conj())
e,f=np.eye(2,dtype=complex)
binary=np.array([projector(e),projector(f)])
angles=np.arange(3)*2*np.pi/3
u=np.array([(e+np.exp(1j*th)*f)/np.sqrt(2) for th in angles])
trine=np.array([np.sqrt(2/3)*projector(x) for x in u])
Q=np.linalg.qr(rng.normal(size=(6,2))+1j*rng.normal(size=(6,2)))[0]
xi=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
singlet=(np.outer(e,f)-np.outer(f,e))/np.sqrt(2)
design=[
    ('binary',binary,(np.sqrt(.7)*e+np.sqrt(.3)*f)[:,None]),
    ('zero',binary,e[:,None]),('aligned',trine,u[0,:,None]),
    ('orthogonal',trine,((e-f)/np.sqrt(2))[:,None]),
    ('complex',trine,((e+1j*f)/np.sqrt(2))[:,None]),
    ('singlet',binary,singlet),('general',Q.reshape(3,2,2),xi/np.linalg.norm(xi))]
def star(K,d,L,psi,explicit,t):
    m=len(K)
    # Two state components at each vertex. Apply X_j only at the corresponding contact.
    R=2**m if explicit else 1
    V=1+L*m
    rows=[]; cols=[]; vals=[]
    def link(out,src,b,a,x):
        rows.append(out*R+b);cols.append(src*R+a);vals.append(x)
    for j,k in enumerate(K):
        for bit in range(R):
            for a in range(2):
                for b in range(2):
                    link(2*(1+L*j)+b,a,bit^(1<<j) if explicit else 0,bit,k[b,a])
                for site in range(1,L):
                    h=2*(site+L*j)+a
                    link(h+2,h,bit,bit,1.)
    T=coo_matrix((vals,(rows,cols)),shape=(2*V*R,)*2).tocsr()
    if explicit:
        lift=sum(x*((np.arange(R)>>j)&1) for j,x in enumerate(d))
        diag=np.tile(lift,2*V)
    else:diag=np.repeat(np.r_[0.,np.repeat(d,L)],2)
    H=T+T.conj().T+diags(diag)
    z=np.zeros((V,2,R,psi.shape[1]),complex)
    z[0,:,0]=psi
    y=expm_multiply(-1j*t*H,z.reshape(2*V*R,-1)).reshape(z.shape)
    bits=np.sum(abs(y)**2,axis=(0,1,3))
    multi=sum(x for j,x in enumerate(bits) if j.bit_count()>=2)
    return y[0,:,0],np.array([y[1+j*L:1+(j+1)*L,:,1<<j if explicit else 0] for j in range(m)]),multi
def radial(L,d,t):
    E,V=eigh_tridiagonal(np.r_[0.,np.full(L,d)],np.ones(L))
    return V@(V[0]*np.exp(-1j*E*t))
tests=[];rows=[];curves=[]
for name,K,psi in design:
    m=len(K)
    assert np.linalg.norm(sum(k.conj().T@k for k in K)-np.eye(2))<1.e-10
    for d in [0.,.5,1.,1.5]:
        for L,bits in [(6,True),(36,False),(80,False),(128,False)]:
            source,y,co=star(K,[d]*m,L,psi,bits,20.)
            v=radial(L,d,20.)
            err=np.linalg.norm(y-(K@psi)[:,None]*v[None,1:,None,None])+np.linalg.norm(source-psi*v[0])
            miss=np.linalg.norm(source)**2
            tests.append(dict(case=name,L=L,d=d,explicit=int(bits),multiple=co,miss=miss,error=err))
            assert err+co<1.e-9
        for altered in [False,True] if name in ['aligned','orthogonal','complex'] and d==.5 else [False]:
            gaps=np.full(m,d)
            if altered:
                gaps[1]=1.5
                source,y,co=star(K,gaps,L,psi,False,20.)
            if altered or (name in ['singlet','binary','aligned'] and d==.5):
                s2,z2,multiple=star(K,gaps,80,psi,True,20.)
                err=np.linalg.norm(z2-y[:,:80])+np.linalg.norm(s2-source)+np.linalg.norm(y[:,80:])
                tests.append(dict(case=name+('_altered' if altered else ''),L=80,d=d,explicit=1,
                                  multiple=multiple,miss=np.linalg.norm(s2)**2,error=err))
                assert err+multiple<1.e-9
            rates=np.sum(abs(y)**2,axis=(1,2,3))
            miss=np.linalg.norm(source)**2
            assert abs(miss+sum(rates)-1)<1.e-9
            rows.append(dict(case=name,base=d,arm2=gaps[1],none=miss,port1=rates[0],port2=rates[1],
                             port3=rates[2] if m==3 else '',joint01=np.sum(abs(y[0,:,:,1])**2) if name=='singlet' else '',
                             joint10=np.sum(abs(y[1,:,:,0])**2) if name=='singlet' else ''))
save('junction-data',rows)
save('junction-tests',tests)
for t in np.linspace(0,45,181):
    for d in [.5,1.,1.5]:
        miss=abs(radial(160,d,t)[0])**2
        curves.append(dict(t=t,d=d,miss=miss,a=(1-miss)*2/3,b=(1-miss)/6,c=(1-miss)/6))
save('junction-series',curves)
fig,(a,b)=figure('junction','One junction, three possible marks and a chance of no mark',size=(10.6,3.85))
sel=[r for r in curves if r['d']==.5 and r['t']<=10]
for key,label,col in [('miss','No mark',gray),('a','Aligned',blue),('b','Each other',orange)]:
    a.plot([r['t'] for r in sel],[r[key] for r in sel],label=label,color=col)
a.set(title='Aligned trine, cost 0.5',xlabel='Time in inverse hopping units',ylabel='Probability per launch')
a.legend(fontsize=8)
for d,col in zip([.5,1.,1.5],[blue,orange,green]):
    sel=[r for r in curves if r['d']==d]
    b.plot([r['t'] for r in sel],[r['miss'] for r in sel],label=f'Cost {d:g}',color=col)
b.axhline(25/81,ls='--',color=gray,label='Limit for cost 1.5')
b.set(title='Same timing law for every input',xlabel='Time in inverse hopping units',ylabel='No mark probability')
b.legend(fontsize=8)
finish(fig,'junction')
print(max(r['error'] for r in tests))
