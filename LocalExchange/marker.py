"""A fixed Hermitian link acting on a separate two-state memory."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import jv
from scipy.sparse import diags,kron,eye
from scipy.sparse.linalg import expm_multiply

m=6
times=np.linspace(0,30,121)
def theory(t):
    j=np.arange(m)
    return 1-np.sum((jv(j,2*t)+jv(j+2,2*t))**2)
def gate(angle):
    return np.array([[np.cos(angle),-np.sin(angle)],[np.sin(angle),np.cos(angle)]])
def run(n,U):
    d=U.shape[0]
    T=diags(np.ones(n-1),-1,shape=(n,n),format="lil")
    T[m,m-1]=0.
    bond=diags(np.eye(n-1)[m-1],-1,shape=(n,n))
    F=kron(T,eye(d))+kron(bond,U)
    H=(F+F.conj().T).tocsr()
    state=np.zeros(n*d,complex)
    if d==2: state[0]=1
    else: state[[0,2]]=2**-.5
    wave=expm_multiply(-1j*H,state,start=0,stop=30,num=121)
    p=wave.reshape(len(times),n,d)
    on=np.sum(abs(p[:,:,1::2])**2,axis=(1,2))
    near=np.sum(abs(p[:,m-1:m+1,:])**2,axis=(1,2))
    back=expm_multiply(20j*H,wave[80])
    return p,on,near,float(abs(state.conj()@back)**2)

ref=np.array([theory(t) for t in times])
checks=[]
for n in (12,48,96,192):
    v,on,near,undo=run(n,gate(np.pi/2))
    err=max(abs(on-ref))
    checks.append(dict(sites=n,late=on[80],max_error=err,reverse=undo))
    if n>=96: assert err<1.e-9 and abs(undo-1)<1.e-9
    if n==12: small=on
save('marker-steps',checks)
U=np.eye(4)
U[2:,2:]=gate(np.pi/2)
p,cond,_,recover=run(192,U)
plus=np.sum(abs(p[:,:,:2]+p[:,:,2:])**2,axis=(1,2))/2
no=run(192,gate(0))[1]
half=run(192,gate(np.pi/4))[1]
assert max(abs(cond-ref/2))<1.e-9 and max(abs(plus-1+ref/2))<1.e-9
assert max(no)<1.e-9 and max(abs(half-ref/2))<1.e-9 and abs(1-recover)<1.e-9
rows=[dict(time=t,infinite=r,flip=o,local=l,ungated=x,partial=h,conditional=c,
           plus=b,reflect=s) for t,r,o,l,x,h,c,b,s in zip(times,ref,on,near,no,half,cond,plus,small)]
save('marker-data',rows)
print(rows[80],recover)
save('marker-probes',[dict(**rows[80],conditional_reversal=recover)])
fig,(a,b)=figure('marker','A wave can leave the detector while the bit stays set',size=(9.8,3.8))
a.plot(times,on,label='Memory reads one',color=blue)
a.plot(times,near,label='Wave on sites 5 or 6',color=orange)
a.set(title='One gate, long line',ylabel='Probability',xlabel='Time in inverse hopping units')
b.plot(times,ref,color=blue,label='Long line')
b.plot(times,small,color=green,label='12 sites')
b.set(title='A reflection can undo the mark',ylabel='Probability of reading one',xlabel='Time in inverse hopping units')
for ax in (a,b):ax.legend(fontsize=8,loc='lower center',ncol=2,bbox_to_anchor=(.5,-.38))
finish(fig,'marker')
