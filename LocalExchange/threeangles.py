"""Generate with NumPy or run 'python3 -S threeangles.py --check' on the saved integers."""
import csv,sys
from fractions import Fraction as F
from math import comb
from pathlib import Path
name='threeangles'
path=Path(__file__).with_name(name+'-witness.csv')
N=14
scale=10**18
q=F(1,5)
mu=F(1,4)
eta=F(3,5)
s=F(1,2)
slope=F(-9831491,10**8)
def policy(j):
    return [F(671,4000),F(357,800)][j] if j<2 else F(1)
def simple(j):
    return F(3 if j else 1,4)
def a(j):return (j-mu)*q**j/mu
def w(m):return eta*q**m/(mu*(1+mu)**3)
def tail(n):
    # Twice the survival of a sum of three geometric counts at n.
    return 2*(1-sum(F(comb(j+2,2))*(1-q)**3*q**j for j in range(n)))
def generate():
    # The dual guess is rounded from 85N's policy, never used as a premise.
    import numpy as np
    guess=np.array([.1677485963943,.446247730026,.9999999707318,.9999999604702,
             .9999998881345,.999999563953,.9999981746222,.9999921920925,
             .9999656759977,.9998475000826,.9993113416612,.9968790232472,
             .98584635007,.9388123570578,.7853095798609])
    with path.open('w',newline='') as fp:
        writer=csv.writer(fp,lineterminator='\n')
        writer.writerow(['m','branch','kind','upper_triangle_integer_units'])
        for m in range(1,N+1):
            j=np.arange(1,m+1)
            X=np.diag(np.sqrt(j*(m+1-j)),1)
            X+=X.T.copy()
            rad=np.sqrt([comb(m,k) for k in range(m+1)])
            tab=np.outer(rad,rad)
            for y in [0,1]:
                for kind in ['lower','upper','simple_lower','simple_upper']:
                    if kind.startswith('simple'): e=np.array([float(simple(i)) for i in range(m+1)])
                    elif kind=='lower':e=np.array([float(policy(i)) for i in range(m+1)])
                    else:e=guess[:m+1]
                    root=np.sqrt(e if y else 1-e)
                    l,V=np.linalg.eigh(X*np.outer(root,root))
                    if kind.endswith('lower'):
                        L=V[:,l>0]
                        mat=((1-2e-10)*(L@L.T)+1e-10*np.eye(m+1))*np.outer(root,root)/tab
                    else:
                        Z=(V*np.maximum(l,0))@V.T/np.outer(root,root)
                        mat=(Z+2e-10*np.eye(m+1))*tab
                    integers=[str(round(z*scale)) for z in mat[np.triu_indices(m+1)]]
                    writer.writerow([m,y,kind,' '.join(integers)])
def sym(n,entries):
    assert len(entries)==n*(n+1)//2
    R=[[F() for _ in range(n)] for _ in range(n)]
    z=iter(entries)
    for i in range(n):
        for j in range(i,n):
            R[i][j]=R[j][i]=F(next(z),scale)
    return R
def diff(A,B):
    return [[x-y for x,y in zip(r,t)] for r,t in zip(A,B)]
def psd(M):
    # Schur complement elimination. A zero pivot must have a zero remaining row.
    R=[row[:] for row in M]
    n=len(R)
    for k in range(n):
        d=R[k][k]
        if d<0:return False
        if d==0:
            if any(R[k][k+1:]):return False
            continue
        for i in range(k+1,n):
            z=R[k][i]/d
            for j in range(i,n):R[i][j]-=z*R[k][j]
    return True
