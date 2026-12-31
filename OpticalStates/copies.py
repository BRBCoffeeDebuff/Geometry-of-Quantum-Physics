"""Search for forbidden patterns with a fixed number of independent copies."""
from itertools import combinations_with_replacement, product
from math import sqrt, exp, factorial, ceil, log
import numpy as np
from scipy.optimize import minimize
from scipy.sparse import csr_matrix
from common import save
from rays import extend, propagate

R = .5
SEED = 362901


def basis(d,L):
    return [tuple(np.bincount(i,minlength=d)) for k in range(L+1)
            for i in combinations_with_replacement(range(d),k)]


def operator(S,m,c):
    # Dense tensor products avoided. An occupation column mixes with at most 2**m columns.
    idx = {n:i for i,n in enumerate(S)}
    ii,jj,val = [],[],[]
    for i,n in enumerate(S):
        candidates = [((),1.)]
        for j in range(m):
            sub = n[2*j:2*j+2]
            opts = [(sub,1.)]
            if sub in ((1,0),(0,2)):
                opts = [(sub,1-c/2),((1,0) if sub==(0,2) else (0,2),-c/2)]
            candidates = [(v+w,a*b) for v,a in candidates for w,b in opts]
        for n2,t in candidates:
            if n2 in idx:
                ii.append(i)
                jj.append(idx[n2])
                val.append(t)
    return csr_matrix((val,(ii,jj)),shape=(len(S),len(S)))


class Circuit:
    def __init__(self,m,L,c):
        self.m,self.L,self.c = m,L,c
        self.d = d = 2*m
        self.S = S = basis(d,L)
        self.W = operator(S,m,c)
        self.Q = operator(S,m,1.)
        self.steps = []
        idx = {n:i for i,n in enumerate(S)}
        for k in range(L):
            count = sum(sum(n)<=k for n in S)
            size = sum(sum(n)<=k+1 for n in S)
            ix = np.array([[idx[tuple(x+int(j==h) for h,x in enumerate(n))]
                            for n in S[:count]] for j in range(d+1)])
            coeff = np.sqrt(np.column_stack([np.array(S[:count])+1,np.ones(count)]).T)
            self.steps.append((size,ix,coeff))

    def forward(self,rows):
        seq = [np.ones(1,complex)]
        for row,(size,ix,coeff) in zip(rows,self.steps):
            t = np.zeros(size,complex)
            np.add.at(t,ix,(coeff*seq[-1])*row[:,None])
            seq.append(t)
        return seq

    def objective(self,z):
        rows = z.view(complex).reshape(self.L,-1)
        seq = self.forward(rows)
        v = seq[-1]
        w = self.W@v
        norm = np.vdot(v,v).real
        cost = np.vdot(v,w).real/norm
        adj = 2*(w-cost*v)/norm
        grad = np.empty_like(rows)
        for j in reversed(range(self.L)):
            size,ix,coeff = self.steps[j]
            back = adj[ix]*coeff
            grad[j] = back@seq[j].conj()
            adj = rows[j].conj()@back
        return cost,grad.view(float).ravel()

    def check(self,rows):
        v = self.forward(rows)[-1]
        lensq = np.vdot(v,v).real
        gap = np.vdot(v,self.Q@v).real/lensq
        raw = rows.copy()
        raw[:,:-1] /= R
        scale = .95/np.linalg.norm(raw,2)
        U = extend(scale*raw)
        A = []
        for n in self.S:
            k = self.L-sum(n)
            A.append(propagate(U,n+(k,),self.L)*R**sum(n)*exp(-.5)/sqrt(factorial(k)))
        A = np.array(A)
        diff = np.linalg.norm(A-exp(-.5)*scale**self.L*v)/np.linalg.norm(A)
        assert diff<1e-11
        Z = 1/(1-R**2)**2-self.c*(R**2+R**4)/2
        value = np.vdot(A,self.W@A).real/Z**self.m
        return dict(exclusion=gap,scale=scale,path_difference=diff,probability=value)


