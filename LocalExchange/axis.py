"""Recover a fixed transverse flip direction from integrated local measurements."""
from common import np,save,figure,finish,blue,orange,green,gray
from numpy.polynomial.legendre import leggauss
J=np.array([[0.,1.],[-1.,0.]])
X=np.array([[0.,1.],[1.,0.]])
Y=np.array([[0.,-1j],[1j,0.]])
B=np.diag([0.,1.])
d=1.25
def matrices(n,phi):
    L=np.diag(np.ones(n-1),1)
    L[0,1]=0.
    C=np.zeros((n,n));C[0,1]=C[1,0]=1.
    return np.kron(L+L.T+np.diag(.25*(np.arange(n)>0)),np.eye(2))+np.kron(C,X*np.cos(phi)+Y*np.sin(phi))+np.kron(np.eye(n),d*B)
def column(H,T,theta,k):
    psi=np.r_[1,np.exp(1j*theta),np.zeros(len(H)-2)]/np.sqrt(2)
    e,V=np.linalg.eigh(H)
    w=V.conj().T@psi
    def value(t):
        a=(V*w)@np.exp(-1j*e*t)
        return 2*np.vdot(a[::2],a[1::2])
    def pair(z):return np.array([z.real,z.imag])
    if k:
        x,q=leggauss(k)
        means=pair(sum(b*value((1+r)*T/2) for r,b in zip(x,q))/2)
    else:
        A=V.conj().T@np.kron(np.eye(len(e)//2),X+1j*Y)@V
        f=(e[:,None]-e[None,:])*T/2
        means=pair(np.vdot(w,(A*np.exp(1j*f)*np.sinc(f/np.pi))@w))
    return pair(value(T)-value(0)),J@means*T
settings=[(t,th) for t in [2/3,4/3] for th in [0.,np.pi/2]]+[(1.,.8)]
def panel(n,change=False,k=0):
    cols=[column(matrices(n,1.3 if change and t>1 else .4),t,th,k) for t,th in settings]
    return np.array(cols).transpose(1,2,0)
def infer(D,A):
    R=D@(np.eye(A.shape[1])-np.linalg.pinv(A)@A)
    Q,s,v=np.linalg.svd(R)
    axis=Q[:,-1]
    if axis[0]<0:axis*=-1
    gain=axis@A
    return np.arctan2(*axis[::-1]),(axis@D)@gain/(gain@gain),s
def leftover(D,A,f):return np.linalg.svd(D-f*A,compute_uv=False)[-1]
def budget(count,f):
    return np.linalg.norm([np.sqrt(2)*(.024+.012*abs(f)*T) for T,_ in settings[:count]])
D,A=panel(36)
phi,w,s=infer(D[:,:4],A[:,:4])
assert abs(phi-.4)+abs(w-d)<1.e-8
assert abs(np.array([np.cos(phi),np.sin(phi)])@(D[:,4]-w*A[:,4]))<1.e-8
candidates=np.sort(np.linalg.eigvals(D[:,:2]@np.linalg.inv(A[:,:2])).real)
assert max(leftover(D[:,:2],A[:,:2],v) for v in candidates)<1.e-8
tests=[]
for n in [3,6,12,36]:
    for k in [0,3,8,24]:
        q,b=panel(n,k=k)
        p,f,m=infer(q[:,:4],b[:,:4])
        tests.append(dict(sites=n,nodes=k,phi=p,freq=f,defect=leftover(q,b,d),
                          matrix_err=np.linalg.norm(q-D)+np.linalg.norm(b-A)))
        if n>=12 and k in [0,24]:assert tests[-1]['matrix_err']<1.e-8
save('axis-tests',tests)
bad,ba=panel(36,True)
rows=[]
for count in [2,4,5]:
    for f in np.linspace(0,2,801):
        val=leftover(D[:,:count],A[:,:count],f)
        wrong=leftover(bad[:,:count],ba[:,:count],f)
        rows.append(dict(columns=count,candidate=f,defect=val,bad_axis=wrong,limit=budget(count,f)))
save('axis-data',rows)
save('axis-inputs',[dict(T=t,theta=th,dx=D[0,j],dy=D[1,j],int_x=-A[1,j],int_y=A[0,j]) for j,(t,th) in enumerate(settings)])
# A single spin viewed over a whole number of full turns.
alias=[]
for multiple in (1,2):
    H=multiple*(np.sqrt(3)/4*X+.5*B)
    z,a=np.array([column(H,2*np.pi,th,0) for th in (0.,np.pi/2)]).transpose(1,2,0)
    alias.append(dict(frequency=multiple*.5,T=2*np.pi,change=np.linalg.norm(z),
                      first=a[1,0],second=a[1,1],rank=np.linalg.matrix_rank(a,tol=1.e-9)))
    assert np.linalg.norm(z)<1.e-9 and abs(a[1,0]+1.5*np.pi)<1.e-9 and abs(a[1,1])<1.e-9
save('axis-alias',alias)
free=np.array([column(d*B,t,th,0) for t,th in settings]).transpose(1,2,0)
assert np.linalg.norm(free[0]-d*free[1])<1.e-9
fig,(a,b)=figure('axis','Can the readings separate a gap from a tilted contact?',size=(10.2,3.8))
for count,col,label in [(2,orange,'One duration'),(4,blue,'Two durations')]:
    r=[x for x in rows if x['columns']==count]
    a.plot([v['candidate'] for v in r],[v['defect'] for v in r],color=col,label=label)
    accepted=[v['candidate'] for v in r if v['defect']<=v['limit']]
    print(count,min(accepted),max(accepted))
a.set(xlim=(.85,1.85),ylim=(0.,.22),title='Two exact candidates become one',ylabel='Smallest singular value')
b.plot([v['candidate'] for v in r],[v['defect'] for v in r],color=blue,label='Fixed axis')
b.plot([v['candidate'] for v in r],[v['bad_axis'] for v in r],color=orange,label='Changed axis')
b.fill_between([v['candidate'] for v in r],0,[v['limit'] for v in r],color=gray,alpha=.18,label='Sampling and bias allowance')
b.set(title='Finite precision still matters',ylabel='Smallest singular value')
for ax in (a,b):
    ax.legend(fontsize=8)
    ax.set(xlabel="Candidate angular frequency")
finish(fig,'axis')
print(phi,w,s,candidates)
print('other',leftover(D[:,:4],A[:,:4],candidates[-1]),budget(4,candidates[-1]))
# Lipschitz margins between grid values.
delta=.0025/2
margin=min(v['bad_axis']-v['limit'] for v in r)-delta*(np.linalg.norm(ba[:,:4],2)+.012*np.sqrt(2*sum(t*t for t,q in settings[:4])))
assert margin>0.4
print("certified changed margin",margin)
