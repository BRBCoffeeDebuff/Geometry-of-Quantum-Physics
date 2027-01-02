"""91V. Dark load. One matrix and two posterior measurements."""
from common import np, save, figure, finish, blue, green, orange, gray
from scipy.stats import beta
from fractions import Fraction as Q
from math import isqrt
name='darkload'
rng=np.random.default_rng(91022)

from scipy.optimize import minimize,minimize_scalar
def score(E,l):
    t=E[0,1]
    q=np.trace(E)
    if q<=0:return .5
    return (1-E[0,0]+t*t*((1+l)/q+l/(2-q)))/2
def other(E,l):
    q=np.trace(E);t=E[0,1]
    g=t*((1+l)/q+l/(2-q))
    h=t*t*(-(1+l)/q**2+l/(2-q)**2)
    return np.array([[h-1,g],[g,h]])/2
def trial(P,c,l):
    G=P*np.array([[1,c],[c,1]])
    B=np.sqrt(P)*np.array([[1,c],[0,np.sqrt(1-c*c)]])
    def form(z):
        t,r,s=z
        x=np.array([[np.cos(t),np.sin(t)],[-np.sin(t),np.cos(t)]])@B
        return x.T@np.diag([r,s])@x
    def fun(z):
        return score(form(z),l)
    res=min([minimize(fun,[t,1,.1],method='L-BFGS-B',bounds=[(None,None),(0,1),(0,1)],options=dict(ftol=1e-15,gtol=1e-12)) for t in [-.5,0,.4]],key=lambda v:v.fun)
    E=form(res.x)
    # If the angle search stalls, move along the best linear descent
    # in transmission-matrix coordinates and refine the eigencoordinates.
    T=res.x
    for _ in range(5):
        K=other(E,l)
        e,W=np.linalg.eigh(B@K@B.T)
        if (K*E).sum()-np.minimum(0,e).sum()<1.e-8:
            break
        Y=B.T@(W*(e<0))@W.T@B
        line=minimize_scalar(lambda v:score(E+v*(Y-E),l),bounds=(0,1),method='bounded')
        E=E+line.x*(Y-E)
        J=np.linalg.inv(B)
        d,U=np.linalg.eigh(J.T@E@J)
        seed=[np.arctan2(U[1,1],U[0,1]),d[1],d[0]]
        upd=minimize(fun,seed,method='L-BFGS-B',bounds=[(None,None),(0,1),(0,1)],options=dict(ftol=1e-15,gtol=1e-12))
        T=upd.x
        E=form(T)
    K=other(E,l)
    diff=(K*E).sum()-np.minimum(0,np.linalg.eigvalsh(B@K@B.T)).sum()
    return T,score(E,l),E,diff,(K*(np.eye(2)-G)).sum(),np.linalg.eigvalsh(K)



def check_primary():
    # Feasible rank-one early extraction and rational gradient proof.
    u=Q(9036,100000)
    x=Q(3,8)/(1-u+u*u)
    y=x*u*u
    t=x*u
    q=x+y
    assert (Q(1,2)-x)*(Q(1,2)-y)==(Q(1,4)-t)**2 and x<Q(1,2) and y<Q(1,2)
    val=(1-x+4*t*t/q+3*t*t/(2-q))/2
    g=t*(4/q+3/(2-q))
    h=t*t*(-4/q**2+3/(2-q)**2)
    a,b,d=(h-1)/2,g/2,h/2
    v=(a+b+d)/2
    det=Q(3,16)*(a*d-b*b)
    assert det<0
    disc=v*v-4*det
    root=Q(isqrt(int(10**30*disc))+1,10**15)
    floor=val-(a*x+2*b*t+d*y)+(v-root)/2
    slope=(a-b+d)/2
    assert floor>Q(3036137565,10**10) and val<Q(3036137566,10**10)
    assert slope>Q(-373,1000)
    return dict(lower=float(floor),upper=float(val),dark_slope=float(slope),
                lower_n=floor.numerator,lower_d=floor.denominator,
                upper_n=val.numerator,upper_d=val.denominator)


def root_matrix(G):
    e,U=np.linalg.eigh(G)
    assert e.min()>-1.e-8
    return np.diag(np.sqrt(np.maximum(0,e)))@U.T


