"""Photon-sector spectral tests from bosonic powers of six spinors."""
from math import comb
from functools import lru_cache
from common import np,save,figure,finish,blue,orange,green
rng=np.random.default_rng(6186)
rows,tests=[],[]

@lru_cache(None)
def ops(n):
    def proj(x,y):
        v=np.array([np.sqrt(float(comb(n,j)))*x**(n-j)*y**j for j in range(n+1)])
        return np.outer(v,v.conj())/(abs(x)**2+abs(y)**2)**n
    return np.array([proj(1,1)-proj(1,-1),proj(1,1j)-proj(1,-1j),proj(1,0)-proj(0,1)])

def after(n,a):
    # Thin first, then read any surviving sector. Build the dual map from Kraus matrices.
    out=np.zeros((3,n+1,n+1),complex)
    for l in range(n):
        m=n-l
        for i in range(l+1):
            K=np.zeros((m+1,n+1))
            for j in range(m+1):
                K[j,j+i]=np.sqrt(comb(n-j-i,l-i)*comb(j+i,i)*(1-a)**l*a**m)
            out+=K.T@ops(m)@K
    return out

def H(A,B,O):
    return sum(np.kron(x,y) for x,y in zip(A,np.einsum('ij,jab->iab',O,B)))

for n in list(range(1,26))+[49]:
    Q=sum(E@E for E in ops(n))
    value=np.linalg.eigvalsh(Q)[-1]
    if n==3:
        assert abs(Q-1.5*np.eye(4)).max()<1e-10
    assert value<=(3. if n==1 else 2. if n==2 else 1.5)+1e-9
    tests.append(dict(test="frame",n=n,m=0,det=0,value=value,limit=6/(n+1) if n<4 else 1.5))

for n,m in [(n,m) for n in range(1,9) for m in range(1,9)]+[(19,2),(12,11),(3,14),(49,1)]:
    for sign in (1,-1):
        cap=1.5 if max(n,m)>=3 else 1. if sign==1 else 3. if n==m==1 else 2.
        O=np.diag([1.,sign,1.])
        value=np.linalg.eigvalsh(H(ops(n),ops(m),O))[-1]
        assert value<=cap+1e-9
        if max(n,m)<3 or (n,m)==(3,1):
            assert abs(value-cap)<1e-9
        rows.append(dict(n=n,m=m,det=sign,maximum=value,ceiling=cap))
        Q=np.linalg.qr(rng.normal(size=(3,3)))[0]
        rotation=Q*np.linalg.det(Q)
        z=np.linalg.eigvalsh(H(ops(n),ops(m),O@rotation))[-1]
        assert z<=cap+1.e-9
        tests.append(dict(test="rotated",n=n,m=m,det=sign,value=z,limit=cap))

for a,b in [(.51,.78),(.08,.13),(.95,.98)]:
    for n,m in ((1,2),(2,1),(2,2),(3,1),(4,6)):
        P=(1-(1-a)**n)*(1-(1-b)**m)
        for sign in (1,-1):
            M=H(after(n,a),after(m,b),np.diag([1.,sign,1.]))
            top=np.linalg.eigvalsh(M)[-1]
            assert top<=(2 if sign==-1 else (1.5 if max(n,m)>=3 else 1))*P+1e-9
            if (n,m,sign)==(2,1,-1):
                assert abs(top-2*P)<1.e-9
            tests.append(dict(test=f"loss {a}",n=n,m=m,det=sign,value=top/P,
                              limit=2 if sign==-1 else (1.5 if max(n,m)>=3 else 1)))
save("octahedron-data",rows)
save("octahedron-tests",tests)
fig,(a,b)=figure("octahedron","Highest possible correlation sum for fixed photon numbers",size=(9.4,4.1))
for ax,det,title in [(a,-1,"One sign reversed"),(b,1,"No sign reversed")]:
    mat=np.zeros((8,8))
    for row in rows:
        if row["det"]==det and max(row["n"],row["m"])<=8:
            mat[row["n"]-1,row["m"]-1]=row["maximum"]
    im=ax.imshow(mat,cmap="YlGnBu",vmin=0,vmax=3,origin="lower")
    for i,j in np.ndindex(mat.shape):
        ax.text(j,i,f"{mat[i,j]:.2f}",ha="center",va="center",
                fontsize=8,color="white" if mat[i,j]>=1.8 else "#14273f")
    ax.set_title(title,fontsize=10)
    ax.set_xticks(np.arange(8),np.arange(1,9))
    ax.set_yticks(np.arange(8),np.arange(1,9))
    ax.set_xlabel("Photons at B")
    ax.set_ylabel("Photons at A")
finish(fig,"octahedron")
