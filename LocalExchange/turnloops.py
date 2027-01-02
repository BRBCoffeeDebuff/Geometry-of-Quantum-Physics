"""Rotating rays, closed products, and matched filters on a hidden finite orbit."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.spatial.transform import Rotation
from scipy.linalg import expm
from scipy.special import eval_jacobi
from scipy.stats import binom
from math import sqrt,pi
rng=np.random.default_rng(70001)
north=np.array([0.,0.,1.])
def state(j,n):
    # Rotate the magnetic state m=2, with northern gauge.
    m=np.arange(-j,j+1,dtype=float)
    H=np.diag(np.sqrt((j-m[:-1])*(j+m[:-1]+1)),-1)
    J=(H-H.T)/(2j)
    phi=np.arctan2(n[1],n[0])
    theta=np.arctan2(np.linalg.norm(n[:2]),n[2])
    return np.exp(-1j*(m-2)*phi)*expm(-1j*theta*J)[:,j+2]
def poly(j,z):
    return ((1+z)/2)**2*eval_jacobi(j-2,0,4,z)
def response(n,a):
    return np.concatenate([sqrt(w)*state(j,n) for j,w in a.items()])
def magic(n,a):
    x=response(n,a)
    y=x[[0,4]]
    return y/np.linalg.norm(y)
def loop(Z):
    return np.prod(np.sum(Z.conj()*np.roll(Z,-1,axis=0),axis=1))
def area(p):
    return 2*np.arctan2(np.linalg.det(p),1+sum(p[k-1]@p[k] for k in range(3)))
cases=[('two',{2:1}),('three',{3:1}),('six',{6:1}),('boundary',{2:.95,3:.05}),('mixture',{2:.4,3:.25,5:.35})]
data=[]
checks=[]
for tag,a in cases:
    size=sum(2*j+1 for j in a)
    A=rng.normal(size=(size+2,size))+1j*rng.normal(size=(size+2,size))
    Q=np.linalg.qr(A)[0]
    def value(z):
        return sum(w*poly(j,z) for j,w in a.items())
    errors=[]
    for trial in range(160):
        p=rng.normal(size=(3,3))
        p/=np.linalg.norm(p,axis=1)[:,None]
        t=Rotation.random(random_state=rng).as_matrix()
        Y=np.array([response(n,a) for n in p])
        Z=np.array([Q@response(n@t,a)*np.exp(1j*rng.uniform(-pi,pi)) for n in p])
        target=np.exp(2j*area(p))*np.prod([value(p[k-1]@p[k]) for k in range(3)])
        errors.append(max(abs(loop(Y)-target),abs(loop(Z)-target),abs(loop(Y.conj())-target.conj())))
    assert max(errors)<1e-9
    purity=sum(w*w/(2*j+1) for j,w in a.items())
    for L in [16,32]:
        z,w=np.polynomial.legendre.leggauss(L)
        y=np.array([np.vdot(response(north,a),response(np.array([sqrt(1-x*x),0.,x]),a)) for x in z])
        numerical=w@abs(y)**2/2
        assert abs(numerical-purity)<1e-9
        data.append(dict(case=tag,dimension=size,nodes=L,purity=purity,numeric=numerical,
                         right_angle=value(0.)**2,loop_error=max(errors)))
    for h in [.2,.1,.05,.025]:
        p=np.array([north,[np.sin(h),0,np.cos(h)],[0,np.sin(h),np.cos(h)]])
        t=loop(np.array([response(n,a) for n in p]))
        assert abs(np.angle(t)/area(p)-2)<1e-9
        checks.append(dict(case=tag,h=h,phase=np.angle(t),exact_area=area(p),ratio=np.angle(t)/area(p),
                           local_density=2*np.angle(t)/h**2))
save('turnloops-data',data)
save('turnloops-small',checks)
# Break the isotropy at generic orientations, but match six axis directions exactly.
def spoof(n):
    x=state(2,n)
    k=.9*3*n[0]*n[1]*n[2]
    x[0]*=np.exp(2j*k)
    return x
axis=np.vstack([np.eye(3),-np.eye(3)])
assert max(np.linalg.norm(spoof(n)-state(2,n)) for n in axis)<1e-9
P=np.array([[0,0,1],[1,0,0],[0,1,0]],float)
rot=[]
for k in range(100):
    t=Rotation.random(random_state=rng).as_matrix()
    p=P@t
    for label,fun in [('spin two',lambda n:state(2,n)),('two rows',lambda n:magic(n,{2:1})),('distorted',spoof)]:
        W=np.array([fun(n) for n in p])
        s=loop(W)
        rot.append(dict(turn=k,case=label,pair=abs(np.vdot(W[0],W[1]))**2,re=s.real,im=s.imag))
for label in ['spin two','two rows','distorted']:
    span=np.ptp([v['pair'] for v in rot if v['case']==label])
    assert (span<1e-9 if label=='spin two' else span>.01)
save('turnloops-rotations',rot)
# Orthogonality at a non-antipodal angle for spin three.
z=2/3
assert abs(np.vdot(state(3,north),state(3,[sqrt(1-z*z),0,z])))<1e-9
trials=[]
for N in [40000,150000]:
    for label,r in [('null',.8*(.95**2/5+.05**2/7)+.002),('alternative',.8/5-.002)]:
        cut=int(.1525*N+.5)
        risk=binom.sf(cut-1,N,r) if label=='null' else binom.cdf(cut-1,N,r)
        if N>40000:
            assert risk<.0005
        x=rng.binomial(N,r,50000)
        se=sqrt(r*(1-r)/N/len(x))
        assert abs(x.mean()/N-r)<5*se
        assert abs(np.mean(x>=cut)-(risk if label=='null' else 1-risk))<=5*sqrt(risk*(1-risk)/len(x))+1/len(x)
        trials.append(dict(case=label,N=N,cut=cut,rate=r,risk=risk,batches=len(x),mean=x.mean()/N,
                           se=se,reject=np.mean(x>=cut)))
save('turnloops-trials',trials)
fig,(a,b)=figure('turnloops','The same phase winding permits different angular responses',(10.2,3.9))
theta=np.linspace(0,pi,500)
for j,c in [(2,blue),(3,orange),(6,green)]:
    a.plot(theta*180/pi,poly(j,np.cos(theta))**2,label=f'spin {j}',color=c)
a.set(xlabel='angle between inputs (degrees)',ylabel='squared overlap',xticks=[0,45,90,135,180])
a.legend()
for k,label,c in [(0,'spin two',blue),(1,'two rows',orange),(2,'distorted',green)]:
    values=[v['pair'] for v in rot if v['case']==label]
    b.scatter(np.arange(100),values,s=8,c=c,label=label)
b.set(xlabel='rotation of a right-angle pair',ylabel='squared overlap',ylim=(-.05,1.18))
b.legend(loc='upper center',ncol=3,fontsize=8)
finish(fig,'turnloops')
