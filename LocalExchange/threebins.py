"""Two three-bin meters. SVD of the joint probability table."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import erf,ndtr
from scipy.integrate import quad
rng=np.random.default_rng(71006)
name='threebins'
edges=np.array([0,.035,.4,np.inf])
svals=lambda M:np.linalg.svd(M,compute_uv=False)
def response(V):
    return np.diff(erf(edges[None,:]/np.sqrt(2*np.array(V)[:,None])),axis=1)
def integrate(V,rho):
    a=edges/np.sqrt(V)
    s=np.sqrt(1-rho*rho)
    def f(x,j):
        m=rho*x
        return np.sqrt(2/np.pi)*np.exp(-x*x/2)*(
            ndtr((a[j+1]-m)/s)-ndtr((a[j]-m)/s)+ndtr((-a[j]-m)/s)-ndtr((-a[j+1]-m)/s))
    return np.array([[quad(f,a[i],min(a[i+1],12.),args=(j,),epsabs=1e-13,epsrel=1e-13)[0]
                      if a[i]<12 else 0 for j in range(3)] for i in range(3)])
rows=[]
tests=[]
joint=[]
fig,(a,b)=figure(name,"Two readings can reveal a third shared alternative",(10.7,4))
cases=[('two',np.array([.0001,2.9799]),0),('three',np.array([.0001,.02,2.9799]),0),
       ('one',np.array([1.]),0),('correlated',np.array([1.]),.97)]
for key,V,rho in cases:
    P=response(V)
    product=P.T@P/len(V)
    J=np.mean([integrate(v,rho) for v in V],axis=0)
    assert abs(J.sum()-1)<1e-10
    if not rho:
        assert np.linalg.norm(product-J)<1e-10
    else:
        assert np.linalg.norm(product-J)>.01
    z=svals(J)
    assert abs(abs(np.linalg.det(J))-np.prod(z))<1e-10
    rank=int(np.sum(z>1e-10))
    assert rank==(3 if rho else len(V))
    rows.append(dict(case=key,rho=rho,s1=z[0],s2=z[1],s3=z[2],rank=rank,
                     det=np.linalg.det(J),departure=np.linalg.norm(product-J,2)))
    for i,j in np.ndindex(3,3):
        joint.append(dict(case=key,i=i,j=j,p=J[i,j]))
    margin=z[2]-.07 if key=='three' else .05
    risk=min(1.,18*np.exp(-2*30000*max(margin,0)**2/9))
    if not rho:
        assert risk<.001
    for n in [30000,300000]:
        v=rng.choice(V,n)
        x,y=rng.normal(size=(2,n))
        i=np.digitize(abs(x)*np.sqrt(v),edges[1:-1])
        j=np.digitize(abs(rho*x+np.sqrt(1-rho*rho)*y)*np.sqrt(v),edges[1:-1])
        H=np.bincount(3*i+j,minlength=9).reshape(3,3)/n
        assert np.all(abs(H-J)<5*np.sqrt(J*(1-J)/n)+1/n)
        tests.append(dict(case=key,n=n,observed_s3=svals(H)[2],operator_error=np.linalg.norm(H-J,2),
                          bound30000=risk if not rho else 'bias fails'))
    if key=='three':
        a.imshow(J,cmap='Blues',vmin=0,vmax=.38)
        for i,j in np.ndindex(3,3):
            a.text(j,i,f"{J[i,j]:.3f}",ha="center",va="center",color="white" if J[i,j]>.16 else gray)
a.set(xticks=range(3),xticklabels=['low','middle','high'],yticks=range(3),yticklabels=['low','middle','high'],
      xlabel='Second meter',ylabel='First meter',title="One of three gains shared per trial")
b.bar(range(4),[r['s3'] for r in rows],color=[gray,blue,gray,orange])
b.axhline(.06,ls='--',color=green,label='registered threshold')
b.set(xticks=range(4),xticklabels=['two','three','one','one +\ncorrelation'],ylabel='Smallest singular value',
      xlabel='Shared scale choices',title='Joint frequency rank test')
b.legend()
save(name+'-data',rows)
save(name+'-joint',joint)
save(name+'-trials',tests)
finish(fig,name)
