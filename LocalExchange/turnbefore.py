"""One meter after randomized modal mixing. Compare field histories and quantum occupations."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
from itertools import permutations,product
name='turnbefore'
rng=np.random.default_rng(77016)
def score(r):
    return .5+(r[...,0]+r[...,1]-r[...,2]-r[...,3])/4
def haar(n):
    # Normalize a complex Gaussian column and complete it with a random phase.
    col=rng.normal(size=(n,2))+1j*rng.normal(size=(n,2))
    a,b=(col/np.linalg.norm(col,axis=1)[:,None]).T
    phase=np.exp(2j*np.pi*rng.random(n))
    return np.stack([a,-b.conj()*phase,b,a.conj()*phase],axis=1).reshape(n,2,2)
psi=np.array([[1.,0],[0,np.exp(1j*np.pi/4)],[1,np.exp(1j*np.pi/4)],
              [1/np.sqrt(2),np.exp(1j*np.pi/4)/np.sqrt(2)]])
def rates(U):
    z=U@psi.T
    peak=np.max(abs(z)**2,axis=1)>=.85
    ratio=2*z[:,0]*z[:,1].conj()
    n2=np.sum(abs(z)**2,axis=1)
    polar=np.stack([ratio.real,ratio.imag,abs(z[:,0])**2-abs(z[:,1])**2],axis=1)/n2[:,None,:]
    axis=np.max(abs(polar),axis=1)>.99
    return peak,axis
N=262144
U=haar(N)
assert np.max(abs(U.conj().transpose(0,2,1)@U-np.eye(2)))<1e-12
peak,axis=rates(U)
rows=[]
def record(label,r):
    rows.append(dict(case=label,left=r[0],right=r[1],both=r[2],half=r[3],success=score(r)))
for label,m in [('unchanged',np.eye(2)[None]),('swap only',np.array([np.eye(2),np.eye(2)[::-1]]))]:
    p,a=rates(m)
    record(label+' peak',p.mean(0))
    record(label+' narrow lobes',a.mean(0))
record('Haar peak',peak.mean(0))
record('Haar narrow lobes',axis.mean(0))
record('Haar peak analytic',np.array([.3,.3,1.,.3]))
record('Haar lobes analytic',np.repeat(.03,4))
checks=[]
for m,expect,tag in [(peak,[.3,.3,1.,.3],'peak'),(axis,[.03]*4,'angular')]:
    for j in [1024,8192,65536,N]:
        v=score(m[:j].astype(float))
        err=np.max(abs(m[:j].mean(0)-expect))
        checks.append(dict(reader=tag,n=j,max_rate_error=err,success=v.mean(),se=v.std()/np.sqrt(j)))
    assert err<.003
save(name+'-checks',checks)
# Rotate a Bloch vector by every signed coordinate permutation of determinant one.
rot=[]
for p in permutations(range(3)):
    for signs in product([-1,1],repeat=3):
        R=np.eye(3)[list(p)]*signs
        if np.linalg.det(R)>.5:rot.append(R)
rot=np.array(rot)
bvec=np.array([[0,0,1],[0,0,-1],[2**-.5,2**-.5,0],[2**-.5,2**-.5,0]])
v=rot@bvec.T
moments=[]
for k in range(4):
    w=v[:,:,k]
    moments.append(dict(input=k,first=np.linalg.norm(w.mean(0)),second=np.linalg.norm(w.T@w/24-np.eye(3)/3),
                        fourth=np.mean((w**4).sum(1)),prob=np.mean(abs(w).max(1)>.99)))
assert len(rot)==24 and max(z['second'] for z in moments)<1e-12
record('24 rotations, narrow lobes',np.mean(abs(v).max(1)>.99,axis=0))
assert rows[-1]['success']==1
save(name+'-moments',moments)
# Receiver tracks a time label unaffected by any rotation of polarization.
record('temporal peak, polarization only',np.array([1.,1.,1.,0.]))
save(name+'-data',rows)

# Pull the same transmission through the two-mode unitary, then use output losses.
eta=np.array([.98,.94])
d=.01
def quantum(t):
    singles=1-.96*(t*eta[0]+(1-t)*eta[1])
    rev=1-.96*((1-t)*eta[0]+t*eta[1])
    ps=[singles,rev]
    for tr in [.98,.50]:
        a,b=1-tr*eta
        ps.append(2*t*(1-t)*(a*a+b*b)+(2*t-1)**2*a*b)
    return 1-(1-d)*np.column_stack(ps)
def shell(tr):
    a,b=1-tr*eta
    return (a*a+a*b+b*b)/3
exact=1-(1-d)*np.array([1-.96*eta.mean()]*2+[shell(.98),shell(.50)])
quad=[]
for j in [1,2,4,8,16]:
    t,w=np.polynomial.legendre.leggauss(j)
    r=w@quantum((1+t)/2)/2
    quad.append(dict(order=j,left=r[0],right=r[1],both=r[2],half=r[3],p=score(r),error=max(abs(r-exact))))
    if j>1: assert max(abs(r-exact))<1e-9
assert max(abs(quantum(abs(U[:,0,0])**2).mean(0)-exact))<.003
save(name+'-quad',quad)
p0=.504
p1=.99*score(exact)-.004
n=30000
cut=int(binom.isf(.001,n,p0))+1
trials=[]
for label,p in [('conditional ceiling',p0),('nominal quantum',score(exact)),('controlled floor',p1),
                ('peak without mixing',.75),('finite orbit lobe',1.)]:
    counts=rng.binomial(n,p,50000)
    trials.append(dict(case=label,n=n,p=p,cut=cut,reject=binom.sf(cut-1,n,p),
                       miss=binom.cdf(cut-1,n,p),synthetic=np.mean(counts>=cut)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'Can a detector tell which mode carried the wave?',(11.4,4.2))
j=np.arange(4)
for i,c,dx,l in [(0,orange,-.18,'No mixer'),(4,blue,.18,'Fresh uniform mixer')]:
    a.bar(j+dx,[rows[i][k] for k in ['left','right','both','half']],.36,label=l,color=c)
a.set(xticks=j,xticklabels=['Left','Right','Both','Half total'],ylim=(0,1.26),ylabel='Click probability',
      title='A threshold on the brightest output mode')
a.legend(loc='upper center',ncol=2,fontsize=8)
scores=[rows[0]['success'],rows[2]['success'],rows[4]['success'],rows[8]['success'],rows[5]['success'],score(exact)]
b.bar(np.arange(6),scores,color=[orange,orange,blue,orange,blue,green],width=.67)
b.axhline(.5,ls='--',lw=1,color=gray)
for i,s in enumerate(scores): b.text(i,s+.026,f'{s:.3f}',ha='center',fontsize=8)
b.set(xticks=np.arange(6),xticklabels=['Peak\nfixed','Peak\nswap','Peak\nuniform','Lobes\n24 turns','Lobes\nuniform','Quantum\nuniform'],
      ylim=(0,1.15),ylabel='Success probability',title='Above half challenges the classical model')
finish(fig,name)
