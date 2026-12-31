"""Can one translated classical state and an arbitrary stationary meter repeat a one?"""
import math
import numpy as np
from scipy.integrate import quad
from scipy.special import eval_genlaguerre, gammaln, i0e
from scipy.stats import norm, beta, binom, poisson
from scipy.linalg import expm
from join import save

RNG=np.random.default_rng(271100)
N0=100000
N=20000
ETA=.98
TRANS=.95
U=.09
W=.16
ALPHA=.01/34
STEP=.1
RSS=.06
BOUND=.45
RAD=2.
CUTOFF=3.
MESH=norm.pdf(1.)*4/U*STEP**2/8
TAIL=math.exp(-(CUTOFF-RAD)**2/(W-U))
DELTA=math.sqrt(math.log(1/ALPHA)/(2*N))
ZLIMIT=(.9996,.925)


def normal(n,v):
    return np.sqrt(v/2)*(RNG.normal(size=n)+1j*RNG.normal(size=n))


def shift(n,r):
    return r*np.exp(2j*np.pi*RNG.random(n))


def observed_calibration(r,v):
    u=1+ETA*v
    return np.exp(-ETA*r*r/u)*ETA*(v/u+r*r/u**2)/u


def cp(k,n,upper):
    if upper:
        return 1. if k==n else beta.ppf(1-ALPHA,k+1,n-k)
    return 0. if k==0 else beta.ppf(ALPHA,k,n-k+1)


def normal_gate():
    results=[]
    for j,rad in enumerate([0.,.30]):
        # Sample detected photons by direct thinning.
        count=RNG.binomial(RNG.poisson(rad**2,N0),ETA)
        zero=np.count_nonzero(count==0)
        limit=cp(zero,N0,j==1)+(.0002 if j else -.0002)
        results.append(dict(radius=rad,n=N0,zero=zero,one=np.sum(count==1),
                       more=np.sum(count>1),expected=np.exp(-ETA*rad**2),observed=zero/N0,
                       limit=limit,which=('upper' if j else 'lower')))
    save('repeat-zero',results)
    ok=results[0]['limit']>=ZLIMIT[0] and results[1]['limit']<=ZLIMIT[1]
    print('Zero gate',results)
    return ok


def calibration():
    records=[]
    for rad in np.linspace(0.,CUTOFF,31):
        z=shift(N,rad)+normal(N,U)
        k=RNG.binomial(RNG.poisson(abs(z)**2),ETA)
        one=np.sum(k==1)
        records.append(dict(radius=rad,n=N,zero=np.sum(k==0),one=one,more=np.sum(k>1),
                      exact=observed_calibration(rad,U),rate=one/N,upper=one/N+DELTA+.002))
    save('repeat-grid',records)
    upper=max(rec['upper'] for rec in records)+MESH+TAIL
    print('Grid maximum including errors',upper, 'mesh', MESH, 'outside',TAIL)
    return upper


def repeat_one_prob():
    s=ETA*W
    return TRANS*ETA*(1+s*s)/(1+s)**3+(1-TRANS*ETA)*s/(1+s)**2


def checks():
    # Integrate angular averages with a Rice kernel. Include a highly irregular meter.
    def ringmass(r,v,lo,hi):
        def density(x):
            return 2*x/v*np.exp(-(x-r)**2/v)*i0e(2*x*r/v)
        return quad(density,lo,hi,epsabs=1e-12,epsrel=1e-12)[0]
    def comb(r,v):
        return sum(ringmass(r,v,lo,hi) for lo,hi in ((.11,.23),(.36,.74),(1.21,1.44),(1.97,2.02)))
    rows=[]
    for v in [0.,.017,.06]:
        fine=np.linspace(0.,3.,301)
        vals=np.array([comb(r,U+v) for r in fine])
        interp=np.interp(fine,fine[::10],vals[::10])
        err=np.max(abs(vals-interp))
        assert err<=MESH+1e-10
        for j in range(0,301):
            rows.append(dict(v=v,r=fine[j],truth=vals[j],linear=interp[j],error=abs(vals[j]-interp[j])))
    print('Irregular meter max interpolation error',max(x['error'] for x in rows))
    save('repeat-mesh',rows)
    # Compare an oscillator matrix calculation with the Gaussian average and the formula.
    out=[]
    for m in [8,16,32]:
        x,w=np.polynomial.laguerre.laggauss(m)
        dim=42
        a=np.diag(np.sqrt(np.arange(1.,dim)),1)
        true=[]
        for n in (0,1):
            true.append(sum(q*abs(expm(np.sqrt(ETA*W*t)*(a.T-a))[1,n])**2
                            for t,q in zip(x,w)))
        p=TRANS*ETA*true[1]+(1-TRANS*ETA)*true[0]
        out.append(dict(order=m,size=dim,from_zero=true[0],from_one=true[1],
                        mixture=p,formula=repeat_one_prob(),error=abs(p-repeat_one_prob())))
    assert out[-1]['error']<1e-8
    save("repeat-integral",out)
    # Direct radial integration of the one-count calibration at arbitrary radius.
    for r in (.11,.73,1.,1.29,2.99):
        f=lambda x:2*x/U*np.exp(-(x-r)**2/U)*i0e(2*x*r/U)*poisson.pmf(1,ETA*x*x)
        assert abs(quad(f,0,7,epsabs=1e-11)[0]-observed_calibration(r,U))<1e-8


