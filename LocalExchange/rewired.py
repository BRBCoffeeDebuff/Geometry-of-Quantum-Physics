"""Directly average physical wirings of two launches with one joint reader."""
from common import np,save,figure,finish,blue,green,gray,orange
from itertools import permutations
from pathlib import Path
name='rewired'
p=np.genfromtxt(Path(__file__).with_name('repeatgate-settings.csv'),delimiter=',',skip_header=1)[:,4:8]
p/=p.sum(axis=1)[:,None]
W=p.T@p/len(p)
F=np.outer(p.mean(axis=0),p.mean(axis=0))
contrast=(W-F).trace()
N=4
perm=np.array(list(permutations(range(N))))
bits=((np.arange(16)[:,None]>>np.arange(N))&1)
Z=bits-bits.mean(axis=1)[:,None]
Y=Z[:,perm].transpose(1,0,2)
G=np.einsum('rai,sbi->rsab',Y,Y)
assert abs(G).max()<=1
eff=np.array([.78,.75,.70,.80])
dark=np.array([1,2,1,3])*1e-4
def marginal(a):
    miss=1-dark
    miss[a]*=1-eff[a]
    return np.prod(np.where(bits,1-miss,miss),axis=1)
def readers():
    rng=np.random.default_rng(8416)
    for mode in ['ideal','loss','dead','echo','copy','dark','random','coupled','reverse']:
        L=np.zeros((N,N,16,16))
        for i in range(N):
            for j in range(N):
                r=np.outer(marginal(i),marginal(j))
                if mode=='ideal': L[i,j,1<<i,1<<j]=1
                if mode=='loss': L[i,j]=r
                if mode=='reverse': L[i,j,1<<i,15-(1<<j)]=1
                if mode=='copy': L[i,j]=np.diag(marginal(i))
                if mode=='random': L[i,j]=rng.dirichlet(.1*np.ones(256)).reshape(16,16)
                if mode=='dark': L[i,j,5,12]=1
                if mode in ('dead','echo','coupled'):
                    for a,b in np.ndindex((16,16)):
                        if mode=='dead': L[i,j,a,b&~a]+=r[a,b]
                        if mode=='echo': L[i,j,a,b|a]+=r[a,b]
                        if mode=='coupled': L[i,j,a,(b^(2*a%16)) if (i+j)%2==0 else b]+=r[a,b]
        assert abs(L.sum(axis=(2,3))-1).max()<1e-12
        yield mode,L
def exact(L):
    A=np.zeros((N,N))
    B=np.zeros_like(A)
    for i,j in np.ndindex((N,N)):
        read=L[perm[:,None,i],perm[None,:,j]]
        v=(G*read).sum(axis=(2,3))
        A[i,j]=v.mean()
        B[i,j]=np.trace(v)/len(perm)
    return A,B
def coeff(L):
    return sum(Z[:,i]@L[i,j]@Z[:,j] for i,j in np.ndindex((N,N)))/(N-1)**2
def evaluate(mode,scheme,A,k):
    ref=A[0,0]/.75
    obs=((W-F)*A).sum()
    err=abs(A-ref*(np.eye(N)-.25)).max()
    return dict(mode=mode,wiring=scheme,calibration=ref,direct=k,
            residual=err,shared=(W*A).sum(),fresh=(F*A).sum(),difference=obs,forecast=ref*contrast)
data=[]
mat=[]
for mode,L in readers():
    k=coeff(L)
    A,B=exact(L)
    row=evaluate(mode,'independent',A,k)
    assert row['residual']<1e-10 and abs(k-row['calibration'])<1e-10
    data+=[row,evaluate(mode,'same',B,k)]
    for i,j in np.ndindex((N,N)):
        mat.append(dict(mode=mode,first=i,second=j,observed=A[i,j],common=B[i,j],
                        predicted=k*((i==j)-.25)))
# Informed reader always reports the second mark at the logical first label.
data.append(evaluate('informed','independent',np.full((N,N),.75),1.))
save(name+'-data',data)
save(name+'-matrix',mat)
trials=[]
for Np in [1024,4096,16384]:
    hd=2*np.sqrt(np.log(80)/Np)
    hk=(4/3)*np.sqrt(2*np.log(80)/Np)
    for mode in ['ideal','loss','dead','copy','reverse']:
        gamma=next(z['calibration'] for z in data if z['mode']==mode and z['wiring']=='independent')
        a=.93**2*contrast
        contam=2*(.94**2-.93**2)
        total=hd+a*hk+contam+.02
        trials.append(dict(pairs_per_arm=Np,mode=mode,gamma=gamma,ideal_difference=contrast,
                predicted=a*gamma,detect=hd,calibration=hk,extra=contam,external=.02,
                allowance=total,low=a*gamma-total,high=a*gamma+total))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'How much of the optical correlation reaches the records?',(10.6,4.15))
use=[z for z in data if z['wiring']=='independent' and z['mode']!='informed']
labels=[z['mode'] for z in use]
y=np.arange(len(use))
a.barh(y,[z['calibration'] for z in use],color=blue,height=.62)
a.set_yticks(y,labels)
a.invert_yaxis()
a.axvline(0,color=gray,lw=.8)
a.set(xlabel='Calibrated coefficient',title='Independent physical wirings')
b.barh(y,[next(z['residual'] for z in data if z['mode']==k and z['wiring']=='same') for k in labels],color=orange,height=.62)
b.set_yticks(y,labels)
b.invert_yaxis()
b.set(xlabel='Largest error in a predicted pair score',title='Reuse the same wiring twice')
finish(fig,name)
print(data[2],trials[6])
