"""91R. Projection onto received modes and distances on missing modes."""
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.linalg import eigvalsh,dft
from scipy.stats import unitary_group
name="futurepart"
rng=np.random.default_rng(91018)


def four(theta):
    u=np.exp(1j*theta)
    return np.array([[1,1,1,1],[1,u,-1,-u],[1,-1,1,-1],[1,-u,-1,u]])/2


def audit(U,b,k):
    Z=U[k:,:b]
    V=U[k:,b:]
    A=U[:k,b:]
    P=np.linalg.pinv(A)@A
    M=V-Z@np.linalg.lstsq(Z,V,rcond=1e-11)[0]
    residue=np.max(abs(M.conj().T@M+P-np.eye(A.shape[1])))
    assert residue<1.e-8
    w,L=np.linalg.eigh(A@A.conj().T)
    L=L[:,w>1.e-10]
    best=[]
    for col in A.T:
        y=L.conj().T@col
        best.append(eigvalsh(np.outer(y,y.conj()),L.conj().T@A@A.conj().T@L)[-1])
    diff=np.max(abs(best-np.diag(P)))
    assert diff<1.e-8
    return dict(n=len(U),spare=b,stop=k,row_rank=L.shape[1],matrix_residual=residue,
                confidence_residual=diff,best_first=best[0],distance=np.linalg.norm(M[:,0])**2)


def observe(U):
    A=U[:2,1:]
    M=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
    p=abs(M@A)**2
    return np.vstack([p,1-p.sum(axis=0)])


scan=[]
for theta in np.linspace(0,np.pi,121):
    U=four(theta)
    cert=audit(U,1,2)
    ideal=1-.5*np.sin(theta/2)**2
    assert abs(ideal-cert['best_first'])<1e-8
    p=observe(U)
    A=U[:2,1:]
    v=np.linalg.solve(A@A.conj().T,A[:,0])
    q=abs(v.conj()@A)**2/np.vdot(v,v).real
    assert abs(q[0]/q.sum()-ideal)<1.e-8
    scan.append(dict(radians=theta,second_theta=theta/np.pi,confidence=cert['best_first'],
                     distance=cert['distance'],fixed_A=p[0,0],fixed_B=p[0,1],fixed_C=p[0,2],
                     fixed_conf=p[0,0]/p[0].sum(),optimized_A=q[0],optimized_B=q[1],optimized_C=q[2]))
save(name+'-data',scan)
checks=[]
for n in [4,5,8,12]:
    for b in [1,2,3]:
        if b>n-2:
            continue
        for lab,U in [('Fourier',dft(n,scale='sqrtn')),('generic',unitary_group.rvs(n,random_state=rng))]:
            for k in range(1,n):
                V=U.copy()
                R=unitary_group.rvs(n-k,random_state=rng) if k<n-1 else np.array([[1j]])
                V[k:]=R@V[k:]
                q=audit(U,b,k)
                z=audit(V,b,k)
                assert abs(q['distance']-z['distance'])<1e-8
                checks.append(dict(case=lab,**q,after=z['distance']))
save(name+'-held',checks)
U=four(np.pi/3)
out=[]
for tag in ['unchanged','last_flip','mix_tail','flip_C_alone','early_leak']:
    V=U.copy()
    if tag=='last_flip':
        V[3]*=-1
    elif tag=='mix_tail':
        V[2:]=np.array([[1,1j],[1j,1]])@V[2:]/np.sqrt(2)
    elif tag=='flip_C_alone':
        V[3,3]*=-1
    elif tag=='early_leak':
        V=four(0.)
    p=observe(V)
    if tag!='early_leak':
        assert np.max(abs(p-observe(U)))<1.e-8
    for i,lab in enumerate("ABC"):
        b=V[2:,0]
        q=V[2:,1+i]
        cost=np.linalg.norm(q-b*(np.vdot(b,q)/np.vdot(b,b)))**2
        out.append(dict(control=tag,label=lab,sum_port=p[0,i],other=p[1,i],silence=p[2,i],
                        tail_distance=cost,nonorthogonality=np.max(abs(V.conj().T@V-np.eye(4)))))
save(name+'-controls',out)
N=100000
threshold=.002+2*np.sqrt(np.log(800)/(2*N))
power=[]
for eta in [1,.95,.5,.15,.1,.05]:
    for dark in [0.,.002]:
        for arm,second in [('late',.125),('leak',0.)]:
            # Register a sum single only when accompanied by no corrupting gate.
            p,q=np.array([.125,second])*eta*(1-dark)
            vals=(rng.binomial(N,p,25000)-rng.binomial(N,q,25000))/N
            hit=abs(vals)>threshold
            power.append(dict(mode=arm,N_per_arm=N,eta=eta,corrupt=dark,mean=p-q,
                              critical=threshold,sample=vals.mean(),power=hit.mean(),
                              mc_se=hit.std()/np.sqrt(len(hit))))
save(name+'-power',power)
fig,(ax,bx)=figure(name,'What did the reader have when it answered?',(10.5,3.95))
x=[v['second_theta'] for v in scan]
for key,label,c in [('confidence','Best confidence for A',blue),('fixed_conf','Fixed sum port',green)]:
    ax.plot(x,[100*v[key] for v in scan],color=c,label=label)
ax.scatter([0],[100],color=blue)
ax.set(xlabel='Phase change in half-turns',ylabel='Correct among reports of A (%)',
       title='Change an arrived slot',ylim=(-2,104))
ax.legend(fontsize=8)
labs=['Original','Late flip','Late mix','Late flip\nC only','Early\nchange']
bottom=np.zeros(5)
for field,col,label in [('sum_port',blue,'Sum'),('other',orange,'Difference'),('silence','#dae2e8','Silence')]:
    h=100*np.array([r[field] for r in out if r['label']=='C'])
    bx.bar(np.arange(5),h,bottom=bottom,label=label,color=col,width=.68)
    bottom+=h
bx.set(xticks=range(5),xticklabels=labs,ylim=(0,118),ylabel='All C launches (%)',
       title='Which changes reach the early record?')
bx.tick_params(axis='x',labelsize=8)
bx.legend(fontsize=8,ncol=3,loc='upper center')
finish(fig,name)
