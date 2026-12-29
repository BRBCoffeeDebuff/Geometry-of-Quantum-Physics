"""39O. Integer checks of both finite messages and the continuum remainder."""
from fractions import Fraction as F
from common import read,save
from encode_cert import matrices,product,dot,D,B
from itertools import combinations


def pd(A):
    a,b,c=A[0]
    d,e=A[1][1:]
    f=A[2][2]
    assert A[1][0]==b and A[2][0]==c and A[2][1]==e
    return a>0 and a*d>b*b and a*d*f+2*b*c*e-a*e*e-d*c*c-f*b*b>0


def verify():
    data=read("message-rational")
    n=len(data)
    assert n==1024 and [int(z["j"]) for z in data]==list(range(n))
    U=[[int(z[k]) for k in ("u1","u2","u3")] for z in data]
    W=[[int(z[k]) for k in ("w1","w2","w3")] for z in data]
    assert all(sum(r)==0 for r in zip(*U)) and all(sum(r)==0 for r in zip(*W))
    assert sum(x*x for row in U for x in row)<4*B*B
    assert sum(x*x for row in W for x in row)<B*B//25
    A,C=matrices(n)
    J=range(3)
    AW=product(A,W)
    CW=product(C,W)
    eps=F(4*n*n,10**18)
    gram=[[F(dot(W,AW,i,j),D*B**2) for j in J] for i in J]
    wt=[[F(dot(W,W,i,j),B**2) for j in J] for i in J]
    cs=list(map(sum,zip(*CW)))
    S=[[F(n*dot(CW,CW,i,j)-cs[i]*cs[j],n*(D*B)**2) for j in J] for i in J]
    gain=[[-gram[i][j]-F(dot(U,CW,i,j)+dot(U,CW,j,i),D*B**2) for j in J] for i in J]
    # Lower bound via eighteen explicitly separated inputs.
    past=[(F(r["x"])/96000,F(r["y"])/15000) for r in read("message-pack")]
    assert len(past)==18
    def norm2(p):
        return sum(p[i]*p[j]*dot(U,U,i,j)/B**2 for i in range(2) for j in range(2))
    largest=max(map(norm2,past))
    def diff(p,q):
        v=[x-y for x,y in zip(p,q)]
        return sum(v[i]*v[j]*gain[i][j] for i in range(2) for j in range(2))-3*eps*sum(x*x for x in v)
    least=min(diff(p,q) for p,q in combinations(past,2))
    print("packing",float(largest),float(least))
    assert largest<=1 and least>F(4,10**4)
    # Three-bin-space directions. S has an additional within-input-cell term.
    scale=[F(x,10**5) for x in (9635,1510,345)]
    axes=[F(x,10**5) for x in (9700,1525,380)]
    assert max(axes[i]/scale[i] for i in J)**2<2
    assert pd([[((scale[i]**2-eps) if i==j else 0)-gram[i][j] for j in J] for i in J])
    assert pd([[gram[i][j]-(eps if i==j else 0) for j in J] for i in J])
    M=[[sum(gram[i][k]*gram[k][j]*(axes[k]/scale[k])**2 for k in J)
        -S[i][j]-wt[i][j]/(9*n*n)-(eps if i==j else 0) for j in J] for i in J]
    print("matrix",*[float(M[j][j]) for j in J])
    assert pd(M)
    # Residual of the three-mode controller, centered in both variables.
    rs=[]
    col=[0]*n
    total=0
    for row,(v0,v1,v2) in zip(C,AW):
        z=[x*(B**2)+v0*u0+v1*u1+v2*u2 for x,(u0,u1,u2) in zip(row,U)]
        rs.append(sum(z))
        col=[a+b for a,b in zip(col,z)]
        total+=sum(x*x for x in z)
    norm=F(n*n*total-n*sum(x*x for x in rs+col)+sum(col)**2,(n*D*B*B)**2)
    print("residual",float(norm))
    assert 0<=norm<F(425,1000000)**2
    tail=8*((F(425,1000000)+2*eps)**2+F(3,9*n*n))
    assert tail<F(4,10**6)
    rows=[]
    for name in ("graded","uniform"):
        words=[r for r in read("message-book") if r["layout"]==name]
        last=0
        assert [int(w["code"]) for w in words]==list(range(32))
        for i in range(8):
            group=words[4*i:4*i+4]
            l,h,x,y=[F(group[-1][k])/10**6 for k in ("lo","hi","x","y")]
            assert l==last and l<h and x==(l+h)/2 and y>0
            for j,w in enumerate(group):
                assert F(w["lo"])/10**6==l and F(w["hi"])/10**6==h
                assert F(w["x"])/10**6==(-x if j<2 else x)
                assert F(w["y"])/10**6==(-y if j%2==0 else y)
            last=h
            # Enclose sqrt(1-l*l/a^2) from above using integers.
            from math import isqrt
            u=1-(l/axes[0])**2
            s=F(isqrt(u.numerator*10**24//u.denominator)+1,10**12)
            assert s*s>=u and y<axes[1]*s
            loss=(h-x)**2+max(y*y+axes[2]**2*s*s,(axes[1]*s-y)**2)
            rows.append(dict(layout=name,i=i,within=float(loss),projection=float(tail),total=float(loss+tail)))
            if name=="graded":
                assert loss+tail<F(95,10**6)<(F(1,100)-2*F(1,10000))**2,(i,float(loss+tail))
        assert last==axes[0]
    save("message-grid",rows)
    save("message-data",[dict(packing=len(past),input_max=float(largest),separation2=float(least),
                              residual2=float(norm),remainder=float(tail),
                              max_excess=max(r["total"] for r in rows if r["layout"]=="graded"))])


if __name__=="__main__":
    verify()