def run():
    rng = np.random.default_rng(SEED)
    table,raw,attempts = [],[],[]
    for m,L,c in [(2,2,1.02),(2,3,1.02),(2,4,1.02),(2,6,1.02),
                  (3,3,1.02),(3,4,1.02),(3,6,1.02),(2,2,2.2)]:
        opt = Circuit(m,L,c)
        key = f"{m}-{L}-{c}"
        best = np.inf
        for k in range(8):
            z = rng.normal(size=2*L*(2*m+1))
            x0,grad = opt.objective(z)
            if k==0:
                direction = rng.normal(size=len(z))
                h = 1e-5
                diff = (opt.objective(z+h*direction)[0]-opt.objective(z-h*direction)[0])/(2*h)
                assert abs(diff-grad@direction)<1e-8
            out = minimize(opt.objective,z,method="L-BFGS-B",jac=True,
                           options={"maxiter":400,"ftol":1e-14,"gtol":1e-9})
            attempts.append(dict(key=key,trial=k,initial=x0,final=out.fun,
                                 iterations=out.nit,code=out.status))
            if out.fun<best:
                best = out.fun
                at = k
                rows = out.x.view(complex).reshape(L,-1)
                rows = rows/np.linalg.norm(rows,axis=1)[:,None]
        info = opt.check(rows)
        assert abs(opt.objective(rows.view(float).ravel())[0]-best)<1e-10
        assert (info["probability"]<0)==(best<0)
        table.append(dict(key=key,m=m,L=L,c=c,trial=at,best=best,
                          simple_product=(1-c/2)**m,**info))
        for j,row in enumerate(rows):
            for h,a in enumerate(row):
                raw.append(dict(key=key,row=j,coordinate=h,re=a.real,im=a.imag))
    save("copies-data",table)
    save("copies-rows",raw)
    save("copies-starts",attempts)


def separated():
    t = sqrt(2)-1
    a,b = sqrt(t*2**.25),sqrt(t/2**.25)
    rows = np.zeros((4,5))
    for i in range(2):
        rows[2*i:2*i+2,2*i] = [b,-b]
        rows[2*i:2*i+2,2*i+1] = 1.
        rows[2*i:2*i+2,-1] = [-a,a]
    c = 1.02
    opt = Circuit(2,4,c)
    tab = []
    for angle in np.linspace(0,np.pi/2,81):
        co,si = np.cos(angle),np.sin(angle)
        mix = np.kron([[co,-si],[si,co]],np.eye(2))
        raw = rows.copy()
        raw[:,:4] = rows[:,:4]@mix
        v = opt.forward(raw)[-1]
        value = (v.conj()@(opt.W@v)).real/(v.conj()@v).real
        tab.append(dict(angle=angle,normalized=value,product=(1-c*(1.5-1/sqrt(2)))**2))
    assert abs(tab[0]['normalized']-tab[0]['product'])<1e-12
    save("copies-mix",tab)


def parity():
    # Explicit propagation, allowing bunching, independently of the swap expression.
    U = np.kron(np.array([[1,1],[1,-1]])/sqrt(2),np.eye(2))
    def paths(n):
        wave = {(0,)*4:1.}
        for j,k in enumerate(n):
            for h in range(k):
                out = {}
                for m,a in wave.items():
                    for i in range(4):
                        t = list(m)
                        t[i] += 1
                        v = tuple(t)
                        out[v] = out.get(v,0)+a*U[i,j]*sqrt(t[i]/(h+1))
                wave = out
        return wave
    superposed = {}
    mixed = {}
    correlated = {}
    for n,m in product(((1,0),(0,2)),repeat=2):
        for k,v in paths(n+m).items():
            superposed[k] = superposed.get(k,0)+v/2
            mixed[k] = mixed.get(k,0)+v*v/4
            if n==m:
                correlated[k] = correlated.get(k,0)+v*v/2
    data = []
    for k,a in superposed.items():
        u = abs(a)**2
        if u+mixed[k]<1e-18:
            continue
        data.append(dict(a=k[0],b=k[1],relative_a=k[2],relative_b=k[3],
                         odd=(k[2]+k[3])%2,superposed=u,mixed=mixed[k],
                         correlated=correlated.get(k,0)))
    save("copies-parity",data)
    for name,e in [("superposed",0),("mixed",.25),("correlated",0)]:
        assert abs(sum(row[name] for row in data)-1)<1e-12
        assert abs(sum(row[name]*row["odd"] for row in data)-e)<1e-12
    save("copies-test",[dict(coherent_odd=0,dephased_odd=.25,correlated_odd=0,
                             threshold=.125,bias=.01,directional_risk=.01,
                             launches=ceil(log(100)/(2*.115**2)))])


if __name__=="__main__":
    parity()
    separated()
    run()
