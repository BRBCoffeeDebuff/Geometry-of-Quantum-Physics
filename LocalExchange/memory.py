"""Optimize a one-sided positive response on a grid with an infinite geometric tail."""
from common import np,save,figure,finish,blue,orange,green
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from math import sqrt,log
rng=np.random.default_rng(618116)
data,tests=[],[]
def solve(w,M,count):
    # Three arbitrary blocks of bin densities represented by their masses.
    # After block three, repeat its shape with a factor w per full delay.
    s=3*M
    def var(i):
        return (i,1) if i<s else (i-M,w)
    vals,rows,cols=[],[],[]
    n=0
    for i in range(s):
        for j in range(M//count,M+1,M//count):
            k,c=var(i+j)
            rows.extend([n,n])
            cols.extend([i,k])
            vals.extend([w,-c])
            n+=1
    A=coo_matrix((vals,(rows,cols)),shape=(n,s)).tocsr()
    norm=np.ones(s)
    mean=(np.arange(s)+.5)/M
    norm[-M:]=1/(1-w)
    mean[-M:]=(mean[-M:]+w/(1-w))/(1-w)
    sol=linprog(mean,A_ub=A,b_ub=np.zeros(n),A_eq=[norm],b_eq=[1],method="highs",
                options=dict(primal_feasibility_tolerance=1.e-10,dual_feasibility_tolerance=1.e-10))
    assert sol.success and (A@sol.x).max()<=1.e-9 and abs(norm@sol.x-1)<1.e-9
    return sol.fun

def steps(t,w):
    a=sqrt(w)/(1+sqrt(w))
    return (1-w)/(a+(1-a)*w)*np.power(w,np.floor(t)+(t%1>=a))

def compare(k,x,lag,w):
    # Record only the specified observation interval. Kernel samples extend
    # to every earlier required input. Do not insert a trailing zero.
    y=np.convolve(k,x)[:len(k)]
    assert len(k)>abs(lag)
    if lag>0:
        shifted=np.r_[np.zeros(lag),y[:-lag]]
    else:
        shifted=np.r_[y[-lag:],np.zeros(-lag)]
    return (w*shifted-y).max()

for w in [.1,.5,.9,.98]:
    target=sqrt(w)/(1-w)
    expmean=-1/log(w)
    print("w, optimum, RC, relative overhead",w,target,expmean,expmean/target-1)
    for M in [4,8,16,32,64]:
        for count in sorted({1,2,4,M}):
            u=solve(w,M,count)
            if count==1: assert abs(u-w/(1-w)-.5/M)<1.e-8
            if count==M:
                # Restrict the continuous staircase to each grid breakpoint.
                g=np.arange(M+1)/M
                guess=(w/(1-w)+.5*(w+(1-w)*g**2)/(w+(1-w)*g)).min()
                assert target-1.e-9<=u and abs(u-guess)<1.e-8
            data.append(dict(w=w,bins=M,tested_lags=count,LP=u,minimum=target,exponential=expmean))
    M=64
    t=(np.arange(max(10*M,int(2*expmean*M)+3*M))+.5)/M
    x=rng.exponential(size=2*M)
    x/=x.sum()
    exp=np.exp(-t/expmean)/expmean
    box=(t<2*expmean)/(2*expmean)
    short=exp*(t<3)
    too_fast=np.exp(-t/(expmean*.99))/(expmean*.99)
    for name,k,L,success in [('exponential',exp,M,True),('staircase',steps(t,w),M,True),
                             ('box same mean',box,M,False),('chopped exponential',short,M,False),
                             ('short constant',too_fast,M,False),('early',exp,-1,False)]:
        impulse=compare(k,np.r_[np.zeros(M),1.],L,w)
        assert (impulse<=1.e-9)==success,(name,w,impulse)
        xmax=max(compare(k,x,j,w) for j in range(1,M+1))
        if success: assert xmax<1.e-9
        tests.append(dict(w=w,kernel=name,impulse_lag=L/M,impulse_excess=impulse,
                          random_max_forward_excess=xmax))
save("memory-data",data)
save("memory-tests",tests)
fig,(a,b)=figure("memory","How slowly must the receiver forget?",size=(9.7,3.85))
t=np.linspace(0,4,1601)
w=.5
R=-1/log(w)
a.step(t,steps(t,w),where='post',color=blue,lw=2,label="Minimum mean lag")
a.plot(t,np.exp(-t/R)/R,color=orange,lw=2,label="Single exponential")
a.legend(fontsize=8)
a.set(xlabel="Time in units of maximum delay",ylabel="Response per unit time",title="50% transmission")
z=np.linspace(.08,.985,500)
b.semilogy(z,np.sqrt(z)/(1-z),color=blue,lw=2.5,label="Every delay up to the limit")
b.semilogy(z,-1/np.log(z),color=orange,ls="--",lw=2,label="Single exponential")
b.semilogy(z,z/(1-z),color=green,ls=":",lw=2,label="Only one known delay (limit)")
b.set(xlabel="Filtered transmission",ylabel="Mean lag / maximum delay",title="Cost of keeping the order")
b.legend(fontsize=8)
finish(fig,"memory")
