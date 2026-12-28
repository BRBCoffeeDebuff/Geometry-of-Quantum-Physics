"""Unknown mixing weights from two preparations sharing one difference."""
import math
import numpy as np
from scipy.special import ndtr
from scipy.optimize import linprog, OptimizeWarning
import warnings
from fractions import Fraction as Fr
from functools import lru_cache
from scipy.integrate import quad
from join import save
import narrow

A=.28
CENTER=4.
N=200_000
BIAS=.001
RNG=np.random.default_rng(271700)


def bins(step):
    edge=np.r_[-np.inf,np.linspace(-6.,6.,round(12/step)+1),np.inf]
    h=((edge[:-1]>=-.5)&(edge[1:]<=.5)).astype(float)
    return edge,h


def state(centers,weights,edge):
    """Squared real Gaussian sums by a signed normal mixture."""
    m=np.asarray(centers)
    product=np.outer(weights,weights)*np.exp(-(m[:,None]-m[None,:])**2/8)
    d=edge[:,None,None]-.5*(m[:,None]+m[None,:])
    values=(np.diff(ndtr(d),axis=0)*product[None,:,:]).sum(axis=(1,2))
    norm=product.sum()
    assert min(values)>-1.e-11 and abs(sum(values)/norm-1)<1.e-10
    return np.maximum(0.,values/norm),norm


def choices(a,background,edge):
    centers=[2*a,-2*a,background or 0.]
    u=np.array([1.,0.,float(background is not None)])
    v=np.array([0.,1.,float(background is not None)])
    laws=[]
    squares=[]
    for amplitude in (u,v,u+v,u-v):
        law,norm=state(centers,amplitude,edge)
        laws.append(law)
        squares.append(norm)
    pu,pv,ps,pf=laws
    x,y,z,t=squares
    p=x/(x+y)
    w=t/(2*(x+y))
    assert abs(z+t-2*(x+y))<1.e-10
    assert abs(p*pu+(1-p)*pv-(1-w)*ps-w*pf).max()<1.e-10
    return np.array(laws),p,w


def blocks(data):
    return [np.stack((v-s,u-v),axis=1) for (u,v,s,_),p,w in data]


def transfer(x,a,upper):
    # Allowed range for the nearby first excitation by contraction alone.
    theta=math.acos(math.sqrt(a*a/math.sinh(a*a)))
    angle=math.asin(math.sqrt(np.clip(x,0,1)))
    return math.sin(min(math.pi/2,angle+theta) if upper else max(0.,angle-theta))**2


def osc(row):
    return float(np.ptp(row))


def analytic(data,h,delta):
    left,right=blocks(data)
    m=np.c_[left,-right]
    sv=np.linalg.svd(m,compute_uv=False)
    if sv[-1]<1.e-12:
        return 1.,sv[-1],None,None
    inv=np.linalg.pinv(m)
    assert abs(inv@m-np.eye(4)).max()<1.e-8
    k=osc(inv[0]+inv[2])
    gamma=(h@left)@inv[:2]
    b=max(osc(h-gamma),osc(gamma))
    if delta*max(k,osc(inv[0]),osc(inv[2]))>=1.:
        return 1.,sv[-1],k,b
    return min(1.,delta*b*sum(1/d[2] for d in data)/(1-delta*k)),sv[-1],k,b


def segment_distance(u,v,s):
    # Exact minimum at an endpoint or a breakpoint of the absolute residual.
    z=u-v
    points=np.clip((s-v)[abs(z)>1.e-15]/z[abs(z)>1.e-15],0.,1.)
    return min(.5*sum(abs(v+x*z-s)) for x in np.r_[0.,points,1.])


