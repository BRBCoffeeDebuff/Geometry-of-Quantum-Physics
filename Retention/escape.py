"""A random binary measurement of escape and two local flags. No event selection."""
from itertools import product
from math import exp, log, sqrt, pi
from collections import defaultdict

import numpy as np
from scipy.stats import binom
from common import save

SEED,N=3104001,65536
S,D,ETA=.62667914-.005,.005,.90
U=2/ETA
COST=.120
DARK=.001
HIT=.995


def branches(tag):
    p=.73 if tag=="held-split" else .5
    a=.94 if tag.startswith("held-") else 1.
    rare=.0001 if tag=="bright" else 0.
    for power,prob in ((0,.05),(1,.95-rare),(10**6,rare)):
        if prob==0:
            continue
        for j in (0,1):
            w=prob*(p if j==0 else 1-p)
            local=np.eye(2)[j]
            # Each division is an energy-basis branch of an isometry.
            loss=[(.99,0.),(.01,1.)]
            if tag=="tiny":
                loss=[(.99,.015),(.01,1.)]
            if tag in ("fixed","missing","all-leak","powered","predictable"):
                loss=[(1.,1.)]
            if tag in ("crossed","halves","balanced-edge","above-edge","held-low","held-high"):
                fraction={"balanced-edge":.08,"above-edge":.08002,
                          "held-low":.087,"held-high":.113}.get(tag,0.)
                loss=[(1.,fraction)]
            if power!=1:
                loss=[(1.,1.)]
            for chance,fraction in loss:
                energy=power*a
                spill=energy*fraction
                paid=(energy-spill)*local
                if tag=="crossed":
                    paid=paid[::-1]
                if tag=="halves":
                    paid=np.full(2,(energy-spill)/2)
                extra=energy if tag=="powered" else 0.
                paid=paid+extra*local
                hidden=spill if tag in ("missing","powered") else 0.
                out=np.array([0.,spill-hidden])
                if tag in ("balanced-edge","above-edge","held-low","held-high"):
                    out[:]=spill/2
                assert abs(energy+extra-paid.sum()-out.sum()-hidden)<1e-9
                eff=np.where((power>0)&(local==1),HIT,.055 if tag=="dark" else DARK)
                yield w*chance, power, a, paid, out, eff, hidden,extra


def full(tag):
    acc=defaultdict(float)
    law=defaultdict(float)
    for wt,power,a,paid,out,eff,hidden,extra in branches(tag):
        acc["pad_mean"]+=wt*paid.sum()
        acc["hidden_mean"]+=wt*hidden
        acc["work_mean"]+=wt*extra
        acc["escape_mean"]+=wt*out.sum()
        for f,g in product(range(2),repeat=2):
            flags=np.array([f,g])
            one=f+g==1
            prob=wt*np.prod(np.where(flags,eff,1-eff))
            acc[("none","A","B","both")[f+2*g]]+=prob
            if power==1 and one:
                acc["target"]+=prob*float(flags@paid>=.9*a)
                acc["exact"]+=prob*float(abs(flags@paid-a)<1e-10)
            for port in range(2):
                ww=prob*(float(port==0) if tag=="fixed" else .5)
                reading=out[port] if tag!="predictable" else 0.
                h=.95 if reading>.04 else .001
                for alarm in range(2):
                    mass=ww*(h if alarm else 1-h)
                    cost=U*alarm if one else 1.
                    acc["cost"]+=mass*cost
                    acc["alarm"]+=mass*alarm
                    law[(f,g,port,alarm)]+=mass
    assert abs(sum(law.values())-1)<1e-9
    return dict(case=tag,**acc),law


def enumeration():
    rows=[]
    controls=("nominal","tiny","all-leak","fixed","missing","predictable","crossed","halves",
              "powered","dark","balanced-edge","above-edge","held-split","held-low","held-high","bright")
    for tag in controls:
        r,law=full(tag)
        if tag=="nominal":
            ref=law
        tv=.5*sum(abs(law[k]-ref[k]) for k in ref)
        r["tv"]=tv
        if tag=="tiny":
            assert r["exact"]==0 and tv<1e-12
        if tag not in ("fixed","missing","predictable","crossed","powered","halves","dark"):
            p=.9499 if tag=="bright" else .95
            assert r["target"]>=(1-D)*p-r["cost"]-1e-9
        rows.append(r)
    save("escape-data",rows)
    save("escape-law",[dict(A=i,B=j,watched=t,alarm=h,normal=ref[i,j,t,h],
                      tiny=full("tiny")[1][i,j,t,h]) for i,j,t,h in sorted(ref)])
    return rows[0]["cost"]


