"""A partial number mark. Independent bounds and an energy-block recovery."""
import numpy as np
from numberprint import examples,gram
from common import save


def close(a,b,tol=1e-9):
    assert np.max(abs(a-b))<tol,(a,b)


def geometry(T,k,energy):
    r=gram(T)
    V=T[:,:,:,energy==0].reshape(len(r),-1)
    G=V@V.T
    close(r[:,None]*G,r[None,:]*G)
    x=[]
    weight=[]
    for a in sorted(set(k)):
        rows=np.flatnonzero(np.tile(k==a,len(T)))
        prob=r[rows[0]]
        close(r[rows],prob)
        vals=np.linalg.eigvalsh(G[np.ix_(rows,rows)])/prob
        assert vals.min()>-1.e-10 and vals.max()<1+1.e-10
        x.extend(vals.clip(0,1))
        weight.extend([prob]*len(vals))
    x=np.array(x)
    x[abs(x-1)<1e-12]=1
    x[x<1e-12]=0
    return np.array(weight),x


def solve(p,x,c):
    t=np.sqrt(1-c*c)
    U=np.column_stack([np.full(len(p),c),t*(2*x-1),2*t*np.sqrt(x*(1-x))])
    mean=p@U
    n=mean/np.linalg.norm(mean)
    for i in range(10000):
        roots=np.sqrt((1+U@n)/2)
        grad=(p/(4*roots))@U
        best=np.linalg.norm(grad)
        gap=max(0.,best-grad@n)
        if gap<1.e-14:break
        # Damping prevents iterates from jumping to an antipode.
        eta=1.
        while eta>1.e-10:
            trial=n+eta*grad
            trial/=np.linalg.norm(trial)
            if p@np.sqrt(np.maximum(0,(1+U@trial)/2))>=p@roots-1.e-15:
                n=trial
                break
            eta*=.5
    assert gap<1.e-12
    val=p@roots
    return n,val**2,(val+gap)**2,(1+np.linalg.norm(mean))/2


def reader(T,k,energy,c,n):
    # Build pure amplitudes for the two alternative screen states.
    h=np.sqrt((1+c)/2)
    l=np.sqrt((1-c)/2)
    tags=np.column_stack([np.full(len(energy),h),np.where(energy==0,l,-l)])
    r=gram(T)
    state=np.einsum("iabm,me->iabme",T,tags).reshape(len(r),-1,2)
    # In this basis the common Bloch component is z.
    sig=np.array([[1+n[0],n[1]],[n[1],1-n[0]]])/2
    eig,U=np.linalg.eigh(sig)
    J=(U*np.sqrt(eig.clip(0)))@U.T
    overlap=np.zeros((2,2))
    for a in sorted(set(k)):
        rows=np.flatnonzero(np.tile(k==a,len(T)))
        H=state[rows]
        cols=np.flatnonzero(np.linalg.norm(H,axis=(0,2))>1.e-12)
        H=H[:,cols]
        # L maps physical input columns to target output and auxiliary.
        L=np.einsum("x,xye,ej->xjy",np.sqrt(r[rows]),H,J).reshape(2*len(rows),-1)
        u,s,v=np.linalg.svd(L,full_matrices=False)
        D=(u*(s>1.e-12))@v
        # Remaining directions may be flagged without changing this score.
        assert np.linalg.svd(D,compute_uv=False)[0]<1+1e-9
        overlap+=np.einsum("x,xye,xjy->ej",np.sqrt(r[rows]),H,D.reshape(len(rows),2,-1))
    return np.linalg.norm(overlap)**2


def main():
    data=[]
    angles=[]
    marks=[]
    for key,(T,k,E,w) in examples():
        if key.startswith("54M"):continue
        p,x=geometry(T,k,E)
        v=p@x
        summary={}
        for r,y in zip(p,x):
            y=round(float(y),12)
            summary[y]=summary.get(y,0)+r
        for y,r in summary.items():
            marks.append(dict(code=key,vacuum_given_direction=y,weight=r))
        _,empty,_,_=solve(p,x,0.)
        var=v*(1-v)-(p@np.sqrt(x*(1-x)))**2
        for c in np.r_[np.linspace(0,1,41),.999,.99999,.9999999]:
            n,score,upper,mean=solve(p,x,c)
            checked=reader(T,k,E,c,n)
            close(checked,upper,1e-8)
            original=1-2*v*(1-v)*(1-c)
            switch=c+(1-c)*empty
            assert original<=score+1.e-9 and score<=min(mean,switch)+1.e-9
            if c==.9999999:
                close((1-score)/(1-c*c),var,1.e-6)
            data.append(dict(code=key,c=c,readability=np.sqrt(1-c*c),fixed=original,
                             optimum=score,upper=upper,implemented=checked,
                             mean_squared=mean,flag_given=switch,weak_coefficient=var))
        if key=="54Q":
            for turn in np.arange(25)*np.pi/12:
                raw=np.cos(turn/2)
                _,best,_,_=solve(p,x,abs(raw))
                angles.append(dict(turn=turn,raw=raw,fixed=1-2*v*(1-v)*(1-raw),
                                   phase_corrected=1-2*v*(1-v)*(1-abs(raw)),optimal=best))
    save("faintprint-data",data)
    save("faintprint-clock",angles)
    save("faintprint-directions",marks)
    print([q for q in data if q['code']=='54Q' and q['c']==.5])


if __name__=="__main__":
    main()
