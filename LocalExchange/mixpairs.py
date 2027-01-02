"""All-pair mode mixing. Check the uniform redistribution operator and finite commanded gates."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import combinations
from scipy.stats import beta,binom
name='mixpairs'
kap=np.sqrt((1+np.sqrt(5))/4)
def gap(m):return 2*(m+1)/(3*m*(m-1))
def rate(m):return 1-(1-kap)*gap(m)
def lower(m,t,a=.475,b=.475):
    return max(0.,a+b-1,a*b-rate(m)**t*np.sqrt(a*(1-a)*b*(1-b)))
def critical(m,t,a=.475):
    u=rate(m)**(2*t)*(1-a)
    return (u/(a+u)/a)**(1/t)
def poly(m):
    # Homogeneous quadratics on the simplex. Express each conditional average in that basis.
    terms=[(i,j) for i in range(m) for j in range(i,m)]
    edges=list(combinations(range(m),2))
    M=np.zeros((len(terms),len(terms)))
    for x,y in edges:
        for k,(i,j) in enumerate(terms):
            u=[x,y] if i in [x,y] else [i]
            v=[x,y] if j in [x,y] else [j]
            weight=(1/3 if i==j else 1/6) if len(u)*len(v)==4 else 1/(len(u)*len(v))
            for r in u:
                for s in v:
                    M[k,terms.index(tuple(sorted((r,s))))]+=weight/len(edges)
    d=np.linalg.eigvals(M)
    assert np.max(abs(d.imag))<1.e-9
    e=np.sort(d.real)
    assert abs(e[-1]-1)<1.e-9 and abs(e[-2]-(1-gap(m)))<1.e-9
    return e[-2]
def draw(m,N,rng):
    x=rng.normal(size=(N,m))+1j*rng.normal(size=(N,m))
    return x/np.linalg.norm(x,axis=1)[:,None]
def commands(m,rng):
    P=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
    U=(np.eye(2)-2j*np.concatenate([P,-P]))/np.sqrt(5)
    edges=np.array(list(combinations(range(m),2)))
    return edges,np.exp(2j*np.pi*rng.uniform(size=(len(edges),6,1,1)))*U[None,:,:,:]
def proofcheck(m,n,rng):
    X=draw(m,n,rng);pairs,G=commands(m,rng)
    # Integrate every pair and its conditional continuous two-mode replacement in closed form.
    u=abs(X)**2;q=(u*u).sum(1)
    expr=np.zeros(n);ang=np.zeros(n,dtype=complex)
    for i,j in pairs:
        expr+=q-u[:,i]**2-u[:,j]**2+2*(u[:,i]+u[:,j])**2/3
        if i:ang+=X[:,0]
    assert max(abs(expr/len(pairs)-((1-gap(m))*q+gap(m)*2/(m+1))))<1.e-9
    assert max(abs(ang/len(pairs)-(1-2/m)*X[:,0]))<1.e-9
    A=(np.angle(X[:,0])/(2*np.pi))%1<.475;Y=X.copy()
    index=np.arange(n)
    for _ in range(12):
        k=rng.integers(len(pairs),size=n)
        j=rng.integers(6,size=n)
        idx=(index[:,None],pairs[k])
        Y[idx]=np.einsum('nij,nj->ni',G[k,j],Y[idx])
    assert max(abs(np.linalg.norm(Y,axis=1)-1))<1.e-9
    B=(np.angle(Y[:,0])/(2*np.pi))%1>.525
    d=(A&B).mean()
    assert d>lower(m,12)-np.sqrt(np.log(6/.01)/(2*n))
    return dict(m=m,N=n,matrix=poly(m),expected=1-gap(m),phase=1-2/m,
                observedA=A.mean(),observedB=B.mean(),double=d,lower=lower(m,12))
def band(lo,hi,n):
    u=beta.ppf(.01/3,np.maximum(1,lo),n-lo+1)
    a,b=np.maximum(0,np.minimum(.5,np.where(lo==0,0,u)-.001))
    c=min(1.,beta.isf(.01/3,hi+1,n-hi)+.001) if hi<n else 1.
    return dict(Alo=a,Blo=b,upper=c,lower=max(0.,a*b-rate(4)**12/4-.005))
def run():
    rng=np.random.default_rng(8622)
    data=[];checks=[];trials=[];loss=[]
    for m in [2,3,4,5,8,16]:
        checks.append(proofcheck(m,45000,rng))
        for t in [1,6,12,24,48,96,192,384]:
            data.append(dict(m=m,steps=t,options=3*m*(m-1),gap=gap(m),
                 contraction=rate(m)**t,ideal=lower(m,t),minimum_transmission=critical(m,t)))
        for t in range(1,129):
            for tau in [1.,.999,.995,.99,.98,.95]:
                a=.475;b=.475*tau**t
                loss.append(dict(m=m,steps=t,tau=tau,A=a,B=b,floor=lower(m,t,a,b)))
    save(name+'-data',data);save(name+'-checks',checks);save(name+'-loss',loss)
    # Invariants for block operations and an untouched reference.
    Z=draw(5,2000,rng);W=Z.copy()
    _,U=commands(2,rng)
    for c in [2,0,5,4,1,2]:
        for j in [0,2]:W[:,j:j+2]=W[:,j:j+2]@U[0,c].T
    gram=lambda Y:np.einsum('bi,bi->b',Y[:,:2].conj(),Y[:,2:4])
    assert max(abs(gram(Z)-gram(W)))<1.e-9
    assert max(abs((abs(Z[:,:2])**2-abs(W[:,:2])**2).sum(1)))<1.e-9
    assert np.array_equal(W[:,4],Z[:,4])
    n=60000
    a=1-.9999*(.999*.525+.001*.525**2)
    c=2*a-1+.9999**2*(.999*.05+.001*.05**2)
    h=rng.multinomial(n,[1-2*a+c,a-c,a-c,c])
    for s in [1000,5000,10000,20000,40000,n]:
        x=binom.ppf(.01/3,s,a-.001)
        y=binom.ppf(1-.01/3,s,c+.001)
        trials.append(dict(kind='forecast',n=s,cells='',**band(np.array([x,x]),y,s)))
    trials.append(dict(kind='observed',n=n,cells=' '.join(map(str,h)),**band(h[1:3]+h[3],h[3],n)))
    save(name+'-trials',trials)
    fig,(l,r)=figure(name,'Mixing more modes costs time and transmission',(10.6,4.1))
    for m,col in [(2,green),(4,blue),(8,orange),(16,gray)]:
        z=[x for x in loss if x['m']==m and x['tau']==1.]
        l.plot([x['steps'] for x in z],[x['floor'] for x in z],color=col,label=str(m))
    l.set(title='Ideal balanced input, no extra loss',xlabel='Number of private pair choices',ylabel='Double probability floor')
    l.legend(title='Modes',fontsize=8)
    for tau,col in [(1.,green),(.995,blue),(.99,orange),(.98,gray)]:
        z=[x for x in loss if x['m']==4 and x['tau']==tau]
        r.plot([x['steps'] for x in z],[x['floor'] for x in z],color=col,label=f'{tau:.1%}')
    r.set(title='Four modes, loss in B',xlabel='Number of private pair choices',ylabel='Double probability floor')
    r.legend(title='Transmission per step',fontsize=8)
    finish(fig,name)
if __name__=='__main__':run()
