"""29I. Complete and diverted resonant transfers, reverse measurements and work."""
from itertools import product
from math import ceil, exp, log, pi, sqrt
import numpy as np
from scipy.linalg import expm
from scipy.stats import unitary_group
from common import save
from null_cost import gate

SEED = 2912091
TOL = 1.e-9
BETA = {"base":(1.,1.,1.),"A":(1.,3.,1.),"B":(1.,1.,3.),"both":(1.,3.,3.)}
STATES = np.array(list(product(range(3),range(4),range(4))))
SOURCE = STATES[:,0]
E = np.c_[(SOURCE>0).astype(float),np.array([0.,.25,.75,1.])[STATES[:,1:]]]
# Positive labels debit the source. Determine the port solely from source endpoint tags.
TAG = (SOURCE[:,None]!=0)*(SOURCE[None,:]==0)*SOURCE[:,None]
TAG = TAG-TAG.T
PAY = np.array([[0,0,0],[-1,1,0],[-1,0,1],[1,0,-1],[1,-1,0]])
PRED = PAY[TAG]
DELTA = E[None,:,:]-E[:,None,:]


def distribution(e,beta):
    p = np.exp(-e@beta)
    return p/p.sum()


def block(split,angle):
    h = np.zeros((48,48),complex)
    pairs = [(16,9),(32,6)] if split else [(16,12),(32,3)]
    for k,(i,j) in enumerate(pairs):
        assert E[i].sum()==E[j].sum()
        h[i,j] = angle*np.exp(1j*(.6+k))
        h[j,i] = h[i,j].conjugate()
    return expm(-1j*h),expm(-1j*h.conjugate())


def test(E0,Q,A,beta,U,R):
    p = distribution(E0,beta)
    # Row i = initial eigenstate. Column j = final eigenstate.
    F = p[:,None]*abs(U.T)**2
    B = p[:,None]*abs(R.T)**2
    sig,trial = Q@beta,A@beta
    z = sig-trial
    assert abs(F.sum()-1)<TOL and abs(B.sum()-1)<TOL
    assert abs(F*np.exp(-sig)-B.T).max()<TOL
    terms = np.array([-p@(E0@beta),F.sum(axis=0)@(E0@beta),
                      -np.sum(F*trial),np.sum(B*np.expm1(-trial))])
    err = np.sum(F*(np.expm1(-z)+z))
    assert abs(terms.sum()-err)<TOL and err>=-TOL
    return F,B,terms,err


def records():
    rows, samples = [],[]
    for scheme in ("whole","quarter","changes"):
        for label,beta in BETA.items():
            split = scheme=="quarter" or (scheme=="changes" and label in ("base","both"))
            for angle in (0.,pi/6,pi/4,pi/2):
                U,R = block(split,angle)
                F,B,terms,err = test(E,DELTA,PRED,beta,U,R)
                q = np.sum(F[:,:,None]*DELTA,axis=(0,1))
                rates = np.array([F[TAG==i].sum() for i in (0,1,2,-1,-2)])
                # Independent Gibbs weights and sine formula.
                s = .25 if split else 0.
                energies = np.array([[1,0,0],[1,0,0],[0,1-s,s],[0,s,1-s]])
                norm = ((1+2*exp(-beta[0]))*
                        np.prod([sum(np.exp(-b*np.array([0.,.25,.75,1.]))) for b in beta[1:]]))
                theory = np.sin(angle)**2*np.exp(-energies@beta)/norm
                assert max(abs(theory-rates[1:]))<TOL
                discrepancy = np.abs(DELTA-PRED)
                diverted = F[(discrepancy[:,:,1]>.24)|(discrepancy[:,:,2]>.24)].sum()
                rows.append(dict(model=scheme,row=label,angle=angle,none=rates[0],
                                 plusA=rates[1],plusB=rates[2],minusA=rates[3],minusB=rates[4],
                                 dS=q[0],dA=q[1],dB=q[2],gap=err,wrong=diverted,
                                 initial=-terms[0],final=terms[1],forward=-terms[2],reverse=terms[3]))
                if angle==pi/2 and label=="A" and scheme!="changes":
                    samples.append((scheme,F,B,terms))
                if label in ("base","both") or scheme!="quarter":
                    assert err<TOL
    for label in ("base","both"):
        for angle in (0.,pi/6,pi/4,pi/2):
            left,right = [r for r in rows if r["row"]==label and r["angle"]==angle][:2]
            for k in ("none","plusA","plusB","minusA","minusB","dS","dA","dB"):
                assert abs(left[k]-right[k])<TOL
    for r in rows:
        beta = BETA[r["row"]]
        if r["row"] in ("A","B"):
            i = 1 if r["row"]=="A" else 2
            f = distribution(E,beta)/distribution(E,BETA["base"])
            k = f.min()
            # Here the base score is exactly zero, so net work vanishes.
            r["generic_half"] = r["gap"]*exp(2)/(2*log(np.cosh(.5)))
            r["conserving_half"] = r["gap"]/(k*np.exp(-1.))
            r["conserving_quarter"] = r["gap"]/(k*(np.exp(-.5)-.5))
        else:
            r["generic_half"] = r["conserving_half"] = r["conserving_quarter"] = ""
    save("exchange-data",rows)
    return rows,samples


