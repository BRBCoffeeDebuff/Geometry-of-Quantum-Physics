"""Resonant write and reverse read using many independent memory elements."""
from math import sqrt,pi,cos,ceil,log,exp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.sparse import coo_matrix
from common import save


def rate(t,r):
    c=cos(t)
    return r*c**(r-1)/sqrt(sum(c**(2*i) for i in range(r)))


def solve(A,B,r,z,method="DOP853"):
    out=solve_ivp(lambda t,y:-1j*(A@y+rate(t,r)*(B@y)),(0.,pi/2),z.astype(complex),
                  rtol=1e-11,atol=1e-13,method=method)
    assert out.success
    return out.y[:,-1]


def small(M,r,c,d):
    # Even configurations are source pair, source extra, distinct sites,
    # same-site pair, same-site extra. Odd configurations have one in each side.
    def gen(a,b):
        s=sqrt(1-1/M)
        R=np.array([[a,a*sqrt(r),b*s,b*c/sqrt(M),-b*d/sqrt(r*M)],
                    [b,-b/sqrt(r),a*s,a*c/sqrt(M),a*d*sqrt(r/M)]])
        H=np.zeros((7,7))
        H[5:,:5]=R
        H[:5,5:]=R.T
        return H
    z=solve(gen(1.,0.),gen(0.,1.),r,np.eye(7)[:,0])
    p=abs(z)**2
    assert abs(sum(p)-1)<1e-9
    full=sum(p[2:5])
    mean=(1+r)*full+p[5]+r*p[6]
    return dict(both=full,distinct=p[2],ordinary=p[3],extra=p[4],low=p[5],high=p[6],
                empty=p[0]+p[1],mean=mean,final=full**2,failure=1-full**2)


def graph(M,r,sites,scale,pair=False):
    # Each excitation has a location 0 (source) to M. Repeated locations
    # have a second, orthogonal state. A forbidden state is left disconnected.
    basis=[(i,j,0) for i in range(M+1) for j in range(M+1)]+[(i,i,1) for i in range(M+1)]
    pos={s:i for i,s in enumerate(basis)}
    matrices=[]
    for direction in (0,1):
        row=[]
        col=[]
        data=[]
        for k,(i,j,h) in enumerate(basis):
            here=(i,j)[direction]
            other=(j,i)[direction]
            if here!=0:
                continue
            source=(sqrt(r) if direction==0 else -1/sqrt(r)) if h else 1.
            for m,(c,d) in enumerate(sites,1):
                repeated=m==other
                dest=[c,d*(sqrt(r) if direction==0 else -1/sqrt(r))] if repeated else [1.]
                for extra,a in enumerate(dest):
                    target=(m,j,extra) if direction==0 else (i,m,extra)
                    row.append(pos[target])
                    col.append(k)
                    data.append(scale[m-1]*source*a)
        X=coo_matrix((data,(row,col)),shape=(len(basis),len(basis))).tocsr()
        matrices.append(X+X.T)
    start=np.eye(1,len(basis))[0]
    if pair:
        from scipy.sparse.linalg import expm_multiply
        G=-1j*pi/sqrt(2*(1+r))*(matrices[0]+sqrt(r)*matrices[1])
        z=expm_multiply(G,start)
    else:
        z=solve(*matrices,r,start,"RK45")
    full=np.array([bool(i and j) for i,j,h in basis])
    ordinary=np.array([i==j and i>0 and h==0 for i,j,h in basis])
    hidden=np.array([i==j and i>0 and h==1 for i,j,h in basis])
    energy=np.array([int(i>0)+r*int(j>0) for i,j,h in basis])
    p=abs(z)**2
    assert abs(sum(p)-1)<1e-9
    # Reverse only the branch with empty source, without renormalizing.
    # Other components cannot reach the final target with the source empty.
    backward=solve(*(-a for a in matrices),r,z*full,"RK45") if r==1 else None
    if pair:
        backward=expm_multiply(-G,z*full)
    elif backward is None:
        A,B=matrices
        out=solve_ivp(lambda t,y:1j*(A@y+rate(pi/2-t,r)*(B@y)),(0.,pi/2),z*full,
                      rtol=1e-11,atol=1e-13,method="RK45")
        assert out.success
        backward=out.y[:,-1]
    assert abs(abs(backward[0])**2-p[full].sum()**2)<1e-9
    return dict(both=p[full].sum(),ordinary=p[ordinary].sum(),extra=p[hidden].sum(),
                mean=p@energy,final=abs(backward[0])**2)


def bound(M):
    # E = 4, h = 3, ell = 1, Duhamel bound for two exchanges.
    delta=1-sqrt(1-4/M)
    term=2*sqrt(4*7)*delta+sqrt(2*4*3*4/M)
    distance=2*(pi/2+pi/6)*term
    return dict(M=M,distance=distance,guarantee=max(0.,1-distance**2/2)**2)


def main():
    results=[]
    checks=[]
    controls=[]
    for r in (1,3,5):
        for M in (1,2,4,8,16,32,64,128,256,1024,4096):
            for name,c,d in (("blocked",0.,0.),("ordinary",1.,0.),("extra",1.,1.),
                             ("strong",1.,sqrt(M))):
                x=small(M,r,c,d)
                results.append(dict(r=r,M=M,kind=name,**x))
                if M<=8 or (M==16 and r==3):
                    y=graph(M,r,[(c,d)]*M,np.ones(M)/sqrt(M))
                    err=max(abs(x[k]-v) for k,v in y.items())
                    assert err<1e-8
                    checks.append(dict(r=r,M=M,kind=name,error=err,**y))
            if r==3 and M<=16:
                for mode in ("mixed","concentrated"):
                    site=[(1.,1.) if i%2==0 else (0.,0.) for i in range(M)]
                    scale=np.ones(M)/sqrt(M) if mode=="mixed" else np.eye(1,M)[0]
                    controls.append(dict(M=M,kind=mode,**graph(M,r,site,scale)))
    save("array-data",results)
    save("array-check",checks)
    pair_control=[dict(r=r,**graph(1,r,[(1.,1.)],[1.],pair=True)) for r in (1,2,3,5)]
    for row in pair_control:
        r=row["r"]
        assert abs(row["ordinary"]-4*r/(1+r)**2)<1e-10 and abs(row["final"]-1)<1e-10
    save("array-pair",pair_control)
    save("array-control",controls)
    save("array-bound",[bound(M) for M in (8,64,256,1024,4096,16384,65536,262144,1048576)])
    p=next(x['final'] for x in results if x["r"]==3 and x["M"]==8 and x["kind"]=="blocked")
    m=(p-.75)/2-.01
    n=ceil(log(100)/(2*m*m)) if m>0 else -1
    save("array-test",[dict(final=p,cut=(p+.75)/2,bias=.01,n=n,risk=exp(-2*n*m*m))])


if __name__=="__main__":
    main()