def optimize(data,h,delta):
    # Independent direct constraints on probability vectors. Unknown x=1/w,
    # y=p/w. If w=0 is allowed, that comparison imposes no restriction.
    keep=[d[0] for d in data if segment_distance(*d[0][:3])>delta+1.e-12]
    m=len(h)
    variables=m+(m+2)*len(keep)
    rows=[]
    rhs=[]
    for j,(u,v,s,_) in enumerate(keep):
        start=m+(m+2)*j
        x,y=start,start+1
        t=slice(start+2,start+2+m)
        block=np.zeros((m,variables))
        block[:,:m]=-np.eye(m)
        block[:,x]=v-s
        block[:,y]=u-v
        for sign in (1,-1):
            tmp=sign*block
            tmp[:,t]=-np.eye(m)
            rows.extend(tmp)
            rhs.extend(-sign*s)
        box=np.zeros((2,variables))
        box[0,x]=-2*delta
        box[0,t]=1.
        box[1,x]=-1.
        box[1,y]=1.
        rows.extend(box)
        rhs.extend([0.,0.])
    eq=np.zeros((1,variables))
    eq[0,:m]=1
    bounds=[(0,None)]*variables
    for j in range(len(keep)):
        bounds[m+(m+2)*j]=(1,None)
    def solve(sign):
        obj=np.zeros(variables)
        obj[:m]=sign*h
        with warnings.catch_warnings():
            # This is a native HiGHS option passed through scipy.optimize.
            warnings.filterwarnings('ignore',message='Unrecognized options detected.*small_matrix_value',category=OptimizeWarning)
            r=linprog(obj,A_ub=rows if rows else None,b_ub=rhs if rhs else None,
             A_eq=eq,b_eq=[1],bounds=bounds,method='highs',
             options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9,
                      'small_matrix_value':1.e-12})
        assert r.success,r.message
        return sign*r.fun
    return solve(1.),solve(-1.)


def bounds():
    table=[]
    weights=[]
    for a,z in [(A,CENTER),(A,1.),(A,2.),(A,6.),(.1,CENTER),(.5,CENTER),(.8,CENTER),(A,None)]:
        for step in (.5,.25,.125):
            edge,h=bins(step)
            data=[choices(a,b,edge) for b in (None,z)]
            ref=data[0][0][3]@h
            if step==.125:
                for j,(laws,p,w) in enumerate(data):
                    weights.append(dict(a=a,center=z,pair=j,p=p,w=w,
                        distance_sum_to_pair=segment_distance(*laws[:3]),
                        u=laws[0]@h,v=laws[1]@h,s=laws[2]@h,f=ref))
            for d in (0.,.0001,.001,.005):
                err,sv,k,b=analytic(data,h,d)
                lo,hi=optimize(data,h,d)
                assert lo>=ref-err-1.e-8 and hi<=ref+err+1.e-8
                assert lo-1.e-8<=ref<=hi+1.e-8
                if d==0. and sv>1.e-8:
                    assert max(hi-ref,ref-lo)<1.e-8,(a,z,step,lo,ref,hi)
                table.append(dict(a=a,center=z,width=step,delta=d,singular_min=sv,
                      kappa=k,amplifier=b,err=err,usual=ref,low=lo,high=hi,
                      first_low=transfer(lo,a,False),first_high=transfer(hi,a,True)))
    save('intersect-limits',table)
    save('intersect-weights',weights)



@lru_cache(None)
def cdf(x):
    """Rigorous rational brackets for the standard normal CDF."""
    if x<0:
        lo,hi=cdf(-x)
        return 1-hi,1-lo
    val=Fr(0)
    t=x
    for j in range(101):
        val+=t/(2*j+1)
        t*=-x*x/(2*(j+1))
    return Fr(1,2)+C0*(val+t/203),Fr(1,2)+C1*val


@lru_cache(None)
def overlap(x):
    t=Fr(1)
    v=t
    for j in range(1,41):
        t*=-x*x/(8*j)
        v+=t
    return v-t*x*x/(8*41),v


C0=Fr('.39894228040143267')
C1=Fr('.39894228040143268')


