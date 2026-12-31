"""Mean-only clocks for time-independent polarization delays. Unit bin time."""
from math import ceil,log,sqrt
import numpy as np
from join import save

I=np.eye(2,dtype=complex)
SIG=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]])
AX=np.eye(3)
TOL=1e-10
RANK=1e-9


def spin(v):
    return np.einsum("a,aij->ij",v,SIG)


def unit(v):
    return v/np.linalg.norm(v)


def controls(N,D):
    # Axes of positive (late) projector. The bypass is known without
    # an observation if the input is supported only at zero.
    rows=[("bare",[])] if N>1 else []
    if D:
        for j,b in enumerate(AX):
            rows.append(("polar"+"xyz"[j],[(b,1)]))
        for m in range(1,min(N,D)):
            for j,n in enumerate(AX):
                for s in [1,-1]:
                    rows.append((str(m)+"xyz"[j]+("+" if s==1 else "-"),
                                 [(s*n,m),(AX[(j+1)%3],1)]))
    return rows


def state(N,rng,cols):
    x=rng.normal(size=(2*N,cols))+1j*rng.normal(size=(2*N,cols))
    return (x/np.linalg.norm(x)).reshape(N,2,cols)


def direct(x,path):
    # Evolve every ensemble member as a complex wave. The eigenbasis
    # method uses only amplitudes, with no lag calculation.
    for v,d in path:
        vals,U=np.linalg.eigh(spin(v))
        assert max(abs(vals-[-1.,1.]))<TOL
        y=U.conj().T@x
        out=np.zeros((len(x)+d,2,x.shape[-1]),complex)
        out[:len(x),0]=y[:,0]
        out[d:,1]=y[:,1]
        x=U@out
    p=(abs(x)**2).sum(axis=(1,2))
    assert abs(p.sum()-1)<TOL
    return p/p.sum()


def mean(p):
    return np.arange(len(p))@p


def effect(N,path):
    # Propagate the time observable backwards, including edge bins.
    width=N+sum(d for v,d in path)
    out=np.diag(np.repeat(np.arange(width),2)).astype(complex)
    for v,d in reversed(path):
        p=(I+spin(v))/2
        width-=d
        early=np.eye(width+d,width)
        late=np.eye(width+d,width,k=-d)
        step=np.kron(early,I-p)+np.kron(late,p)
        out=step.conj().T@out@step
    return out


def summarize(x,D):
    N=len(x)
    bonds=[]
    for m in range(min(N,D)):
        cross=np.einsum("nik,njk->ij",x[:N-m],x[m:].conj())
        bonds.append(np.einsum("aij,ji->a",SIG,cross))
    return mean(direct(x,[])),np.array(bonds,dtype=complex).reshape(-1,3)


def from_means(N,D,measure):
    mu=measure.get("bare",0.)
    if D==0: return mu,np.empty((0,3),complex)
    c=np.zeros((min(N,D),3),complex)
    c[0]=[2*(measure["polar"+label]-mu)-1 for label in "xyz"]
    for m in range(1,len(c)):
        for j,letter in enumerate("xyz"):
            values=[]
            for char,s in [("+",1),("-",-1)]:
                before=mu+m*(1+s*c[0,j].real)/2
                values.append(2*(measure[str(m)+letter+char]-before)-1)
            c[m,(j+1)%3]+=sum(values)/2
            c[m,(j+2)%3]+=1j*(values[0]-values[1])/2
    return mu,c


def clock(mu,vec,path):
    # Update lag matrices only. Scalar parts at nonzero lag are omitted.
    remaining=sum(d for v,d in path)
    if remaining==0: return mu
    def matrix(m):
        if m<0: return matrix(-m).conj().T
        if m>=len(vec): return np.zeros((2,2),complex)
        return (spin(vec[m])+(I if m==0 else 0))/2
    data={m:matrix(m) for m in range(1-remaining,remaining)}
    for v,d in path:
        p=(I+spin(v))/2
        mu+=d*np.trace(p@data[0]).real
        remaining-=d
        data={m:sum(a@data[m+s-t]@b for s,a in [(0,I-p),(d,p)] for t,b in [(0,I-p),(d,p)])
              for m in range(1-remaining,remaining)}
    return mu


def traceless(A):
    return A-np.trace(A)*np.eye(len(A))/len(A)


def packed(A):
    return np.r_[A.real.ravel(),A.imag.ravel()]


def affine(N,rows):
    op=[effect(N,p) for _,p in rows]
    mat=np.array([packed(traceless(o)) for o in op]).reshape(len(rows),8*N*N)
    avg=np.array([np.trace(o).real/(2*N) for o in op])
    return mat,avg


def reconstruct(N,mat,avg,path):
    target=effect(N,path)
    t=packed(traceless(target))
    w=np.linalg.lstsq(mat.T,t,rcond=None)[0]
    return np.trace(target).real/(2*N)-avg@w,w,np.linalg.norm(w@mat-t)


def random_path(D,rng):
    left=D
    path=[]
    while left:
        d=int(rng.integers(1,min(3,left)+1))
        path.append((unit(rng.normal(size=3)),d))
        left-=d
    return path


