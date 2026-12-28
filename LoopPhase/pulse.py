"""29H. Compare two calibration histograms with an unobserved level/report joint law."""
from math import exp, sqrt, factorial
import numpy as np
from scipy.linalg import expm
from scipy.optimize import linprog
from scipy.stats import poisson, unitary_group, binom
from common import save
from null_cost import gate

H,L,C = 2.25,1.5,1.
TOL = 1.e-9
SEED = 291208
R = L/H


def solution(h=H,l=L,c=C,k=None):
    """Limit k=None or promise 0..k for both labels and readings."""
    def tail(x):
        return (1-x**k)/(1-x) if k is not None and x!=1 else (k if k is not None else 1/(1-x))
    if k is None and l<=c:
        return 0.,None
    u = exp(h-c)*(l+c)/(h-l)*tail(c/h)
    v = exp(l-c)*(h+c)/(h-l)*tail(c/l)
    return 1/(u+v),u/(u+v)


G,WEIGHT = solution()
BASE = WEIGHT*exp(C-H)+(1-WEIGHT)*(1-exp(C-L))


def lp(k,h,l,c):
    # Variables are the two weighted loss schedules, setting probability
    # and minimum margin. No adjacency property is assumed here.
    d = k+1
    z = np.eye(2*d+2)
    A,B,W,M = z[:d],z[d:2*d],z[-2],z[-1]
    mat = []
    rhs = []
    for n in range(d):
        mat.extend([A[n]-W,B[n]+W])
        rhs.extend([0.,1.])
        for y in range(d):
            if n==y:
                continue
            a = exp(c-h)*(h/c)**n
            b = exp(c-l)*(l/c)**n
            mat.append((M+a*(A[n]-A[y])+b*(B[n]-B[y]))/max(a,b,1.))
            rhs.append(0.)
    res = linprog(-M,A_ub=mat,b_ub=rhs,bounds=(0.,1.),method="highs",
                  options={"primal_feasibility_tolerance":1.e-10,
                           "dual_feasibility_tolerance":1.e-10})
    if not res.success:
        return "",res.message.split(".")[0]
    return -res.fun,"solved"


def optimize():
    rows = []
    for h,l,c in [(H,L,C),(3.,1.8,1.2),(1.6,1.,1.),(1.2,.8,1.),(.9,.7,1.)]:
        for k in (1,2,4,6,8,10,12,16,20,24):
            m,flag = lp(k,h,l,c)
            best,p = solution(h,l,c,k)
            err = abs(best-m) if m!="" else ""
            if k<=8:
                assert err!="" and err<TOL
            if err!="" and err>=TOL:
                flag = "tolerance failure"
            rows.append(dict(H=h,L=l,C=c,last=k,margin_lp=m,formula=best,error=err,
                             pi=p,infinite=solution(h,l,c)[0],status=flag))
    print("LP exceptions",[(r["H"],r["last"],r["error"]) for r in rows if r["status"]!="solved"])
    save("pulse-lp",rows)


def losses(y):
    blank = ~np.isfinite(y)
    h = (C/H)**y
    l = 1-(C/L)**y
    return np.where(blank,1.,h),np.where(blank,1.,l)


def alarm(y,wh,wl):
    u,v = losses(y)
    return WEIGHT*(wh@u)+(1-WEIGHT)*(wl@v)


def analog(y,wh,wl):
    return exp(H-C)*(wh@(R**(2*y)))-2*exp(L-C)*(wl@(R**y))+1.


