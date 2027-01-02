"""All-launch energy mismatch. Independent unitary, Helstrom, and rotation checks."""
from common import np,save,figure,finish,blue,orange,gray,green
from scipy.linalg import expm,block_diag
from scipy.optimize import minimize_scalar
from pathlib import Path
import csv
rng=np.random.default_rng(620307)
def unitary(n):
    return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]

def limits(p,q):
    assert p>=-1.e-12 and p<=q*(1-q)+1.e-12
    a,b=p/q,p/(1-q)
    c=np.sqrt(max(0.,1-p/(q*(1-q))))
    return p/(1+np.sqrt(max(0.,1-4*p))),p/2+a*b/(2*(1+c)**2)

def inspect(U,k,q,reciprocal):
    n=2*k
    assert np.linalg.norm(U.conj().T@U-np.eye(len(U)))<1.e-9
    if reciprocal: assert np.linalg.norm(U-U.T)<1.e-9
    F=np.zeros((n,n),complex)
    sf,ff,total_signed=0.,0.,0.
    for i,w in enumerate([q,1-q]):
        cols=U[:,n*i:n*(i+1)]
        C=cols[2*n:,:]
        F+=w*C.conj().T@C
        x=w*np.linalg.norm(cols[(1-i)*n:(2-i)*n])**2/n
        # Alternate final energy coordinates.
        y=w*np.linalg.norm(C[1-i::2])**2/n
        sf+=y
        ff+=x
        total_signed+=(1-2*i)*(x+y)
    p,peak=np.linalg.eigvalsh(F)[[0,-1]]
    g,h=limits(max(0,p),q)
    assert sf>=p/2-1.e-9
    assert ff>=(h if reciprocal else g)-p/2-1.e-9
    return dict(floor=p,peak=peak,accepted_changes=sf,failed_changes=ff,
                total=sf+ff,signed=total_signed,free_min=g,balanced_min=h)

def model(k,p,q):
    # Rotate each independent pair of incident coordinates towards its common accepted row.
    n=2*k
    U=np.eye(2*n+k,dtype=complex)
    W=U.copy()
    d=np.array([q,1-q])
    v=np.sqrt(p/d)
    A=np.zeros((3,3))
    A[-1,:2]=A[:2,-1]=v/np.linalg.norm(v)*np.arcsin(np.sqrt(np.clip(p/(q*(1-q)),0,1)))
    S=expm(-1j*A)
    R=S[:2,:2]
    # Find the minimum-error binary measurement directly on the failure components.
    lam,V=np.linalg.eigh(R@np.diag([q,-(1-q)])@R.conj().T)
    T=V[:,::-1].conj().T
    def loss(t):
        B=np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]])@R
        return q*abs(B[1,0])**2+(1-q)*abs(B[0,1])**2
    opt=minimize_scalar(loss,method="bounded",bounds=(-np.pi/2,np.pi/2),options={'xatol':1.e-13})
    for a in range(k):
        J=np.ix_([2*a,n+2*a+1,2*n+a],[2*a,n+2*a+1,2*n+a])
        U[J]=S
        W[J]=block_diag(T,1.)@S
    return U,W,p/2+.5*opt.fun

scan,tests,controls,mixed=[],[],[],[]
for q in (.5,2/3,.8,.9):
    for s in np.linspace(.01,1,100):
        p=q*(1-q)*s
        g,h=limits(p,q)
        scan.append(dict(q=q,p=p,fraction=s,free=g,reciprocal=h,accept=p/2))
    for p in [1.e-5,.5*q*(1-q),q*(1-q),(.15 if q==.8 else .125 if q==2/3 else .72*q*(1-q))]:
        k=2
        U,W,num=model(k,p,q)
        g,h=limits(p,q)
        assert abs(num-g)<1.e-9
        for label,A,rec in [('balanced',U,True),('minimum',W,False)]:
            t=inspect(A,k,q,rec)
            assert abs(t['total']-(h if rec else g))<1.e-9 and abs(t['floor']-p)<1.e-9
            tests.append(dict(q=q,p=p,model=label,rotation_min=num,**{**t,"free_min":g,"balanced_min":h}))
try:
    limits(.17,.8)
    raise RuntimeError("accepted impossible success")
except AssertionError:
    pass

# Break the independent triple layout by mixing coordinates within each energy sector.
for k in [1,2,3,5]:
    for q in [.5,.8]:
        U,W,_=model(k,.6*q*(1-q),q)
        for rec in [False,True]:
            gaps=[]
            for j in range(80):
                X=unitary(5*k)
                A=X.T@X if rec else X
                w=inspect(A,k,q,rec)
                key='balanced_min' if rec else 'free_min'
                gaps.append(w['total']-w[key])
                n=2*k
                basis=unitary(n)
                D=block_diag(basis,basis,unitary((k+1)//2) if k==1 else np.eye(k))
                C=D.T@(U if rec else W)@D
                w=inspect(C,k,q,rec)
                assert abs(w['total']-w[key])<1.e-9
            mixed.append(dict(k=k,q=q,reciprocal=rec,random=len(gaps),mixed=len(gaps),minimum_slack=min(gaps)))

# Replay the detuned star from the saved bare couplings, without fitting any amplitudes.
with (Path(__file__).resolve().parent/"detuned-data.csv").open() as fp:
    row=next(r for r in csv.DictReader(fp) if float(r['split'])==1.)
H=np.diag(np.array([0.]*4+[1.]*4+[0.,1.]))
for a in range(2):
    for i in range(2):
        j=4*i+2*a+i
        H[8+a,j]=H[j,8+a]=float(row[f'g{a}{i}'])
controls.append(dict(model='static detuned',**inspect(expm(-1j*H),2,2/3,True)))
# Additional accepted rows allow a distinct, exactly resonant construction.
q=2/3
H=np.zeros((12,12))
for a in range(4):
    i=a//2
    H[8+a,4*i+a]=H[4*i+a,8+a]=np.arcsin(np.sqrt(.125/[q,1-q][i]))
U=expm(-1j*H)
E=np.repeat([0,1,0,1],[4,4,2,2])
assert np.linalg.norm((E[:,None]-E[None,:])*U)<1.e-10
C=U[8:,:8]
assert np.linalg.norm(sum(w*b.conj().T@b for w,b in zip([q,1-q],np.hsplit(C,2)))-np.eye(4)*.125)<1.e-10
controls.append(dict(model='extra outputs',floor=.125,peak=.125,accepted_changes=0.,failed_changes=0.,
                     total=0.,signed=0.,free_min='',balanced_min=''))
save("failed-data",scan)
save("failed-tests",tests)
save("failed-mixed",mixed)
save("failed-controls",controls)
fig,axes=figure("failed","Counting energy changes on every launch")
for q,a,title in zip([.5,.8],axes,["Equally likely starting states","Four to one starting odds"]):
    S=[r for r in scan if r['q']==q]
    for key,name,color,ls in [('reciprocal','Reciprocal minimum',orange,'-'),('free','Unrestricted minimum',blue,'--'),('accept','Changes on successes alone',gray,':')]:
        a.plot([r['p'] for r in S],[r[key] for r in S],label=name,color=color,ls=ls)
    a.set(title=title,xlabel="Guaranteed success",ylabel="Energy change probability",xlim=(0,None),ylim=(0,None))
axes[0].legend(fontsize=8,loc="upper left")
finish(fig,"failed")
print(controls[0])