def optical(E,P,c,l):
    G=P*np.array([[1.,c],[c,1.]])
    source=root_matrix(G)
    split=np.vstack([root_matrix(E),root_matrix(G-E)])
    # Unitary input coupler with two empty modes.
    src=np.vstack([source,np.zeros((2,2))])
    U,_,W=np.linalg.svd(split@src.T)
    out=(U@W)@src
    assert np.max(abs(out-split))<1e-8
    vals=[]
    for group,Z in enumerate([out[:2],np.vstack([out[2:],root_matrix(np.eye(2)-G)])]):
        V=np.linalg.eigh(Z@np.diag([1.,-1.])@Z.T)[1]
        for hh,ll in abs(V.T@Z)**2:
            b=hh/(hh+ll) if hh+ll>1.e-15 else 0.
            a=b if group==0 else 0.
            vals.append(dict(early=a,late=b,x=hh,y=ll,
                             J=(hh*((1-a)**2+l*(1-b)**2)+ll*(a*a+l*b*b))/2))
    assert max(abs(sum(row[k] for row in vals)-1) for k in ['x','y'])<1e-8
    assert abs(sum(row['J'] for row in vals)-score(E,l))<1e-8
    return vals


save(name+'-rational',[check_primary()])
rows=[]
for P,c in [(.5,.5),(.3,.5),(.75,.25),(.4,.95),(.65,.12),(.9,.1)]:
    for l in [0,.001,.01,.02,.03,.04,.05,.1,.25,.5,1.,2.,3.,4.,8.]:
        pars,f,E,gap,slope,e=trial(P,c,l)
        vals=optical(E,P,c,l)
        assert gap<1e-7
        rows.append(dict(P=P,c=c,penalty=l,early_high=E[0,0],early_low=E[1,1],
                         overlap=E[0,1],largest=max(pars[1:]),smallest=min(pars[1:]),
                         cost=f,support_gap=gap,slope=slope,
                         wait=.5,all_early=score(P*np.array([[1,c],[c,1]]),l),
                         keep_label=(1-P+P*c*c)/2))
        if P==c==.5 and l==3:
            save(name+'-ports',vals)
save(name+'-data',rows)


def experiment(case,p,cost,blank,corrupt):
    N=250000
    M=100000
    times=25000
    x=rng.multinomial(N,np.r_[np.array(p)*(1-corrupt),corrupt],size=times)
    y=rng.binomial(M,blank+(1-blank)*corrupt,times)
    seen=x@np.r_[cost,4.]/N
    upper=seen+.002+4*np.sqrt(np.log(400)/(2*N))
    outcomes,inv=np.unique(y,return_inverse=True)
    u=np.ones(len(outcomes))
    ok=outcomes<M
    u[ok]=beta.ppf(.9975,outcomes[ok]+1,M-outcomes[ok])
    floor=.3036137565-.001-.001-.373*np.minimum(1,u[inv]+.0001)
    hit=upper<floor
    return dict(case=case,corrupt=corrupt,N=N,M=M,upper=upper.mean(),floor=floor.mean(),
                dark_rate=y.mean()/M,power=hit.mean(),se=hit.std()/np.sqrt(times))


power=[]
for corrupt in [0,.001,.003,.005,.01]:
    for lab,v in [('pay_on_vacuum',1.),('blank_wire',0.)]:
        # 91T's powered reader at the prescribed penalty.
        power.append(experiment(lab,[.3125,.5,.1875],[(32/37)**2,4*(5/37)**2,0],v,corrupt))
    power.append(experiment('preserve_label',[.3125,.6875],[1,0],0.,corrupt))
save(name+'-power',power)
fig,(ax,bx)=figure(name,'What changes if a blank input cannot start a payment?',(11,4.05))
px=[r for r in rows if r['P']==.5 and r['penalty']<=.1]
ax.plot([r['penalty'] for r in px],[r['smallest'] for r in px],'o-',color=green)
ax.set(xlabel='Penalty on final error',ylabel='Fraction of second mode tapped',
       title='A partial tap can help',ylim=(-.05,1.05))
for P,col in [(.5,blue),(.3,orange),(.75,green)]:
    z=[r for r in rows if r['P']==P]
    bx.plot([r['penalty'] for r in z],[r['keep_label']-r['cost'] for r in z],
            color=col,label=f"P = {P}, c = {z[0]['c']}")
bx.set(xlabel='Penalty on final error',ylabel='Reduction in weighted error',title='Benefit of risking a wrong label')
bx.legend(fontsize=8)
finish(fig,name)
