"""48P. Opposite time classes after a coherent delay."""
from itertools import product
import numpy as np
from scipy.stats import binom
from common import save


def output(m,scheme,e,o):
    A=np.eye(m+1,m)/2
    B=np.zeros_like(A)
    B[1:]=np.diag(np.where(np.arange(m)%2==0,e,o))/2
    R=A+B
    if scheme=="miss":R[-1]=0
    return np.vstack((R,A-B))


def check(m,n,scheme):
    patterns=[(1,1),(-1,-1)] if scheme=='shared' else list(product([1,-1],repeat=2))
    shape=(2*m+2,)*n
    grid=np.indices(shape,sparse=True)
    ev=sum(((t<=m)&(t%2==1)).astype(int) for t in grid)
    od=sum(((t<=m)&(t%2==0)).astype(int) for t in grid)
    if scheme=="grouped":
        ev=sum((t<=m//2).astype(int) for t in grid)
        od=sum(((t<=m)&(t>m//2)).astype(int) for t in grid)
    prop=[output(m,scheme,e,o) for e,o in patterns]
    A=np.zeros((m*m,m*m))
    for R in prop:
        E=R[1:m+1:2]
        O=R[:m+1:2]
        if scheme=="grouped":E,O=R[:m//2+1],R[m//2+1:m+1]
        A+=np.kron(E.T@E,O.T@O)/len(prop)
    defect=np.linalg.norm(16*A-np.eye(m*m),2)
    rng=np.random.default_rng(4816+10*m+n)
    err=0.
    norm=0.
    third=[]
    for _ in range(10):
        z=rng.normal(size=(m,)*n)+1j*rng.normal(size=(m,)*n)
        z/=np.linalg.norm(z)
        P=np.zeros(shape)
        for R in prop:
            y=z
            for __ in range(n):
                y=np.tensordot(y,R,axes=(0,1))
            P+=abs(y)**2/len(prop)
        norm=max(norm,abs(1-P.sum()))
        err=max(err,abs(2*np.sum(P*(ev+od))-n),abs(16*np.sum(P*ev*od)-n*(n-1)))
        if n>=3:third.append(64*np.sum(P*ev*(ev-1)*od)/(n*(n-1)*(n-2)))
    if scheme=='alternating':
        assert max(norm,err,defect)<1.e-8
        if n>=3:assert max(abs(np.array(third)-1))>1.e-4
    else:
        assert defect>1.e-4 and err>1.e-4
    return dict(M=m,n=n,scheme=scheme,operator_error=defect,moment_error=err,
                lost_norm=norm,naive_third_min=min(third,default=''),naive_third_max=max(third,default=''))


def mixture(m=3):
    # Alternatives with identical total output distribution.
    rows=[]
    for name,pair,single in [('hidden',.80,0.),('common',.60,.4)]:
        x=np.eye(m)
        v=np.outer(x[0],x[0]) if name=='common' else (
            np.outer(x[0],x[1])-np.outer(x[1],x[0]))/np.sqrt(2)
        for e,o in product([1,-1],repeat=2):
            R=output(m,"alternating",e,o)
            H=abs(R@v@R.T)**2
            take=np.arange(len(R))<=m
            both=H[np.ix_(take,take)].sum()*pair
            mean=(2*H[take].sum()*pair+np.sum(abs((R@x[0])[take])**2)*single)
            cross=2*H[1:m+1:2,:m+1:2].sum()*pair
            assert abs(2*mean-16*cross-single)<1.e-9
            assert abs(mean-.8)+abs(both-.15)<1.e-9
            rows.append(dict(source=name,even=e,odd=o,p0=1-mean+both,p1=mean-2*both,p2=both,
                             opposite=cross,recorded=.9**2*cross,input_one=single))
    save("paritytime-data",rows)
    a=rows[-1]['recorded']+.001
    b=rows[0]['recorded']-.001
    for N in range(200,100000,10):
        cut=int(binom.ppf(.99,N,a))+1
        alpha,beta=binom.sf(cut-1,N,a),binom.cdf(cut-1,N,b)
        if max(alpha,beta)<.01:break
    assert max(alpha,beta)<.01
    save("paritytime-test",[dict(N=N,cut=cut,low=a,high=b,alpha=alpha,beta=beta)])


if __name__=="__main__":
    mixture()
    rows=[check(m,n,'alternating') for m in [3,4,5] for n in [2,3,4]]
    rows.extend(check(4,2,s) for s in ['shared','miss','grouped'])
    save("paritytime-controls",rows)