def joint(name,Y,P):
    # P[i,j] is a probability conditional on level i, with arbitrary output Y[j].
    n = np.arange(len(P))
    high,low,target = [poisson.pmf(n,mu)@P for mu in (H,L,C)]
    assert max(abs(q.sum()-1.) for q in (high,low,target))<TOL
    diff = Y[None,:]-n[:,None]
    prob = poisson.pmf(n,C)[:,None]*P
    wrong = float(np.sum(prob*(abs(diff)>=.5)))
    truth = float(np.sum(prob*(1-R**diff)**2))
    score = analog(Y,high,low)
    assert abs(truth-score)<TOL
    assert wrong*(1-sqrt(R))**2<=score+TOL
    integer = bool(np.all(np.logical_or(~np.isfinite(Y),Y==np.floor(Y))))
    value = alarm(Y,high,low) if integer else None
    if integer:
        assert value>=BASE+G*wrong-TOL
    return dict(model=name,wrong=wrong,integer_score=value if integer else "",
                integer_limit=min(1.,max(0.,(value-BASE)/G)) if integer else "",
                analog=score,analog_joint=truth,
                analog_limit=min(1.,max(0.,score/(1-sqrt(R))**2)),
                target_zero=target[Y==0.].sum())


def cases():
    n = np.arange(48)
    I = np.eye(len(n))
    rows = []
    for label,Y,P in [
        ("honest",n,I),
        ("redraw",n,np.tile(poisson.pmf(n,C),(len(n),1))),
        ("double_or_zero",n*2,.5*I+.5*I[0]),
        ("saturate",np.minimum(n,3),I),
        ("one_higher_10pct",np.r_[n,len(n)],.9*np.pad(I,((0,0),(0,1)))+.1*np.pad(I,((0,0),(1,0)))),
        ("blank_2pct",np.r_[n,np.inf],np.c_[.98*I,np.full(len(n),.02)]),
        ("quarter_excess",n+.25,I),
        ("half_excess",n+.5,I)]:
        rows.append(joint(label,Y,P))
    # Same Bernoulli score as 10% upward errors, with fewer than 1% errors.
    ratio = 6*((H/C)**3-1)-13*((L/C)**3-1)
    Q = I.copy()
    f = .10/(ratio*poisson.pmf(3,C))
    Q[3] = (1-f)*I[3]+f*I[0]
    rows.append(joint("three_to_zero",n,Q))
    assert rows[-1]["wrong"]<.01
    assert abs(rows[-1]["integer_score"]-rows[4]["integer_score"])<TOL
    # Broken brightness flag. On each preparation draw from its own prior.
    hi,lo,ta = [poisson.pmf(n,x) for x in (H,L,C)]
    rows.append(dict(model="leaked_setting",wrong=1-ta@ta,
                     integer_score=alarm(n,hi,lo),integer_limit=0.,analog=analog(n,hi,lo),
                     analog_joint=sum(ta[i]*(ta@(1-R**(n-i))**2) for i in n),
                     analog_limit=0.,target_zero=ta[0]))
    assert abs(rows[-1]["integer_score"]-BASE)<TOL
    save("pulse-data",rows)


def prepare(d,mu,count):
    # A displaced truncated oscillator. Integrate phase at equally spaced points.
    lower = np.diag(np.sqrt(np.arange(1,d)),1)
    v = expm(np.sqrt(mu)*(lower.T-lower))[:,0]
    grid = np.arange(count)*2*np.pi/count
    states = v[:,None]*np.exp(1j*np.outer(np.arange(d),grid))
    return states@states.conj().T/count


def fock():
    rows = []
    rng = np.random.default_rng(SEED)
    for d in (5,8,12,20,32,48):
        n = np.arange(d)
        for m in (1,4,8,16,32,64):
            rh,rl = [prepare(d,mu,m) for mu in (H,L)]
            ideal = max(np.max(abs(r.diagonal()-poisson.pmf(n,mu))) for r,mu in ((rh,H),(rl,L)))
            for label in ("identity","mix","random"):
                U = np.eye(d,dtype=complex)
                if label=="mix" and m<d:
                    U[np.ix_([0,m],[0,m])] = np.array([[1,-1],[1,1]])/sqrt(2.)
                if label=="random":
                    U = unitary_group.rvs(d,random_state=rng)
                hi,lo = [(U@r@U.conj().T).diagonal().real for r in (rh,rl)]
                shot = alarm(n,hi,lo)
                matrix = (abs(U)**2).T
                forecast = alarm(n,poisson.pmf(n,H)@matrix,poisson.pmf(n,L)@matrix)
                target = poisson.pmf(n,C)@(1-matrix.diagonal())
                err = abs(shot-forecast)
                if m>=d and d>=32:
                    assert err<TOL and ideal<TOL
                if d==48:
                    tail = poisson.sf(m-1,H)
                    assert err<=sqrt(tail)+tail+TOL
                rows.append(dict(cut=d,phases=m,control=label,score=shot,
                                 dephased=forecast,comparator_error=err,level_error=ideal,
                                 target_mismatch=target,excess=shot-BASE-G*target))
    print("Smallest inequality residual",(min(rows,key=lambda v:v["excess"])))
    save("pulse-fock",rows)


