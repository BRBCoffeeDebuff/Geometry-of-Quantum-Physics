"""48U. Recover one hidden number coefficient from a single additional probability."""
from itertools import product
import numpy as np
from scipy.optimize import brentq
from fullclock import patterns,conv,generating,witness
from darkmode import delay,threshold
from common import save


def setting(s):
    C=delay(np.zeros(3))
    v=np.linalg.pinv(C.conj().T)@np.array([s,1.,0.])
    return v/np.linalg.norm(v)


def gen(t,v):
    # Independent bunched output statistics for a single polarization.
    from itertools import permutations
    a=v.conj()@delay(np.zeros(len(v)-1))
    h=np.outer(a.conj(),a)
    q=np.zeros(len(t)+1,dtype=complex)
    for p in set(permutations(t)):
        tmp=np.ones(1)
        for i,j in zip(t,p):
            tmp=np.convolve(tmp,[int(i==j)-h[i,j],h[i,j]])
        q+=tmp
    assert abs(q.imag).max()<1.e-9 and abs(q.sum()-1)<1.e-8
    return q.real


def rank(B):
    return int(np.sum(np.linalg.svd(B,compute_uv=False)>1.e-9))


def columns(m,d,labels):
    ts=patterns(m,d)
    return [(t,s) for t in ts for s in (ts if labels==2 else [()])
            if len(t)+len(s)<=d and (labels==1 or t<=s)]


def system(m,d,labels,selected):
    ts=patterns(m+1,d)
    cols=columns(m,d,labels)
    A=[];R=[]
    for a,b in cols:
        n=len(a)+len(b)
        h=conv(generating(a),generating(b))
        A.append([h[z]/4**n for z in ts])
        R.append(np.eye(d+1)[n])
    A,R=np.array(A).T,np.array(R).T
    ops={'clock':np.zeros((0,len(cols)))}
    for name,v in selected.items():
        U={a:gen(a,v) for a in patterns(m,d)}
        H=np.zeros((d+1,len(cols)))
        for j,(a,b) in enumerate(cols):
            q=np.convolve(U[a],U[b])
            H[:len(q),j]=q
        ops[name]=H if name in ('smooth','shift') else H[-1:]
    answers=[]
    for key,H in ops.items():
        X=np.vstack([A,H])
        loss=rank(np.vstack([X,R]))-rank(X)
        answers.append(dict(M=m,cap=d,labels=labels,setting=key,columns=len(cols),
                            rank=rank(X),missing=loss))
        if m==3:
            assert loss==int(d==4 and labels==2 and key in ('clock','smooth'))
        if key=='shift' and labels==2:assert loss>0
    return answers,A,R,ops,cols


def example(A,R,ops,cols):
    # Cancel the smooth output difference with a remote, invisible exchange.
    v=np.array([witness()[x] for x in cols],dtype=float)
    assert np.max(abs(A@v))<1.e-10
    z=np.zeros_like(v)
    for m,c in [(1,1),(2,-1),(3,1/3)]:
        z[cols.index(((),(0,)*m+(2,)))]+=c
        z[cols.index(tuple(sorted(((0,)*m,(2,)))))]-=c
    S=ops['smooth']
    b=v-(S@v)[-1]/(S@z)[-1]*z
    b/=b.clip(0).sum()
    assert max(np.max(abs(A@b)),np.max(abs(S@b)))<1.e-9
    a=b.clip(0);c=(-b).clip(0)
    assert abs((R@b)[1])>.01
    save('missingterm-control',[dict(input_H=str(tuple(k+1 for k in x)),
                                input_V=str(tuple(k+1 for k in y)),A=p,B=q)
                                for (x,y),p,q in zip(cols,a,c) if p+q>1.e-10])
    save('missingterm-break',[dict(measure=key,event=k,A=p,B=q) for key,U in
                              [('input',R),('smooth',S),('filtered_four',ops['best'])]
                              for k,(p,q) in enumerate(zip(U@a,U@c))])
    rows=[]
    for key in ['center','best']:
        H=np.vstack([A,ops[key]])
        L=R@np.linalg.pinv(H,rcond=1.e-11)
        assert np.max(abs(L@H-R))<1.e-8
        rng=np.random.default_rng(4821)
        p=rng.dirichlet(np.ones(len(cols)),20)
        e=np.max(abs(p@H.T@L.T-p@R.T))
        assert e<1.e-8
        rows.append(dict(filter=key,max_error=e,gain_single=L[1,-1],
                         clock_weight_range=np.ptp(L[1,:-1])))
    save('missingterm-fit',rows)
    rows=[]
    for key in ['center','best']:
        U=ops[key][0]
        a=.9**4*U@v.clip(0)/30
        b=.9**4*U@(-v).clip(0)/30
        for err in [.001,0.]:
            rows.append(dict(filter=key,A=a,B=b,**threshold(b,a,err)))
    save('missingterm-test',rows)


if __name__=="__main__":
    s=brentq(lambda s:3*s**3-10*s+4,0.,1.)
    v=np.array([np.sqrt(2)-1,1,1,np.sqrt(2)-1])
    selected={'smooth':v/np.linalg.norm(v),'center':setting(0.),'best':setting(s)}
    rows=[]
    for m,d,labels in [(3,3,2),(3,4,1),(3,4,2),(4,4,2)]:
        V=selected if m==3 else {'shift':np.r_[setting(0.),0.]}
        r,A,R,ops,cols=system(m,d,labels,V)
        rows.extend(r)
        if m==3 and d==4 and labels==2:example(A,R,ops,cols)
    save("missingterm-data",rows)
    rows=[]
    for x in [*np.linspace(0,1.8,181),s]:
        v=setting(x)
        a,b,c=abs(v@delay(np.zeros(3)))**2
        assert c<1.e-9
        g=b*b*(b-a)**2
        assert abs(g-(1-x*x)**2/(3*x*x-4*x+4)**4)<1.e-8
        rows.append(dict(ratio=x,first=a,second=b,last=c,H=g,gap=g*.9**4/30))
    save("missingterm-opt",rows)