def check():
    assert __debug__, 'Run without -O to activate all certificate checks.'
    for rule in (policy,simple):
        assert -rule(0)+a(1)*rule(1)+(1-a(1))*rule(2)==s
    cert={}
    with path.open() as fp:
        for r in csv.DictReader(fp):
            m=int(r['m']);y=int(r['branch'])
            key=(m,y,r['kind'])
            assert key not in cert
            cert[key]=sym(m+1,list(map(int,r['upper_triangle_integer_units'].split())))
    assert len(cert)==8*N
    g=[F(0)]*(N+1)
    base=lo=reflo=refhi=F()
    data=[]
    for m in range(1,N+1):
        n=m+1
        c=[comb(m,i) for i in range(n)]
        A=[[F(0)]*n for _ in range(n)]
        for i in range(m):
            A[i][i+1]=A[i+1][i]=F((m-i)*c[i])
        for y in [0,1]:
            for tag,rule in [('',policy),('simple_',simple)]:
                T=cert[m,y,tag+'lower']
                Z=cert[m,y,tag+'upper']
                D=[[F(0)]*n for _ in range(n)]
                for i in range(n):D[i][i]=(rule(i) if y else 1-rule(i))/c[i]
                assert psd(T) and psd(diff(D,T)),('late effect',m,y,tag)
                assert psd(Z) and psd(diff(Z,A)),('upper matrix',m,y,tag)
                p=w(m)*2*sum(A[i][i+1]*T[i][i+1] for i in range(m))
                if tag:
                    reflo+=p;refhi+=w(m)*sum(Z[i][i]*D[i][i] for i in range(n))
                else:
                    lo+=p
                    for i in range(n):
                        z=w(m)*Z[i][i]/c[i]
                        g[i]+=(2*y-1)*z
                        if not y:base+=z
        inf_tail=(m+1)*q**m
        intercept=base+sum(max(F(0),g[j]-slope*a(j)) for j in range(n))-slope*inf_tail+tail(m)
        cap=intercept+s*slope
        data.append(dict(cut=m,lower=float(lo),upper=float(cap),tail=float(tail(m)),
            simple_lower=float(reflo),simple_upper=float(refhi+tail(m)),
            intercept_ceil_1e12=-(-intercept*10**12//1)))
    bad=[row[:] for row in cert[1,1,'upper']]
    bad[0][0]=F(-1)
    assert not psd(bad)
    assert F(3845660,10**7)<lo<=cap<F(3845663,10**7)
    assert F(3616561,10**7)<reflo<=refhi+tail(N)<F(3616565,10**7)
    assert F(2,5)-w(1)*(1-F(866026,10**6))<F(36708,10**5)
    assert F(866026,10**6)**2>F(3,4)
    print('Exact rational checks passed, including one rejected corruption.')
    print('Down/up, units of 1e-12:',lo*10**12//1,-(-cap*10**12//1))
    return data
if __name__=='__main__':
    if '--check' in sys.argv:
        if not __debug__:raise RuntimeError('Assertions disabled')
        check()
    else:
        from common import np,figure,finish,save,blue,green,orange,gray
        generate()
        data=check()
        save(name+'-data',data)
        fig,(a,b)=figure(name,'A three-angle receiver with rational bounds',(10.8,4.05))
        for rule,col,txt in [(simple,gray,'Simple'),(policy,green,'Three settings')]:
            p=[float(rule(i)) for i in range(5)]
            a.plot(range(5),np.arcsin(np.sqrt(p))*180/np.pi,'o-',color=col,label=txt)
        a.set(xticks=range(5),ylim=(0,98),ylabel='Bit amplitude angle (degrees)',
              xlabel='Early photons',title='One bit, conditional rotations')
        a.legend(fontsize=8)
        xp=[r['cut'] for r in data]
        b.semilogy(xp,[r['upper']-r['lower'] for r in data],'o-',color=blue,label='Total gap')
        b.semilogy(xp,[r['tail'] for r in data],'--',color=orange,label='Tail allowance')
        b.set(ylabel='Uncertainty in contrast',xlabel='Total photon cutoff',title='Exact upper minus achievable lower bound')
        b.legend(fontsize=8)
        finish(fig,name)
