"""Full nine-setting optical comparison with exact unconditional local certificates."""
from common import np,save,figure,finish,blue,orange,green,gray
from fractions import Fraction as F
from itertools import product
from scipy.optimize import linprog
from scipy.stats import binom
from math import comb

a,b,d=F(4,5),F(3,4),F(1,10000)
w0=F(49,50)
rhos=[[F(4,5),F(4,5)],[F(9,10),F(1,10)]]
pairs=list(product(range(3),repeat=2))
coeff=[1,1,-1,1,-1,0,-1,0,0]
means=[F(2,25),F(1,50),F(37,100)]
N=20_000_000

def table(mu,w):
    A=[a*w,a*w,a]
    B=[b*w,b*w,b]
    x=[(1-d)/(1+mu*A[i])**(1+(i==2)) for i in range(3)]
    y=[(1-d)/(1+mu*B[i])**(1+(i==2)) for i in range(3)]
    cells=[]
    for i,j in pairs:
        u,v=A[i],B[j]
        if min(i,j)==2:
            D=(1+mu*(u+v-u*v))**2
        elif i==2:
            D=(1+mu*(u+v-u*v))*(1+mu*u)
        elif j==2:
            D=(1+mu*(u+v-u*v))*(1+mu*v)
        else:
            D=(1+mu*u)*(1+mu*v)-mu*(1+mu)*u*v*rhos[i][j]
        p=(1-d)**2/D
        cells.append([p,x[i]-p,y[j]-p,1-x[i]-y[j]+p])
    assert all(min(c)>=0 and sum(c)==1 for c in cells)
    return cells

def score(cells):
    return sum(k*c[3] for c,k in zip(cells,coeff))

# Enumerate binary strategies and build the exact event indicator map.
patterns=list(product([0,1],repeat=3))
def local(ordered):
    bits=[v for v in patterns if not ordered or max(v)<=v[2]]
    cols=list(product(bits,repeat=2))
    M=np.array([[int(2*x[i]+y[j]==r) for x,y in cols] for i,j in pairs for r in range(4)])
    return cols,M

def solve(M,t):
    sol=linprog(np.zeros(M.shape[1]),A_eq=M,b_eq=np.array(t,float),
                bounds=(0,None),method='highs',options=dict(primal_feasibility_tolerance=1.e-10))
    if not sol.success: return None
    # Recover exact rational weights even from a support with fewer than 16 columns.
    ix=np.flatnonzero(sol.x>1.e-11)
    rows=[[F(int(x)) for x in row]+[q] for row,q in zip(M[:,ix],t)]
    for j in range(len(ix)):
        k=next(i for i in range(j,len(rows)) if rows[i][j])
        rows[k],rows[j]=rows[j],rows[k]
        rows[j]=[x/rows[j][j] for x in rows[j]]
        for i in range(len(rows)):
            if i!=j and rows[i][j]:
                rows[i]=[x-rows[i][j]*y for x,y in zip(rows[i],rows[j])]
    prob={int(k):rows[j][-1] for j,k in enumerate(ix)}
    assert min(prob.values())>=0 and sum(prob.values())==1
    assert all(sum(int(row[k])*q for k,q in prob.items())==val for row,val in zip(M,t))
    return prob

# Independent occupation basis. A real single-mode no-click operator H is lifted
# by expanding the image of each monomial of degree n and normalizing Fock states.
def lift(H,n):
    c,f=H[:,0]
    g,h=H[:,1]
    R=np.zeros((n+1,n+1))
    for j in range(n+1):
        col=np.convolve([comb(j,k)*c**k*f**(j-k) for k in range(j+1)],
                        [comb(n-j,k)*g**k*h**(n-j-k) for k in range(n-j+1)])
        R[:,j]=[v*np.sqrt(comb(n,j)/comb(n,i)) for i,v in enumerate(col)]
    assert np.max(abs(R-R.T))<1.e-11
    return R

def series(mu,w,cut):
    z=mu/(1+mu)
    I=np.eye(2)
    X=np.array([[0,1],[1,0]])
    Z=np.diag([1,-1])
    ops=[I-e for e in (float(a)*w*(I+X)/2,float(a)*w*(I+Z)/2,float(a)*I,
                       float(b)*w*(I+.6*X+.8*Z)/2,float(b)*w*(I+.6*X-.8*Z)/2,float(b)*I)]
    c=np.zeros((2,9,4))
    out={}
    for n in range(max(cut)+1):
        silent=[(1-float(d))*lift(H,n) for H in ops]
        gate=[[S,np.eye(n+1)-S] for S in silent]
        for k,(i,j) in enumerate(pairs):
            for r,(A,B) in enumerate(product(gate[i],gate[3+j])):
                c[:,k,r]+=(1-z)**2*z**n*np.array([(A*B).sum(),A.diagonal()@B.diagonal()])
        if n in cut: out[n]=(c.copy(),z**(n+1)*(1+(n+1)*(1-z)))
    return out