def coherence():
    rows = []
    d = 48
    n = np.arange(d)
    for m in (1,2,3,4,6,8,10,12,14,16):
        # Reflection fixing every calibration ray on the phase grid.
        v = np.zeros(d)
        v[[0,m,2*m]] = [(H*L)**(m/2),-sqrt(factorial(m))*(H**(m/2)+L**(m/2)),
                          sqrt(factorial(2*m))]
        v /= np.linalg.norm(v)
        U = np.eye(d)-2*np.outer(v,v)
        P = (U**2).T
        probs = []
        delta = []
        for mu in (H,L):
            r = prepare(d,mu,m)
            measured = (U@r@U.T).diagonal().real
            probs.append(measured)
            delta.append(np.max(abs(measured-poisson.pmf(n,mu))))
        wrong = poisson.pmf(n,C)@(1-P.diagonal())
        s = alarm(n,*probs)
        ref = alarm(n,poisson.pmf(n,H)@P,poisson.pmf(n,L)@P)
        assert max(delta)<TOL and ref>=BASE+G*wrong-TOL
        if m==1:
            assert s<BASE+G*wrong-.001
        tail = poisson.sf(m-1,H)
        rows.append(dict(phases=m,nominal_score=s,ideal_score=BASE,
                         max_histogram_error=max(delta),target_dephased_wrong=wrong,
                         score_after_dephasing=ref,uniform_score_error_cap=min(1.,sqrt(tail)+tail)))
    save("pulse-coherence",rows)


def stats():
    rows = []
    for b in (0.,.0002,.005):
        null,alt = BASE+b, BASE+.10*G-b
        if null<alt:
            rec = gate("integer",null,alt,.01,.95,b)
        else:
            rec = dict(test="integer",bias=b,unsafe=null,design=alt,sense="at_least",
                       launches="",cutoff="",size="",power="",status="overlap")
        rows.append(rec)
    print(BASE,G,WEIGHT,rows[1])
    save("pulse-cost",rows)
    rng = np.random.default_rng(SEED+1)
    events = []
    count = rows[1]["launches"]
    for label in ("honest","upward","redraw","leaked_setting"):
        high = rng.random(count)<WEIGHT
        mu = np.where(high,H,L)
        n = rng.poisson(mu)
        if label=="honest":
            y = n
        elif label=="upward":
            y = n+(rng.random(count)<.1)
        else:
            y = rng.poisson(mu if label=="leaked_setting" else C,size=count)
        u,v = losses(y)
        loss = np.where(high,u,v)
        hits = int(np.sum(rng.random(count)<loss))
        expected = BASE if label in ("honest","leaked_setting") else (
            BASE+.10*G if label=="upward" else WEIGHT*exp(C*(C/H-1))+(1-WEIGHT)*(1-exp(C*(C/L-1))))
        se = sqrt(expected*(1-expected)/count)
        assert abs(hits/count-expected)<6*se
        events.append(dict(model=label,n=count,hits=hits,observed=hits/count,expected=expected,
                           se=se,raw_loss=loss.mean(),rejected=int(hits>=rows[1]["cutoff"])))
    save("pulse-trials",events)


if __name__=="__main__":
    optimize()
    cases()
    fock()
    coherence()
    stats()