def envelope():
    # Continuous fractions use an independent energy mesh. Test the pointwise inequality.
    rows=[]
    for n in (500,5000,20000):
        for a in (.8,.94,1.,1.25):
            esc=a*np.arange(n+1)/n
            frac=np.linspace(0,1,37)
            x=esc[:,None]*frac
            y=esc[:,None]*(1-frac)
            avg=.5*ETA*((x>.04).astype(int)+(y>.04).astype(int))
            bad=esc>.1*a+1e-12
            assert avg[bad].min()>=ETA/2-1e-9
            rows.append(dict(mesh=n,scale=a,minimum=avg[bad].min(),
                             max_unseen=esc[avg.min(axis=1)==0][-1]))
    save("escape-mesh",rows)


def quantum():
    rng=np.random.default_rng(SEED+1)
    rows=[]
    # Two equal-frequency escape modes with n quanta and unit total
    # energy, allowing an arbitrary coherent splitter and degeneracies.
    for n in (1,2,7,18):
        for phi in (0.,.7,pi/2,pi,1.13):
            k=np.arange(n+1)
            # Construct a balanced transformation on the n-particle subspace.
            from scipy.linalg import expm
            plus=np.diag(np.sqrt((k[1:])*(n+1-k[1:])),k=-1)
            V=expm((pi/4)*(plus-plus.T))@np.diag(np.exp(1j*phi*k))
            # A pi relative phase before the splitter exchanges output energies.
            flip=np.diag((-1.)**k)
            assert np.max(abs(V.conj().T@V-np.eye(n+1)))<1e-9
            for e in (.04,.08,.0801,.20,1.):
                a=np.diag((k*e/n>.04+1e-12)*ETA)
                b=np.diag(((n-k)*e/n>.04+1e-12)*ETA)
                A=V.conj().T@a@V
                B=V.conj().T@b@V
                err=np.max(abs(flip@A@flip-B))
                spec=np.linalg.eigvalsh((A+B)/2)
                assert err<1e-9 and spec[0]>=ETA/2*int(e>.08)-1e-9
                v=rng.normal(size=n+1)+1j*rng.normal(size=n+1)
                v/=np.linalg.norm(v)
                assert abs((v.conj()@(A+B)@v).real-((V@v).conj()@(a+b)@(V@v)).real)<1e-9
                rows.append(dict(n=n,phase=phi,energy=e,flip_error=err,minimum=spec[0],maximum=spec[-1]))
    save("escape-operators",rows)


def trial(n,tag,rng):
    v=rng.random(n)<.95
    a=.94 if tag.startswith("held") else 1.
    here=rng.random(n)<(.73 if tag=="held-split" else .5)
    A=rng.random(n)<np.where(v&here,HIT,DARK)
    B=rng.random(n)<np.where(v&~here,HIT,DARK)
    loss=rng.random(n)<.01
    side=rng.integers(0,2,n)
    amount=v*a*np.where(loss,1.,.015 if tag=="tiny" else 0.)*side
    if tag=="held-high":
        amount=v*a*.113/2
    alarm=rng.random(n)<np.where(amount>.04,.95,.001)
    score=np.where(A!=B,U*alarm,1.)
    return dict(none=np.sum(~A&~B),A=np.sum(A&~B),B=np.sum(~A&B),both=np.sum(A&B),
                alarm=alarm.sum(),total=score.sum(),mean=score.mean())


def design(mu):
    rows=[]
    for j,n,k,p,q in (("vacuum",16384,42,.0048,.0012),
                      ("miss",8192,640,.098,.052)):
        rows.append(dict(test=j,n=n,cut=k,boundary=p,forecast=q,size=binom.cdf(k,n,p),
                         miss=binom.sf(k,n,q)))
    cut=.100
    size=exp(-2*N*((COST-.003-cut)/U)**2)
    miss=exp(-2*N*((cut-.003-mu)/U)**2)
    assert size<.001 and miss<.05 and S*(1-D)-COST>.48
    rows.append(dict(test="receiver",n=N,cut=cut,boundary=COST-.003,forecast=mu+.003,
                     size=size,miss=miss))
    save("escape-test",rows)
    rng=np.random.default_rng(SEED)
    rows=[]
    for n in (N,4*N):
        for tag in ("nominal","tiny","held-split","held-high"):
            result=trial(n,tag,rng)
            expected=full(tag)[0]["cost"]
            radius=U*sqrt(log(16/.01)/(2*n))
            assert abs(result["mean"]-expected)<radius
            rows.append(dict(n=n,case=tag,**result,expected=expected,radius=radius))
    save("escape-sample",rows)


if __name__=="__main__":
    design(enumeration())
    envelope()
    quantum()