def displaced_number(initial,x):
    # Sample the full displaced-number distribution, then apply detection loss.
    draw=RNG.random(len(initial))
    cdf=np.zeros_like(draw)
    ans=np.full(len(initial),-1)
    for m in range(56):
        j=np.minimum(m,initial)
        d=abs(m-initial)
        term=(np.exp(-x+d*np.log(x)+gammaln(j+1)-gammaln(j+d+1))
              *eval_genlaguerre(j,d,x)**2)
        cdf+=term
        ans[(ans<0)&(draw<cdf)]=m
    assert ans.min()>=0 and max(abs(cdf-1))<1e-9
    return ans


def test(qualified):
    files=[]
    cross=[]
    for model in ('number','classical','memory','escape'):
        first=RNG.poisson(1.,N)
        tag=first==1
        noise=normal(N,W)
        if model=='number':
            after=RNG.binomial(first,TRANS)
            out=RNG.binomial(displaced_number(after,abs(noise)**2), ETA)
        else:
            # Reprepare the most favorable radius for a Poisson meter, with random angle.
            best=np.sqrt((1-(ETA*W)**2)/ETA)
            radius=np.where(tag,8. if model=='escape' else best,0.)
            final=abs(shift(N,radius)+noise)
            out=RNG.poisson(ETA*final**2)
            if model=='memory':
                out[tag]=1
            if model=='escape':
                # The same fixed rule is also effectively invisible to all calibrations.
                out[final>6.]=1
        joint=int(np.sum(tag&(out==1)))
        p=tag.mean()
        obs=joint/N-BOUND*p
        lower=obs-DELTA-.002
        part=max(0.,lower/(1-BOUND))
        files.append(dict(model=model,launches=N,first_one=tag.sum(),joint=joint,
                   score=obs,lower=lower,required_tail=part,
                   violates=int(qualified and part>.01)))
        for a in range(4):
            for b in range(4):
                cross.append(dict(model=model,first=a,second=b,count=np.sum(
                              (np.minimum(first,3)==a)&(np.minimum(out,3)==b))))
        print(model, files[-1])
    save('repeat-joint',cross)
    save('repeat-test',files)


def power():
    vmax=2*.30**2/(norm.ppf(ZLIMIT[0])-norm.ppf(ZLIMIT[1]))**2
    assert vmax<RSS
    # Fixed sample size power bound under the nominal model only.
    def last(n):
        left,right=0,n
        while left<right:
            mid=(left+right+1)//2
            if cp(mid,n,True)+.0002<=ZLIMIT[1]:
                left=mid
            else:
                right=mid-1
        return left
    assert cp(N0,N0,False)-.0002>=ZLIMIT[0]
    okmax=last(N0)
    fail0=binom.sf(okmax,N0,math.exp(-ETA*.30**2))
    gridmax=observed_calibration(math.sqrt((1-(ETA*U)**2)/ETA),U)
    slack=BOUND-gridmax-DELTA-.002-MESH-TAIL
    score=(repeat_one_prob()-BOUND)/math.e
    jointgap=score-.55*.01-DELTA-.002
    assert slack>0 and jointgap>0
    failg=31*math.exp(-2*N*slack**2)
    failj=math.exp(-2*N*jointgap**2)
    print("v bound, power",vmax,1-fail0-failg-failj)
    save("repeat-design",[dict(max_v=vmax,binomial_cut=okmax,grid_peak=gridmax,mesh=MESH,
                           tail=TAIL,radius=DELTA,repeat_one=repeat_one_prob(),mean_score=score,
                           fail_zero=fail0,fail_grid=failg,fail_repeat=failj,
                           power=1-fail0-failg-failj)])


if __name__=='__main__':
    checks()
    initial=normal_gate()
    upper=calibration()
    test(initial and upper<=BOUND)
    power()