def certificate():
    # Establish the 1/sqrt(2 pi) bracket using Machin's identity.
    def atan(z,n):
        return sum((-1)**i*z**(2*i+1)/(2*i+1) for i in range(n+1))
    pi0=16*atan(Fr(1,5),19)-4*atan(Fr(1,239),20)
    pi1=16*atan(Fr(1,5),20)-4*atan(Fr(1,239),19)
    assert 2*C0*C0*pi1<1<2*C1*C1*pi0
    cut=[Fr(n,2) for n in (-3,-2,-1,1,2,3,4,6)]
    g=[Fr(n,1000) for n in (-777,-201,0,223,0,-762,-577,0,-777)]
    f=[int(i==3)-g[i] for i in range(9)]

    def interval(x,l):
        lo=hi=dl=du=Fr(0)
        for u in x:
            for v in x:
                jl,jh=overlap(u-v)
                dl+=jl
                du+=jh
                cs=[(Fr(0),Fr(0))]+[cdf(a-(u+v)/2) for a in cut]+[(Fr(1),Fr(1))]
                for j,w in enumerate(l):
                    a=max(0,cs[j+1][0]-cs[j][1])*jl*w
                    b=(cs[j+1][1]-cs[j][0])*jh*w
                    lo+=min(a,b)
                    hi+=max(a,b)
        return min(lo/dl,lo/du),max(hi/dl,hi/du)

    top=Fr(0)
    rows=[]
    for i,ell in enumerate((f,g)):
        extra=[Fr(4)]*i
        u=[Fr('0.56')]+extra
        v=[Fr('-0.56')]+extra
        score=[interval(state,ell) for state in (u,v,u+v)]
        top+=score[2][1]
        span=max(ell)-min(ell)
        diff=score[2][0]-max(r[1] for r in score[:2])-Fr(1,1000)*span
        assert diff>Fr('0.000006')
        rows.append(dict(pair=i,u_high=float(score[0][1]),v_high=float(score[1][1]),
          sum_low=float(score[2][0]),sum_high=float(score[2][1]),osc=float(span),slack=float(diff)))
    assert top<Fr('0.071865')
    # sin(angle between difference and first excitation) <= a^2/sqrt(6)
    assert Fr('.2681')**2>top and Fr('.0321')**2>Fr('.28')**4/6
    assert Fr('.964')**2>1-Fr('0.071865')
    assert (Fr('.2681')+Fr('.0321')*Fr('.964'))**2<Fr('.090')
    save("intersect-certificate",rows)


def controls():
    # Independent wavefunction quadrature and an explicit experiment on
    # nominal joint laws (not used in the preceding weight-free calculation).
    rows=[]
    counts=[]
    edge,h=bins(.25)
    y,c=narrow.projection(A)
    def alt_pdf(t):
        p=c*(narrow.g(t,y)+narrow.g(t,-y))
        return (2*p-abs(narrow.source(t,A)))**2
    alt=np.array([quad(alt_pdf,max(l,-14.),min(r,14.),epsabs=1.e-13)[0]
                  for l,r in zip(edge[:-1],edge[1:])])
    assert abs(alt.sum()-1)<1.e-10
    for j,bg in enumerate((None,CENTER)):
        ref,pr,w=choices(A,bg,edge)
        def base(x,s):
            return narrow.g(x,2*s*A)+(narrow.g(x,bg) if bg is not None else 0.)
        def profile(x,i):
            u,v=base(x,1),base(x,-1)
            return (u,v,u+v,u-v)[i]**2
        for i in range(4):
            analytic=ref[i]@h
            independent=quad(profile,-.5,.5,args=(i,),epsabs=1.e-12)[0]/quad(
                      profile,-14,14,args=(i,),epsabs=1.e-12,epsrel=1.e-12)[0]
            assert abs(analytic-independent)<1.e-8
        for model in ('ordinary','reflected'):
            hist=ref.copy()
            if model=='reflected':
                hist[3]=alt
            probs=np.vstack((pr*hist[0],(1-pr)*hist[1],(1-w)*hist[2],w*hist[3]))
            central=[]
            for setting in range(2):
                p=probs[2*setting:2*setting+2,:]
                assert abs(p.sum()-1)<1.e-10
                # Sampling all signed outcomes, retaining both branches.
                draws=RNG.multinomial(N,p.ravel()/p.sum()).reshape(p.shape)
                assert draws.sum()==N
                central.append(int(draws.sum(axis=0)@h))
                for branch in (0,1):
                    for left,right,n in zip(edge[:-1],edge[1:],draws[branch]):
                        counts.append(dict(pair=j,model=model,setting=setting,branch=branch,
                            left=left,right=right,count=n))
            predicted=(probs[2:].sum(axis=0)-probs[:2].sum(axis=0))@h
            diff=(central[1]-central[0])/N
            bound=2*BIAS+math.sqrt(math.log(200)/N)
            margin=predicted-4*BIAS
            sufficient=math.ceil(((math.sqrt(math.log(200))+math.sqrt(math.log(20)))/margin)**2) if margin>0 else ''
            rows.append(dict(pair=j,model=model,per_setting=N,direct=central[0],rotated=central[1],
                 invalid=0,observed=diff,expected=predicted,limit=bound,above=int(diff>bound),
                 sufficient=sufficient))
    save('intersect-data',counts)
    save('intersect-test',rows)


if __name__=='__main__':
    bounds()
    certificate()
    controls()