def power(cells):
    pos=sum(float(r[3]) for r,k in zip(cells,coeff) if k==1)/9
    neg=sum(float(r[3]) for r,k in zip(cells,coeff) if k==-1)/9
    p=pos+neg
    m=np.arange(int(binom.ppf(1.e-13,N,p)),int(binom.isf(1.e-13,N,p))+1)
    w=binom.pmf(m,N,p)
    lam=.008
    k=np.ceil((np.log(200)+N*np.log1p(lam*1.e-5)-m*np.log1p(-lam))/
              (np.log1p(lam)-np.log1p(-lam))).astype(int)
    out=w@binom.sf(k-1,m,pos/p)
    assert abs(w.sum()-1)<1.e-9
    return float(out),pos,neg

checks,data,cert,full=[],[],[],[]
rng=np.random.default_rng(613017)
for mu in means:
    for wt in range(101):
        w=F(wt,100)
        J=score(table(mu,w))
        if not wt: assert J<0
        data.append(dict(mean=float(mu),transmission=wt/100,CH=float(J)))
    T=table(mu,w0)
    J=score(T)
    for k,(i,j) in enumerate(pairs):
        for r in range(4):
            full.append(dict(mean=float(mu),A="12O"[i],B="12O"[j],cell=f"{r:02b}",
                             exact=str(T[k][r]),prob=float(T[k][r]),coefficient=coeff[k] if r==3 else 0))
    for ordered in [False,True]:
        cols,M=local(ordered)
        probs=solve(M,sum(T,[]))
        if ordered and J>0: assert probs is None
        if probs:
            for idx,q in probs.items():
                A,B=cols[idx]
                cert.append(dict(mean=float(mu),ordered=int(ordered),A=''.join(map(str,A)),
                                  B=''.join(map(str,B)),weight=str(q),decimal=float(q)))
        print("local",mu,ordered,len(probs or {}))
    for n,(C,tail) in series(float(mu),float(w0),[3,9,28]).items():
        err=np.max(abs(C[0]-np.array(T,float)))
        assert err<=tail+1.e-12
        if n==28: assert err<1.e-10 and score(C[1])<0
        checks.append(dict(mean=float(mu),test="cutoff",level=n,value=err,reference=tail))
    p,plus,minus=power(T)
    sim=rng.multinomial(N,[plus,minus,1-plus-minus],size=40_000)
    L=sim[:,0]*np.log1p(.008)+sim[:,1]*np.log1p(-.008)-N*np.log1p(.008*1.e-5)
    observed=np.mean(L>=np.log(200))
    assert abs(p-observed)<.0003+6*np.sqrt(p*(1-p)/len(sim))
    print("mean",mu,"CH",float(J),"dephased",score(C[1]),"power",p,plus,minus)
    for name,v,target in [("score",float(J),0),("dephased",score(C[1]),0),
                          ("power",p,observed),("positive",plus,0),("negative",minus,0)]:
        checks.append(dict(mean=float(mu),test=name,level=N,value=v,reference=target))
save("open-data",data)
save("open-tests",checks)
save("open-cells",full)
save("open-weights",cert)
fig,(left,right)=figure("open","A local table can fail the optical ordering test",size=(9.5,3.9))
for mu,col in zip(means,[blue,green,orange]):
    group=[r for r in data if r["mean"]==float(mu) and r["transmission"]>=.75]
    left.plot([r["transmission"] for r in group],[1000*r["CH"] for r in group],label=f"Mean {float(mu):.2f}",color=col)
left.axhline(0,color=gray,ls="--",lw=.9)
left.axvline(.98,color=gray,ls=":",lw=.9)
left.set(xlabel="Polarizer transmission",ylabel="Optical score per 1,000 pumps")
left.legend(fontsize=8)
for j,mu in enumerate(means):
    r=[v for v in checks if v['test']=="dephased" and v["mean"]==float(mu)][0]
    right.bar(j-.16,1000*float(score(table(mu,w0))),width=.32,color=blue,label="Matched" if not j else None)
    right.bar(j+.16,1000*r['value'],width=.32,color=orange,label="Phase erased" if not j else None)
right.axhline(0,color=gray,lw=.9)
right.set(xticks=[0,1,2],xticklabels=[.08,.02,.37],xlabel="Mean pairs per matched mode at 98% transmission",ylabel="Optical score per 1,000 pumps")
right.legend(fontsize=8,loc="lower left")
finish(fig,"open")
