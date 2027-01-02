"""Six private rotations on the Poincare sphere. Spectrum, Jones and count checks."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import eigh
from scipy.spatial.transform import Rotation
from scipy.stats import beta,binom
name='sixturns'
angle=np.arccos(-.6)
rho=np.sqrt(5)/3
axes=np.vstack((np.eye(3),-np.eye(3)))
rot=Rotation.from_rotvec(axes*angle).as_matrix()
pauli=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
def jones(z):
    return (np.eye(2)-2j*np.einsum('i,ijk->jk',z,pauli))/np.sqrt(5)
def stokes(v):
    return np.einsum('bi,xij,bj->bx',v.conj(),pauli,v).real
def spectral(l):
    m=np.arange(-l,l+1)
    u=np.diag(np.sqrt(l*(l+1)-m[:-1]*(m[:-1]+1)),-1)
    x=(u+u.T)*.5;y=(u-u.T)/(2j);z=np.diag(m)
    T=0
    for J in [x,y,z]:
        D,V=eigh(J)
        T=T+(V*np.cos(D*angle))@V.conj().T/3
    return np.linalg.eigvalsh(T)
def limit(a,b,k=rho):
    return max(0.,a+b-1,a*b-k*np.sqrt(a*(1-a)*b*(1-b)))
def bound(lo,hi,n):
    q=.01/3
    L=beta.ppf(q,np.maximum(1,lo),n-lo+1)
    a,b=np.maximum(0,np.minimum(.5,np.where(lo==0,0,L)-.001))
    c=min(1.,beta.isf(q,hi+1,n-hi)+.001) if hi<n else 1.
    # Conservative variance upper bound 1/4.
    return dict(lowA=a,lowB=b,upperC=c,lowerC=max(0,a*b-rho/4-.005))
def run():
    rng=np.random.default_rng(8620)
    spec=[];data=[];gates=[];trials=[]
    v=rng.normal(size=(512,2))+1j*rng.normal(size=(512,2))
    v/=np.linalg.norm(v,axis=1)[:,None]
    for z,R in zip(axes,rot):
        J=jones(z)
        assert np.max(abs(J.conj().T@J-np.eye(2)))<1.e-9
        assert np.max(abs(stokes(v@J.T)-stokes(v)@R.T))<1.e-9
    assert np.max(abs(rot.mean(0)+np.eye(3)/15))<1.e-9
    for l in [*range(1,25),29,32]:
        h=spectral(l)
        assert max(abs(h))<rho+1.e-9
        if l==1:assert np.max(abs(h+1/15))<1.e-9
        spec.append(dict(degree=l,smallest=h[0],largest=h[-1],norm=max(abs(h)),ceiling=rho))
    save(name+'-spectrum',spec)
    for p in [.5,.7,.9]:
        for eta in [1.,.95,.8,.5]:
            a=eta*p;b=eta*(1-p)
            for count in [1,2,3,6]:
                data.append(dict(p=p,eta=eta,passes=count,A=a,B=b,independent=a*b,double=limit(a,b,rho**count)))
    save(name+'-data',data)
    n=300000
    unit=rng.normal(size=(n,3));unit/=np.linalg.norm(unit,axis=1)[:,None]
    roll=lambda x:np.einsum('nij,nj->ni',rot[rng.integers(6,size=n)],x)
    out=roll(unit)
    signs=np.array([[1.,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
    assert np.max(abs(signs.mean(0)))==0
    bad=unit*signs[rng.integers(4,size=n)]
    for label,q,frequency in [('six',out,1),('six',out,29),('six',out,1009),('twice',roll(out),41),
                              ('Pauli',bad,1),('one_axis',unit,1),('bypass',unit,1)]:
        x=(abs(unit[:,2])*frequency)%1;y=(abs(q[:,2])*frequency)%1
        A=x<.475;B=y>.525
        if label=='six' and frequency==29:
            A=rng.uniform(size=n)<.475+.40*np.sin(2*np.pi*x)
            B=rng.uniform(size=n)<.475-.40*np.sin(2*np.pi*y)
        counts=np.bincount(A.astype(int)+2*B,minlength=4)
        if label in ['six','twice']:
            assert counts[3]/n>limit(.475,.475,rho**(2 if label=='twice' else 1))-np.sqrt(np.log(40/.01)/(2*n))
        else:assert counts[3]==0
        gates.append(dict(name=label,frequency=frequency,N=n,neither=counts[0],onlyA=counts[1],onlyB=counts[2],
                          both=counts[3],A=A.mean(),B=B.mean(),double=counts[3]/n))
    # A finite constellation of source directions, with separated rotation images.
    stars=unit[:40]
    allv=np.einsum('rij,nj->nri',rot,stars)
    sep=min(np.linalg.norm(allv[i,:,None,:]-allv[:i].reshape(1,-1,3),axis=-1).min() for i in range(1,len(stars)))
    assert sep>1.e-5
    print('minimum separation between distinct point images',sep)
    save(name+'-gates',gates)
    n=30000
    count=1+(rng.random(n)<.001)
    A,B=rng.random((2,n))<.0001
    for j in range(2):
        z=rng.random(n)
        A|=(z<.475)&(count>j);B|=(z>.525)&(count>j)
    tab=np.bincount(A.astype(int)+2*B,minlength=4)
    s=bound(np.array([A.sum(),B.sum()]),tab[3],n)
    h=lambda x:.999*(1-x)+.001*(1-x)**2
    a=1-.9999*h(.475);c=2*a-1+.9999**2*h(.95)
    for N in [1000,5000,10000,20000,n,60000]:
        u=binom.ppf(.01/3,N,a-.001);v=binom.ppf(1-.01/3,N,c+.001)
        trials.append(dict(kind='forecast',N=N,cells='',**bound(np.array([u,u]),v,N)))
    trials.append(dict(kind='photon',N=n,cells=' '.join(map(str,tab)),**s))
    save(name+'-trials',trials)
    fig,(l,r)=figure(name,'A finite set of rotations can limit every angular pattern',(10.5,4.1))
    l.bar([s['degree'] for s in spec],[s['norm'] for s in spec],color=blue)
    l.axhline(rho,color=orange,ls='--',label='Proved bound at every degree')
    l.set(title='Six rotations, three axes',xlabel='Angular harmonic degree tested',ylabel='Largest fraction retained',ylim=(0,.92))
    l.legend(fontsize=9)
    e=np.linspace(.5,1,501)
    for j,col in [(1,blue),(2,orange),(6,green)]:
        r.plot(e,[limit(v/2,v/2,rho**j) for v in e],color=col,label=f'{j} step'+('s' if j>1 else ''))
    r.plot(e,e**2/4,color=gray,ls=':',label='Independent')
    r.set(title='Balanced splitter, fresh choices each step',xlabel='Efficiency',ylabel='Proved floor on doubles',ylim=(-.008,.28))
    r.legend(fontsize=9)
    finish(fig,name)
if __name__=='__main__':run()
