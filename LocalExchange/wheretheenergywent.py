"""Transport at exact replacement. Evolve reference and unreferenced preparations."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom

name='wheretheenergywent'
rng=np.random.default_rng(76018)
data,probes=[],[]
def phase_swap(n,ph=None):
    u=np.eye(n*n,dtype=complex).reshape(n,n,n,n).transpose(1,0,2,3).reshape(n*n,n*n)
    return u if ph is None else u*ph.ravel()
def reduced(t,keep):
    a=np.moveaxis(t,keep,range(len(keep))).reshape(np.prod([t.shape[i] for i in keep]),-1)
    return a@a.conj().T

def analyze(label,h,k,u,b):
    # h on incident and returned train, k on memory before and after the unitary
    L,m=len(h),len(k)
    assert np.linalg.norm(u.conj().T@u-np.eye(L*m))<1e-9
    sig=b@b.conj().T
    assert abs(np.trace(sig)-1)<1e-9
    H=np.diag(np.add.outer(h,k).ravel())
    conservation=np.linalg.norm(H@u-u@H)
    t=np.einsum('yzxc,ce->xyze',u.reshape(L,m,L,m),b)/np.sqrt(L)
    j,y,rho,ze,e=(reduced(t,i) for i in [[0,1],[1],[1,2],[2,3],[3]])
    gap=np.linalg.norm(j-np.kron(np.eye(L)/L,y))
    dyz=np.linalg.norm(rho-np.kron(y,np.eye(m)/m))
    dze=np.linalg.norm(ze-np.kron(np.eye(m)/m,e))
    predicted=k.mean()-h.mean()
    delta=np.kron(np.eye(L),np.diag(k))@u-u@np.kron(np.diag(h),np.eye(m))-predicted*u
    support=np.linalg.norm(delta@np.kron(np.eye(L),b))
    unresolved=0
    errors=[]
    for i in range(L):
        inp=np.kron(np.diag(np.eye(L)[i]),sig)
        out=(u@inp@u.conj().T).reshape(L,m,L,m).trace(axis1=0,axis2=2)
        dist=out.diagonal().real
        wrong=sum(dist[abs(k-h[i]-predicted)>1e-8])
        errors.append(wrong)
        for z,p in enumerate(dist):
            probes.append(dict(case=label,x=i,z=z,energy=h[i],stored=k[z],prob=p))
        unresolved+=dist@((k-h[i]-predicted)**2)/L
    assert abs(unresolved-support**2/L)<1e-9
    if m==L and conservation<1e-9 and gap<1e-9:
        assert max(dyz,dze,support,max(errors))<1e-9
        assert np.allclose(np.sort(k),np.sort(h)+predicted)
    v=np.eye(L)[0]+np.eye(L)[-1]
    out=u@np.kron(np.outer(v,v)/2,sig)@u.conj().T
    contrast=2*abs(out.reshape(L,m,L,m).trace(axis1=0,axis2=2)[0,-1])
    data.append(dict(case=label,L=L,m=m,energy_defect=conservation,replacement_error=gap,
                     YZ_error=dyz,ZE_error=dze,offset=predicted,on_support=support,
                     unrestricted=np.linalg.norm(delta),mean_wrong=np.mean(errors),
                     excess_second_moment=unresolved,outer_fringe=contrast))
    return gap,contrast

h=np.arange(2)
u=phase_swap(2)
cz=phase_swap(2,np.array([[1,1],[1,-1]]))
mix=np.eye(2)/np.sqrt(2)
analyze('exchange',h,h,u,mix)
assert analyze('phase exchange',h,h,cz,mix)[1]<1e-9
analyze('broken energy',h,h,np.kron(np.eye(2),np.eye(2)[::-1])@u,mix)
analyze('identity',h,h,np.eye(4),mix)
analyze('wrong spectrum',h,2*h,np.diag([1,1,1,-1]),mix)
analyze('tilted',h,h,np.cos(.08)*cz+1j*np.sin(.08)*np.eye(4),mix)
# One extra two-state cell with independent fluctuations
v=np.eye(8).reshape([2]*6).transpose(1,0,2,3,4,5).reshape(8,8)
analyze('spare cell',h,np.array([0,1,1,2]),v,np.eye(4)/2)
# A singular, nonstationary memory. Conditional phase depends on parity.
for spectra in [np.arange(4),np.array([0,0,2,2])]:
    ph=np.exp(1j*rng.uniform(0,2*np.pi,(4,2)))[:,[0,1,0,1]]
    gate=phase_swap(4,ph)
    b=np.array([[1,0],[0,1],[1j,0],[0,-1]],complex)/2
    tag='degenerate' if spectra[1]==0 else 'ladder'
    assert analyze(tag,spectra,3+spectra,gate,b)[0]<1e-9
    analyze(tag+' full',spectra,3+spectra,gate,np.diag([.1,.2,.3,.4])**.5)
    analyze(tag+' coherent',spectra,3+spectra,gate,np.ones((4,1))/2)
# Freedom on inaccessible levels. Mix |0,3> and |1,2> before exchange.
v=np.eye(16)
v[:,[3,6]]=v[:,[6,3]]
analyze('outside support',np.arange(4),np.arange(4),phase_swap(4)@v,
        np.array([[1],[1j],[0],[0]])/np.sqrt(2))
assert data[-1]['unrestricted']>.1 and data[-1]['on_support']<1e-9
# Reversible classical replacement can retain a phase.
v=np.zeros((16,16))
for a,b,c,d in np.ndindex(2,2,2,2):
    v[8*c+4*(b^d)+2*a+d,8*a+4*b+2*c+d]=1
gap,_=analyze('classical only',np.array([0,0,1,1]),np.array([0,1,1,2]),v,np.eye(4)/2)
assert gap>.1
for i in range(4):
    assert np.all(v[:,4*i:4*i+4].reshape(4,4,4).sum((1,2))==1)
save(name+'-data',data)
save(name+'-controls',probes)
N=1000
cut=int(binom.isf(.001,N,.01))+1
rows=[]
for p in [.01,.09,.1,.5]:
    draws=rng.binomial(N,p,20000)
    rows.append(dict(shots=N,observed_rate=p,reject_at=cut,exact=binom.sf(cut-1,N,p),
                     miss=binom.cdf(cut-1,N,p),simulated=np.mean(draws>=cut)))
assert rows[0]['exact']<=.001 and rows[1]['exact']>.95
save(name+'-trials',rows)
fig,(a,b)=figure(name,'Energy can arrive intact while a phase disappears',(9.7,4))
p=np.array([r['prob'] for r in probes if r['case']=='ladder']).reshape(4,4)
a.imshow(p.T,cmap='Blues',origin='lower',vmin=0,vmax=1)
a.set(xticks=range(4),yticks=range(4),yticklabels=range(3,7),
      xlabel='Incident energy',ylabel='Final memory energy',title='Four levels, offset of three')
for i in range(4):
    a.text(i,i,'1',ha='center',va='center',color='white')
ang=np.linspace(0,2*np.pi,181)
for row,c in zip(data[:2],[blue,orange]):
    b.plot(ang,(1+row['outer_fringe']*np.cos(ang))/2,color=c,label=row['case'])
b.set(xlabel='Phase of the two-level analyzer',ylabel='Plus probability',
      xticks=[0,np.pi,2*np.pi],xticklabels=['0','π','2π'],title='Same energy for both operations')
b.legend(loc='lower right',fontsize=9)
finish(fig,name)
