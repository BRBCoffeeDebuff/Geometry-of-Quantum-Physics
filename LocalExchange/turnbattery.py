"""Two finite shift drives. Exponentiate the complete Hamiltonian and integrate probability currents."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy import sparse
from scipy.sparse.linalg import expm_multiply
from scipy.integrate import simpson
from scipy.linalg import expm

name='turnbattery'
rng=np.random.default_rng(75002)
pi=np.pi


def full(c,angles,empty=False):
    # Order A, battery A, B, battery B. Include two empty guard levels.
    L=len(c)
    d=L+2
    D=2*d
    op=sparse.diags(np.ones(d-1),1,shape=(d,d))
    raise_lower=sparse.kron([[0.,0.],[1.,0.]],op,format='csr')
    G=(raise_lower-raise_lower.T)*.5
    A=sparse.kron(G,sparse.eye(D),format='csr')
    B=sparse.kron(sparse.eye(D),G,format='csr')
    Q=np.add.outer(np.arange(2),np.arange(d)).ravel()
    QA=np.repeat(Q,D)
    QB=np.tile(Q,D)
    for U in (A,B):
        for charge in (QA,QB):
            h=sparse.diags(charge,dtype=float)
            assert (U@h-h@U).nnz==0
    ab=np.zeros((2,d,2,d),complex)
    pad=0 if empty else 1
    for j in (0,1):
        ab[j,pad:L+pad,j,pad:L+pad]=c/np.sqrt(2)
    w=ab.ravel()
    if empty:
        assert abs(w[0])>0
    for a,b in angles:
        w=expm_multiply(a*A+b*B,w)
    assert abs(np.linalg.norm(w)-1)<1.e-11
    final=w.reshape(2,d,2,d).transpose(0,2,1,3).reshape(4,-1)
    rho=final@final.conj().T
    odd=(rho[1,1]+rho[2,2]).real
    fid=np.linalg.norm(final[0]+final[3])**2/2
    local=np.trace(rho.reshape(2,2,2,2),axis1=1,axis2=3)
    shift=np.linalg.norm(local-np.eye(2)/2)
    # Two conditional pointer gates on A, with all batteries retained.
    x=np.repeat([0,1],d*D)
    flag=0.
    for i in range(2):
        z=np.where(x==i,ab.ravel(),0.)
        for a,b in angles:
            z=expm_multiply(a*A+b*B,z)
        flag+=np.linalg.norm(z[x!=i])**2
    return odd,fid,shift,flag,w


def overlaps(c,j):
    return np.vdot(c[:-j,:-j],c[j:,j:]).real


def currents(c,n):
    # Each column is one total-energy sector. Compute all four signed edge fluxes.
    left=np.pad(c,((0,1),(0,1))).ravel()
    right=np.pad(c,((1,0),(1,0))).ravel()
    state=np.stack((left,0*left,0*left,right))/np.sqrt(2)
    K=np.array([[0,-.5],[.5,0.]])
    G=np.kron(K,np.eye(2))+np.kron(np.eye(2),K)
    R=expm(pi/n*G)
    integ=[]
    for j in range(n+1):
        flows=[2*G[y,x]*(state[y].conj()*state[x]).real for x,y in [(0,2),(1,3),(0,1),(2,3)]]
        integ.append([np.sum(np.abs(flows[:2])),np.sum(np.abs(flows[2:])),
                      np.sum(np.array(flows[:2])),np.linalg.norm(state)])
        state=R@state
    v=np.array(integ)
    assert max(abs(v[:,3]-1))<1.e-10 and max(abs(v[:,2]))<1.e-10
    total=simpson(v[:,:2],dx=pi/n,axis=0)
    assert abs(total[0]-total[1])<1.e-11
    return total[0]


def samples(L):
    k=np.arange(1,L+1)
    flat=np.ones((L,L))/L
    wave=np.sin(k*pi/(L+1))
    wave=wave/np.linalg.norm(wave)
    sharp=np.zeros_like(flat)
    sharp[L//2,L//2]=1
    rough=rng.random((L,L))
    for lab,c in [('sharp',sharp),('uniform',flat),('sine',np.outer(wave,wave)),
                  ('diagonal',np.eye(L)/np.sqrt(L)),('irregular',rough/np.linalg.norm(rough)),
                  ('opposite',flat*(-1.)**k[:,None])]:
        yield lab,c


data=[]
mesh=[]
for L in (1,2,4,8,13,16,32,64):
    for lab,c in samples(L):
        positive=lab!='opposite'
        tv=np.sum(abs(np.pad(abs(c)**2,((0,1),(0,1)))-np.pad(abs(c)**2,((1,0),(1,0)))))/2
        mid=(1-overlaps(c,1))/2
        ret=(1+overlaps(c,2))/2
        m,f0,dev,h0,_=full(c,[(pi/2,pi/2)])
        o,f,dev2,h,w=full(c,[(pi,pi)])
        v=full(c,[(pi,0),(0,pi)])[-1]
        werr=np.linalg.norm(v-w)
        assert max(abs(m-mid),abs(f-ret),o,werr,dev,dev2,abs(h-1),abs(h0-.5))<1.e-9
        for n in (16,64,256,1024):
            flux=currents(c,n)
            if L in (8,13):
                mesh.append(dict(width=L,law=lab,intervals=n,crossings=flux,minus_TV=flux-tv))
        if positive:
            assert abs(flux-tv)<1.e-9
        if lab=='opposite' and L>1:
            assert flux>tv+.1
        data.append(dict(width=L,law=lab,midpoint=m,final_fidelity=f,final_unequal=o,
                         TV=tv,mean_A_crossings=flux,wait_minus_follow_parity=1-tv if positive else '',
                         meter=h,state_error=werr,max_local_error=max(dev,dev2)))
save(name+'-data',data)
save(name+'-mesh',mesh)
edge=[]
for empty in [False,True]:
    c=np.ones((1,1))
    for a,b in [(0.,0.),(pi,0.),(pi,pi)]:
        m,f,d,z,_=full(c,[(a,b)],empty)
        edge.append(dict(initial_number=int(not empty),alpha=a,beta=b,mismatch=m,
                         fidelity=f,marginal_distance=d,flag=z))
assert abs(edge[-1]['flag']-.5)<1.e-11
save(name+'-edge',edge)

n=4096
p=next(row['midpoint'] for row in data if row['law']=='uniform' and row['width']==8)
margin=.02+np.sqrt(np.log(2000)/(2*n))
trials=[]
for label,q in [('coherent',p),('bias limit',p+.02),('loss',p*.98),
                ('dephased',.5),('dephased adverse',.48)]:
    records=rng.binomial(n,q,20000)/n
    trials.append(dict(law=label,n=n,rate=q,mean=records.mean(),margin=margin,
                       reject=(np.abs(records-p)>margin).sum(),repeats=len(records)))
save(name+'-trials',trials)

fig,(a,b)=figure(name,'Finite energy supplies change the paths and the interference',(11,4))
for lab,color,title in [('uniform',blue,'Independent flat'),('sine',orange,'Independent sine'),
                        ('diagonal',green,'Correlated flat'),('sharp',gray,'One number')]:
    rows=[v for v in data if v['law']==lab]
    for ax,key in [(a,'midpoint'),(b,'TV')]:
        ax.loglog([v['width'] for v in rows],[v[key] for v in rows],'-o',color=color,
                  ms=4,lw=2,label=title,base=2)
for ax in (a,b):
    ax.set_xticks([1,2,4,8,16,32,64],[1,2,4,8,16,32,64])
    ax.set_xlabel('Available initial levels per supply')
    ax.grid(axis='y',alpha=.2)
a.set(title='Joint measurement at half rotation',ylabel='Unequal arms')
b.set(title='Inferred in the minimal jump model',ylabel='Chance Alice changed arm')
a.legend(fontsize=8.5,loc='lower left')
finish(fig,name)