def audit():
    rng=np.random.default_rng(270400)
    ranks=[]
    hold=[]
    for N in (1,2,4,7):
        for D in (0,1,2,3,5,8):
            rows=controls(N,D)
            mat,avg=affine(N,rows)
            s=np.linalg.svd(mat,compute_uv=False)
            count=int(N>1)+(3+6*min(N-1,D-1) if D else 0)
            assert (s>RANK).sum()==count==len(rows)
            err=0.
            for trial in range(12):
                path=random_path(D,rng) if trial else [(unit(rng.normal(size=3)),1) for _ in range(D)]
                x=state(N,rng,(1,3,2*N)[trial%3])
                e={name:mean(direct(x,p)) for name,p in rows}
                mu,c=from_means(N,D,e)
                ref,bonds=summarize(x,D)
                diff=abs(mu-ref)+np.linalg.norm(c-bonds)
                measured=mean(direct(x,path))
                pred=clock(mu,c,path)
                q,w,res=reconstruct(N,mat,avg,path)
                linear=q+w@np.array(list(e.values()))
                err=max(err,diff,res,abs(measured-pred),abs(measured-linear))
                assert err<TOL
                hold.append(dict(n=N,d=D,seed=270400,trial=trial,sections=len(path),
                     actual=measured,lag=pred,span=linear,lag_error=diff,operator_residual=res))
            ranks.append(dict(n=N,d=D,dimension=4*N*N-1,needed=count,rank=int((s>RANK).sum()),
                    smallest=min(s) if count else "",largest=max(s) if count else "",max_error=err))
    save("lag-rank",ranks)
    save("lag-holdout",hold)
    print("max error",max(z["max_error"] for z in ranks),"min singular",min(z["smallest"] for z in ranks if z["rank"]))


def examples():
    out=[]
    n=4
    for gap in [1,3]:
        for sign in (1,-1,0):
            x=np.zeros((n,2,2),complex)
            x[0,0,0]=1/sqrt(2)
            x[gap,1,0 if sign else 1]=(sign or 1)/sqrt(2)
            path=[(AX[2],gap),(AX[0],1)]
            p=direct(x,path)
            assert abs(mean(p)-gap-(1+sign)/2)<TOL
            # If lag=gap is deliberately discarded, assign zero.
            broken=clock(*summarize(x,gap),path)
            assert abs(broken-gap-.5)<TOL
            out.append(dict(gap=gap,sign=sign,bare=mean(direct(x,[])),one=mean(direct(x,path[:1])),
                      full=mean(p),early=p[gap],late=p[gap+1],ignore_lag=broken))
    save("lag-pairs",out)
    # An invisible real scalar lag. Coherent plus/minus time-bin states
    # mixed equally over two orthogonal polarizations.
    x=np.zeros((2,2,2),complex)
    x[0]=I/2
    rows=[]
    rng=np.random.default_rng(270403)
    for i in range(24):
        path=[(AX[2],1),(AX[0],1)] if not i else random_path(5,rng)
        q=[]
        for s in [1,-1]:
            x[1]=s*I/2
            q.append(direct(x,path))
        diff=abs(mean(q[0])-mean(q[1]))
        assert diff<TOL
        rows.append(dict(trial=i,seed=270403,positive=mean(q[0]),negative=mean(q[1]),
                         total_variation=sum(abs(q[0]-q[1]))/2))
    save("lag-invisible",rows)
    # Illustrative deterministic choice after the random exploration, no inference.
    bins=[]
    for s in [1,-1]:
        x[1]=s*I/2
        p=direct(x,[(AX[j],1) for j in (2,0,2)])
        assert abs(mean(p)-2)<TOL
        assert abs(p[2]-(3-2*s)/8)<TOL
        bins.extend(dict(sign=s,slot=i,probability=prob) for i,prob in enumerate(p))
    save("lag-shapes",bins)


def inference():
    N,D=4,3
    rows=controls(N,D)
    mat,avg=affine(N,rows)
    target=[(unit(a),1) for a in np.array([[1.,2,3],[2,-1,1],[1,1,-1]])]
    offset,w,res=reconstruct(N,mat,avg,target)
    assert res<TOL
    x=state(N,np.random.default_rng(270401),3)
    rng=np.random.default_rng(270402)
    n=30000
    bias=.003
    records=[]
    readings={}
    raw={}
    weights=np.r_[w,-1.]
    sizes=[]
    for (name,path),coef in zip(rows+[("target",target)],weights):
        p=direct(x,path)
        hits=rng.multinomial(n,p)
        sizes.append(len(p)-1)
        readings[name]=mean(hits/n)
        raw[name]=mean(p)
        records.append(dict(setting=name,coefficient=coef,exact=mean(p),measured=mean(hits/n),n=n,
               **{"bin"+str(i):hits[i] if i<len(p) else 0 for i in range(7)}))
    for record in (readings,raw):
        assert abs(clock(*from_means(N,D,record),target)-(offset+w@np.array(list(record.values())[:-1])))<TOL
    predict=clock(*from_means(N,D,readings),target)
    systematic=bias*sum(abs(weights))
    width2=sum((weights*np.array(sizes))**2)
    stat=sqrt(width2*log(200)/(2*n))
    radius=stat+systematic
    safe=ceil(width2*log(200)/(2*(.15-systematic)**2)) if systematic<.15 else ""
    result=dict(state_seed=270401,count_seed=270402,offset=offset,predicted=predict,observed=readings["target"],
       exact=raw["target"],contrast=predict-readings["target"],systematic=systematic,stat=stat,
       radius=radius,reject=int(abs(predict-readings["target"])>radius),required=safe)
    print(result)
    save("lag-counts",records)
    save("lag-test",[result])


if __name__=="__main__":
    audit()
    examples()
    inference()
