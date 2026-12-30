"""46N. Fixed-energy receiver fractions indexed by rounded or analog delays."""
from math import pi,cos,sin,sqrt,ceil,log2
import numpy as np
from scipy.optimize import linprog
from scipy.stats import binom
from common import save


def arc(d):
    a=np.linspace(0,pi/2,d)
    y=np.stack([np.cos(a),np.sin(a)])
    y[0,-1]=y[1,0]=0.
    return y


def bits(d):
    m=ceil(log2(d+1))
    return np.array([[(j>>k)&1 for j in range(1,d+1)] for k in range(m)],float)


def minimize(profile,j):
    # Least local share allowed by the hidden *mean* coordinate constraints.
    d=profile.shape[1]
    return linprog(np.eye(d)[j],A_ub=np.ones((1,d)),b_ub=np.ones(1),
                   A_eq=profile,b_eq=profile[:,j],bounds=(0.,1.),method='highs').fun


def geometry():
    cells=[]
    for d in (2,3,4,5,8,17):
        arc2=arc(d)
        for kind,Y in [('circle',arc2),('cosine',arc2[:1]),('binary',bits(d)),
                       ('no_last_bit',bits(d)[:-1]),('rounded',np.round(arc2*4)/4)]:
            for j in range(d):
                x=minimize(Y,j)
                if kind in ('circle','binary'):
                    assert abs(x-1)<1.e-9
                cells.append(dict(d=d,kind=kind,profiles=len(Y),path=j,minimum=x))
    save("arcaddress-vertices",cells)


def choi(Y,X):
    # Columns represent the actual hidden energy distribution on each branch.
    # A label retains orthogonality even when the subsystems share energies.
    d=Y.shape[1]
    inp=np.eye(d,dtype=complex)/sqrt(d)
    vals=[]
    for row in Y:
        psi=inp.copy()
        target=inp.copy()
        for j in range(d):
            for k in range(d):
                psi[j,:]*=np.exp(.5j*pi*row[k]*X[k,j])
            target[j,:]*=np.exp(.5j*pi*row[j])
        vals.append(1-abs(np.vdot(target,psi))**2)
    return np.array(vals)


def controls():
    out=[]
    for d in (2,3,4,5,8,17):
        Y=arc(d)
        j=0 if d==2 else 1
        for name in ('correct','spill','wrong','middle','fake'):
            X=np.eye(d)
            if name=='spill':
                X[:,j]=0.
            if name=='wrong':
                X[:,j]=X[:,j+1]
            if name=='middle':
                if d==2:
                    continue
                X[:,j]=(X[:,j-1]+X[:,j+1])/2
            if name=='fake':
                X[:,j]=1/d
            rates=choi(Y,X if name!='fake' else np.eye(d))
            for k,f in enumerate(rates):
                out.append(dict(d=d,model=name,path=j,profile=k,local=X[j,j],miss=f))
    save("arcaddress-controls",out)


def near():
    rows=[]
    for d in range(3,65):
        j=1
        Y=arc(d)
        X=np.eye(d)
        X[:,j]=(X[:,0]+X[:,2])/2
        rates=choi(Y,X)
        gamma=1-cos(pi/(2*(d-1)))
        for k in (0,1):
            phase=(pi/2)*gamma*Y[k,j]
            fail=4*(d-1)/d**2*sin(phase/2)**2
            assert abs(rates[k]-fail)<1.e-9
            rows.append(dict(d=d,profile=k,margin=gamma,phase=phase,miss=fail,
                         propagated=rates[k],binary=ceil(log2(d+1)),
                         two_path=sin(phase/2)**2))
    save("arcaddress-data",rows)
    miss=next(x['miss'] for x in rows if x["d"]==4 and x['profile']==0)
    high=.0002
    low=miss-.0002
    assert high<low
    for n in range(1,50000):
        k=int(binom.ppf(.99,n,high))+1
        if binom.sf(k-1,n,high)<=.01 and binom.cdf(k-1,n,low)<=.01:
            break
    else:
        raise ArithmeticError
    save("arcaddress-test",[dict(prob=miss,high=high,low=low,launches=n,cut=k,
                                 false_alarm=binom.sf(k-1,n,high),miss_error=binom.cdf(k-1,n,low))])


def perturbed():
    gen=np.random.default_rng(4614)
    rows=[]
    for d in (2,3,4,5,8,17):
        Y=arc(d)
        for v in (.0001,.005,.05):
            T=gen.dirichlet(np.ones(d+1),size=d).T[:d]
            X=(1-v)*np.eye(d)+v*T
            fail=choi(Y,X)
            t=sqrt(2*d*max(fail)/(1+sqrt(1-max(fail))))
            err=np.max(abs(Y@X-Y))
            eps=(2+2*sqrt(2))*t
            gamma=1-cos(pi/(2*(d-1)))
            assert err<eps+1.e-9 and max(1-np.diag(X))<=sqrt(2)*eps/gamma+1.e-9
            rows.append(dict(d=d,perturb=v,fail=max(fail),coordinate_error=err,
                             coordinate_limit=eps,worst_path=max(1-np.diag(X)),
                             path_limit=min(1.,sqrt(2)*eps/gamma)))
    save("arcaddress-perturb",rows)


if __name__=="__main__":
    geometry()
    controls()
    near()
    perturbed()
