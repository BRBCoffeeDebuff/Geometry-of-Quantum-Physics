"""Optional search only. The proof in rmsclock.py needs no optimizer.
Run from the repository root. No files are written. LP values are tentative.
"""
import numpy as np
from scipy.optimize import linprog
a=.30
g=np.arcsin(a)
k=np.cos(g)
h=g/2
L=np.pi/4+h
tau=np.array([-L,-h,0,h,L])
E=np.r_[np.arange(0,7,.005),np.arange(7.,50.,.1),np.arange(50,110,.5)]
X=np.array([[0,1.],[1,0]])
Y=np.array([[0,-1j],[1j,0]])
def gen(penalty):
    return np.kron(np.diag([0,1,-k,0,0]),X)+np.kron(np.diag([0,0,-k,1,0]),Y)-np.diag([0,penalty,0,0,0,0,0,0,penalty,0])
y=[]
for i in range(5):
    for j in range(i,5-i):
        R=np.zeros((5,5))
        R[i,j]=R[j,i]=R[4-i,4-j]=R[4-j,4-i]=1
        y.append(R)
for i in range(5):
    for j in range(i+1,4-i):
        R=np.zeros((5,5),complex)
        R[i,j]=R[4-i,4-j]=1j
        R[j,i]=R[4-j,4-i]=-1j
        y.append(R)
y=np.array(y)
Op=np.kron(y,np.eye(2))
v=np.exp(-1j*E[:,None]*tau)
cos=np.einsum('xi,kij,xj->xk',v.conj(),y,v).real
F=np.c_[cos,-E**2,-np.ones(len(E))]
def solve(p):
    O=gen(p)
    def cuts(V):
        return np.c_[-np.einsum('ix,kij,jx->xk',V.conj(),Op,V).real,np.zeros((V.shape[1],2))],-np.diag(V.conj().T@O@V).real
    A,b=cuts(np.eye(10))
    for it in range(300):
        res=linprog([0.]*len(y)+[1.,1.],np.vstack((A,F)),np.r_[b,np.zeros(len(F))],bounds=[(-200,200)]*len(y)+[(0,10),(-10,10)],method='highs')
        assert res.success,res.message
        x=res.x
        mat=np.tensordot(x[:-2],Op,(0,0))-O
        vals,vecs=np.linalg.eigh(mat)
        if it%25==0:print(p,it,res.fun,vals[0],x[-2],flush=True)
        if vals[0]>-1.e-6:break
        aa,bb=cuts(vecs[:,vals<0])
        A=np.vstack((A,aa));b=np.r_[b,bb]
    Y=np.tensordot(x[:-2],y,(0,0))
    print('cost',res.fun,x[-2:], 'active',E[np.where(abs(F@x)<1.e-7)])
    print(x,vals[0])
    print("Rounded certificate candidate, before diagonal padding",np.round(Y,5))
solve(18)

# Independently try to attain a large value with four energy levels.
import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize,brentq
a=.30
h=np.arcsin(a)/2
L=np.pi/4+h
T=2*L
k=np.cos(2*h)
t=np.array([0,L-h,L,L+h,T])
c=np.array([1.,-np.sqrt(2)*k,1.])
angles=np.array([0,np.pi/4,np.pi/2])
def signs(paths):
    a,b=paths[0:2,1:4],paths[2:4,1:4]
    return 2*np.real(np.exp(-1j*angles)*np.sum(a.conj()*b,axis=0))
def spec(high):
    def test(d):
        w=(1-d*d)/(high**2-d*d)
        return (1-w)*np.cos(T*d)+w*np.cos(T*high)
    d=brentq(test,.69,.96,xtol=2.e-15)
    w=(1-d*d)/(high**2-d*d)
    E=np.array([d,-d,high,-high])
    u=np.sqrt(np.array([1-w,1-w,w,w])/2)
    S=u[:,None]*np.exp(-1j*E[:,None]*t)
    A=S[:,[0,4]]
    # Two complementary directions from cosine and sine parity at the middle.
    e0=np.sqrt(1-w)*np.cos(L*d)
    e1=np.sqrt(w)*np.cos(L*high)
    o0=np.sqrt(1-w)*np.sin(L*d)
    o1=np.sqrt(w)*np.sin(L*high)
    N=np.exp(-1j*L*E[:,None])*np.array([[e1,o1],[e1,-o1],[-e0,-o0],[-e0,o0]])
    assert np.linalg.norm(N.conj().T@A)<1.e-9
    return E,w,S,A,N
def embed(A,N,z):
    a,b,d,e,f,g=z
    W=np.array([[np.exp(1j*b)*np.cos(a),-np.sin(a)],
                [np.sin(a),np.exp(-1j*b)*np.cos(a)]])
    U=np.exp(1j*g)*np.array([[np.exp(1j*e)*np.cos(d),-np.exp(-1j*f)*np.sin(d)],
               [np.exp(1j*f)*np.sin(d),np.exp(-1j*e)*np.cos(d)]])
    V=np.eye(4,dtype=complex)
    V[2:,2:]=W
    return V[:,[0,2]]@A.conj().T+V[:,[1,3]]@U@N.conj().T
def optimize(high,starts):
    E,w,S,A,N=spec(high)
    def objective(z):
        return -signs(embed(A,N,z)@S)@c
    best=min([minimize(objective,x,method="BFGS",tol=1.e-9) for x in starts],key=lambda f:f.fun)
    return -best.fun, best.x, w
rng=np.random.default_rng(75016)
for high in [2.,3.,4.,4.4,4.5,5.,6.,12.3,25.,100.]:
    print(high,optimize(high,rng.uniform(-np.pi,np.pi,size=(4,6))),flush=True)