def controls():
    rows = []
    # Actual vector (-2, 1.25, .25) differs from reported (-1, 1, 0)
    # by a direction invisible under both single-receiver changes.
    E0 = np.array(list(product([0.,2.],[0.,1.25],[0.,.25])))
    U = np.eye(8)
    U[[4,3]] = U[[3,4]]
    tag = np.zeros((8,8,3))
    tag[4,3] = [-1,1,0]
    tag[3,4] = -tag[4,3]
    Q = E0[None,:,:]-E0[:,None,:]
    for label,beta in BETA.items():
        F,B,terms,g = test(E0,Q,tag,beta,U,U.T)
        assert (g<TOL)==(label in ("A","B"))
        rows.append(dict(control="hidden_work",row=label,true_gap=g,recorded=g,
                         net_work=np.sum(F*Q.sum(axis=2))))
    # Falsify reverse-report pairing by changing only the reversing instrument.
    U,R = block(True,pi/2)
    beta = BETA["A"]
    F,B,terms,g = test(E,DELTA,PRED,beta,U,R)
    # Reassign some zero reports to positive A. This decreases reverse weight.
    frac = g/(B[TAG==0].sum()*(1-exp(-2)))
    assert 0<frac<1
    fail = terms.sum()+frac*B[TAG==0].sum()*np.expm1(-2.)
    assert abs(fail)<TOL
    rows.append(dict(control="changed_reverse_fraction_"+str(round(frac,9)),
                     row="A",true_gap=g,recorded=fail,net_work=0.))
    save("exchange-controls",rows)


def hidden():
    # A genuine thermal mode omitted from the apparatus balance.
    energies = np.array(list(product([0.,1.],repeat=4)))
    swap = np.arange(16).reshape((2,)*4).swapaxes(0,3).ravel()
    q = energies[swap]-energies
    assert not q.sum(axis=1).any()
    rows = []
    for label,beta in BETA.items():
        p = distribution(energies,(*beta,1))
        prob = p@np.abs(q[:,0])
        observed = p@q[:,:3]@beta
        assert abs(observed)<TOL and abs(prob-2*exp(1)/(1+exp(1))**2)<TOL
        rows.append(dict(row=label,observed_score=observed,wrong_source=prob,
                         changed_receiver=p@np.abs(q[:,1])))
    save("exchange-hidden",rows)


def random():
    rng = np.random.default_rng(SEED)
    rows = []
    for run in range(120):
        # Independent finite energy lists with a product preparation.
        levels = [np.sort(rng.random(2)) for _ in range(3)]
        e = np.array(list(product(*levels)))
        q = e[None,:,:]-e[:,None,:]
        a = rng.uniform(-1.,1.,q.shape)
        a = (a-a.transpose((1,0,2)))*.5
        U = unitary_group.rvs(8,random_state=rng)
        # Interpolate between exact reports and generic miscalibration.
        a = q+10**rng.uniform(-3,0)*(a-q)
        result = [test(e,q,a,beta,U,U.T) for beta in list(BETA.values())[:3]]
        for i in (1,2):
            diff = abs(q[:,:,i]-a[:,:,i])
            level = float(np.max(diff)*.6)
            event = result[0][0][diff>=level].sum()
            cap = (result[0][3]+exp(2*np.ptp(e[:,i]))*result[i][3])/(2*log(np.cosh(level)))
            assert event<=cap+TOL
            ratio = (distribution(e,list(BETA.values())[i])/distribution(e,BETA["base"])).min()
            w = np.logspace(-2,2,101)
            k = w*ratio
            def gap(u):
                return (1+k)*np.log1p(k*np.expm1(-u)/(1+k))+k*u
            small = np.minimum(gap(2*level),gap(-2*level))
            new = np.min((result[0][3]+w*result[i][3])/small)
            assert event<=new+TOL
            rows.append(dict(run=run,port=i,threshold=level,actual=event,bound=cap,
                             reweighted=new))
    save("exchange-random",rows)


def budget(rows,samples):
    # Four independent averages. Precision refers to errors on the sum.
    a,b = [r for r in rows if r["angle"]==pi/2 and r["row"]=="A"][:2]
    gap = b["gap"]
    widths = np.array([5.,5.,4.,exp(2)-exp(-2)])
    factor = ((sqrt(log(100))+sqrt(log(20)))/(gap-.002))**2/2
    counts = np.ceil(widths*widths.sum()*factor).astype(int)
    W = np.sum(widths**2/counts)
    cut = .001+sqrt(W*log(100)/2)
    miss = exp(-2*(gap-.001-cut)**2/W)
    assert miss<=.05
    save("exchange-cost",[dict(n_initial=counts[0],n_final=counts[1],n_forward=counts[2],
                               n_reverse=counts[3],total=counts.sum(),cutoff=cut,
                               true_gap=gap,miss_bound=miss)])
    single = gate("minusB",a["minusB"]-.001,b["minusB"]+.001,.01,.95,.001)
    save("exchange-label",[single])
    print("Cost",counts,sum(counts),cut,gap,single)
    rng = np.random.default_rng(SEED+1)
    out = []
    for name,F,B,t in samples:
        e = E@BETA["A"]
        a = PRED@BETA["A"]
        empirical = []
        v = 0.
        for n,p,w in zip(counts,(F.sum(axis=1),F.sum(axis=0),F.ravel(),B.ravel()),
                         (-e,e,-a.ravel(),np.expm1(-a).ravel())):
            hist = rng.multinomial(n,p/p.sum())
            empirical.append(hist@w/n)
            v += (p@(w*w)-(p@w)**2)/n
        assert abs(sum(empirical)-sum(t))<6*sqrt(v)
        out.append(dict(model=name,observed=sum(empirical),mean=sum(t),se=sqrt(v),
                        initial=-empirical[0],final=empirical[1],forward=-empirical[2],
                        reverse=empirical[3],rejected=int(sum(empirical)>cut)))
    save("exchange-trials",out)


if __name__=="__main__":
    data,streams = records()
    controls()
    hidden()
    random()
    budget(data,streams)
