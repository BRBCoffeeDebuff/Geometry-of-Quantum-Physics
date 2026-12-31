"""Direct fermion determinants versus a current oscillator basis on a filled ladder."""
from collections import Counter, defaultdict
from math import exp, factorial, log1p, prod, sqrt
import numpy as np
from common import save
from leviton import trajectory


def partitions(n, minimum=1):
    if n == 0:
        yield ()
    for k in range(minimum,n+1):
        for rest in partitions(n-k,k):
            yield (k,)+rest


def hop(ket, k, number, signed=True):
    out=defaultdict(float)
    for state, coeff in ket.items():
        for j in state:
            if j+k in state:
                continue
            sign=(-1)**sum(j < h < j+k for h in state) if signed else 1
            final=tuple(sorted([h for h in state if h!=j]+[j+k]))
            out[final]+=coeff*sign/sqrt(number*k)
    return {state:a for state,a in out.items() if abs(a)>1e-14}


def basis(n, signed=True):
    levels=[{():{tuple(range(-n,1)):1.}}]
    for g in range(1,n+1):
        row={}
        for part in partitions(g):
            k=part[-1]
            row[part]=hop(levels[g-k][part[:-1]], k,part.count(k),signed)
        levels.append(row)
    return levels


def projection(r, drive, depth, grade, samples=2048):
    _,s=trajectory(r,0,drive,samples)
    j=np.arange(-depth,grade+1)
    incoming=np.arange(-depth-180,0)
    delta=j[:,None]-incoming
    u=np.where(abs(delta)<samples//2,s[delta % samples],0.)
    q=u @ u.conj().T
    norm=np.sqrt(np.linalg.det(q[:depth+1,:depth+1]).real)
    def overlap(state):
        # Minor between this determinant and the reference occupation, with deep spectators.
        idx=list(range(depth-grade))+[h+depth for h in state]
        return np.linalg.det(q[idx,:depth+1])/norm
    return overlap


def compare(r,drive,depth,levels,samples=2048):
    n=len(levels)-1
    overlap=projection(r,drive,depth,n,samples)
    sign=1 if drive=="A" else -1
    rows=[]
    for g,states in enumerate(levels):
        keys=sorted({h for x in states.values() for h in x})
        mat=np.array([[v.get(key,0.) for key in keys] for v in states.values()])
        vec=np.array([overlap(h) for h in keys])
        amplitudes=mat @ vec
        expected=[sqrt(1-r*r)*r**g*sign**len(part) /
                  sqrt(prod(m**a*factorial(a) for m,a in Counter(part).items())) for part in states]
        num=np.array([len(part) for part in states])
        p=abs(amplitudes)**2
        rows.append(dict(r=r,drive=drive,grade=g,partitions=len(keys),depth=depth,samples=samples,
                         orthogonality=np.max(abs(mat@mat.T-np.eye(len(states)))),
                         amp_error=max(abs(amplitudes-expected)),prob=p.sum(),
                         one=p[num==1].sum(),many=p[num>=2].sum(),
                         hole=sum(abs(a)**2 for a,h in zip(vec,keys) if min(set(range(-n,0))-set(h),default=0)<0)))
    return rows


def summary(r):
    u=r*r
    mu=-log1p(-u)
    return dict(r=r,mean=mu,vacuum=exp(-mu),one=mu*exp(-mu),many=1-(1+mu)*exp(-mu),
                charge_energy=.5,neutral_energy=u/(1-u),overlap=exp(-2*mu),
                hole_A=0.,hole_B=u*u)


def main():
    grade=10
    levels=basis(grade)
    rows=[]
    checks=[]
    for r in (.6,0.,.3,.45,.8):
        for drive in ("A","B"):
            tmp=compare(r,drive,64,levels)
            rows+=tmp
            u=r*r
            tail=u**(grade+1)
            prob=sum(x["prob"] for x in tmp)
            energy=sum(x["grade"]*x["prob"] for x in tmp)
            target=summary(r)
            excess=energy+tail*(grade+1+target["neutral_energy"])-target["neutral_energy"]
            diff=sum(x["hole"] for x in tmp)+(tail if drive=="B" else 0)-target["hole_"+drive]
            checks.append(dict(r=r,drive=drive,prob=prob,tail=tail,energy=energy,energy_error=excess,
                               hole_error=diff,prob_error=prob+tail-1))
            assert max(abs(prob+tail-1),abs(diff),abs(excess))<1e-9
    assert max(max(x["amp_error"],x["orthogonality"]) for x in rows)<1e-9
    save("ripples-level",rows)
    save("ripples-tail",checks)
    steps=[]
    for signed,d,s in [(True,10,128),(True,10,2048),(True,20,2048),(True,40,2048),
                       (True,64,2048),(False,64,2048)]:
        x=compare(.8,"B",d,levels if signed else basis(grade,False),s)
        steps.append(dict(signed=signed,depth=d,samples=s,
                     gram=max(a["orthogonality"] for a in x),error=max(a["amp_error"] for a in x)))
    assert steps[-1]["gram"]>.1
    save("ripples-step",steps)
    save("ripples-data",[summary(float(r)) for r in np.linspace(0,.99,199)])
    n=256
    mean=sum(.6**(2*k)/k for k in range(1,9))
    detected=.8*mean+.002
    p0=exp(-detected)
    p1=detected*p0
    pnull=.2*exp(-.002)
    counts=np.random.default_rng(3216000).poisson(detected,n)
    save("ripples-test",[dict(n=n,band_mean=mean,observed_mean=detected,p0=p0,p1=p1,p2plus=1-p0-p1,
                              quiet=int(sum(counts==0)),one=int(sum(counts==1)),many=int(sum(counts>=2)),
                              p0_fixed=pnull,false_alarm=exp(-2*n*(.4-.03-pnull)**2),
                              miss=exp(-2*n*(p0-.03-.4)**2))])


if __name__=="__main__":
    main()
