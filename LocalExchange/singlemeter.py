"""One random observation per launch. Worst-case bounds and independent short sweeps."""
from common import save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
import numpy as np
from scipy.optimize import linprog
def minimax(k,t,beta):
    pairs=[(x,y) for x in range(k//2+1) for y in range(x,k-x+1)]
    n=len(pairs)
    x,y=np.array(pairs).T
    # Q alternative and P null distributions
    I=np.eye(k+1)
    T=np.array([(I[x]+I[y]).T/2,I[x+y].T])
    # a matrix per pair distribution.
    m=k+1
    A=np.zeros((2*m+3,2*n+2*m+1))
    A[:2*m,:n]=T.reshape(-1,n)
    A[:2*m,n:2*n]=-T.reshape(-1,n)
    A[:2*m,2*n:-1]=-np.eye(2*m)
    A[-3,2*n:2*n+m]=1
    A[-2,2*n+m:-1]=1
    A[-3:-1,-1]=-1
    A[-1,:n]=-(x>=t).astype(float)
    U=np.zeros((3,A.shape[1]))
    U[0,:n]=1
    U[1,n:2*n]=1
    U[2,n:2*n]=(x>0)
    lp=linprog(np.eye(1,A.shape[1],A.shape[1]-1)[0],A_ub=A,b_ub=np.r_[np.zeros(2*m+2),-beta],A_eq=U,b_eq=[1,1,0],method='highs')
    assert lp.success
    return lp,pairs


# Direct wave dynamics: exact diagonal and bright/dark flows, symmetric composition.
def advance(X,T,nstep,p=.7):
    d1=X/(X+p)
    d2=(1-X)/(2-X-p)
    c=np.ones_like(X,dtype=complex)
    a=np.zeros_like(c)
    b=np.zeros_like(c)
    root=np.sqrt(2.)
    w=1/(2-2**(1/3))
    h=1/nstep
    pieces=[(v,np.exp(-.5j*T*h*v*d1),np.exp(-.5j*T*h*v*d2)) for v in (w,1-2*w,w)]
    for j in range(nstep):
        s=j*h
        for v,u1,u2 in pieces:
            tau=s+h*v/2
            length=T*h*v
            s+=h*v
            phase=np.exp(-.5j*length*(-.2+1.4*tau*tau*(3-2*tau)))
            theta=length*.4*np.sin(np.pi*tau)**2
            co,si=np.cos(theta),-1j*np.sin(theta)
            c,a,b=phase*c,u1*a,u2*b
            high,low=(a+b)/root,(a-b)/root
            c,high=co*c+si*high,si*c+co*high
            c,a,b=phase*c,u1*(high+low)/root,u2*(high-low)/root
    pops=abs(np.array([c,a,b]))**2
    assert abs(pops.sum(axis=0)-1).max()<1e-9
    return pops
def f(t,k=5):
    return np.minimum(k*t,1.)-t
def response(x,y,k=5):
    return f(x,k)+f(y,k)-f(x+y,k)
def pulse(q):
    c,x,y=q
    h=response(x,y)
    return dict(both20=np.mean(np.minimum(x,y)>=.2),center=c.mean(),joint=h.mean(),
                score=1/3+5*h.mean()/12,product=(4*x*y).mean())

name='singlemeter'
rng=np.random.default_rng(77009)
floor=3853/8192
def best(k,b):
    return max(b*k/(3*(k-1)),b-.5)
def couple(k,b):
    # Rows are (x,y,P_null,Q_alt) before a fair exchange of the two arms.
    switch=3*(k-1)/(4*k-6)
    B=min(b,switch)
    a=B/(k-1)
    r=B*(k-3)/(3*(k-1))
    out=[(0,0,0,r),(0,1,1-(k-2)*a,1-B-r)]
    out+=[(0,j,a,0) for j in range(2,k)]
    out+=[(1,j,0,a) for j in range(1,k)]
    z=np.array(out,dtype=float)
    if b>switch:
        t=(b-switch)/(1-switch)
        z[:,2:]*=1-t
        z=np.vstack([z,[[0,1,t/2,0],[0,2,t/2,0],[1,1,0,t/2],[2,2,0,t/2]]])
    x,y,P,Q=z.T
    assert abs(P.sum()-1)+abs(Q.sum()-1)<1e-12 and z.min()>-1e-10
    assert P@(x*y)==0 and abs(Q@(np.minimum(x,y)>=1)-b)<1e-10
    d=np.eye(k+1)
    arm=(d[x.astype(int)]+d[y.astype(int)])/2
    tot=d[(x+y).astype(int)]
    return np.sum(abs((P-Q)@arm))/2,np.sum(abs((P-Q)@tot))/2
lpcheck=[]
for k in [3,4,5,6,8]:
    for b in [.12,floor,.75,.80,.85,.90,.95,1]:
        u,v=couple(k,b)
        for rate in [1,2,3]:
            lp,pairs=minimax(rate*k,rate,b)
            g=best(k,b)
            assert abs(g-lp.fun)<1e-7 and abs(max(u,v)-g)<1e-10
            lpcheck.append(dict(k=k,beta=b,grid=rate*k,upper_arm=u,upper_sum=v,
                                theorem=g,linear_program=lp.fun))
save(name+'-checks',lpcheck)
# Three projections agree, joint threshold probabilities disagree.
cases=[np.array([[3,1],[1,2],[2,0]]),np.array([[2,2],[3,0],[1,1]])]
assert np.array_equal(np.sort(cases[0],axis=0),np.sort(cases[1],axis=0))
assert np.array_equal(cases[0].sum(1),cases[1].sum(1))
assert [sum(np.min(t,axis=1)>=2) for t in cases]==[0,1]
assert abs(np.mean(response(*(cases[0].T/10)))-np.mean(response(*(cases[1].T/10))))<1e-12
# Without total reading: (u,u) or (0,0) versus (u,0) or (0,u).
assert response(.5,0)==0 and abs(response(.5,.5)-1)<1e-12
# Cross-check all three randomized readings on independent arbitrary inputs.
W=rng.dirichlet([.5,1,1],size=200000)
x,y=W[:,:2].T
val=np.stack([1.25*f(x),1.25*f(y),1-1.25*f(x+y)])
amp=response(x,y)
assert np.max(abs(val.mean(axis=0)-(1/3+amp*5/12)))<1e-12
assert np.min(amp)>-1e-10 and np.max(amp)<=1+1e-10
choice=rng.integers(3,size=len(x))
assert abs(val[choice,np.arange(len(x))].mean()-val.mean())<.004

# Refine timestep and hidden-input quadrature separately.
rows,steps=[],[]
for T in [1,8,16,32]:
    z=(np.arange(101)+.5)/101
    exact=advance(z,T,2048)
    for n in [64,128,256,512,1024]:
        q=advance(z,T,n)
        steps.append(dict(T=T,steps=n,max_population_difference=np.max(abs(q-exact)),
                         mean_score_difference=abs(pulse(q)['score']-pulse(exact)['score'])))
    assert steps[-1]['max_population_difference']<1e-7
    for m in [200,800,3200]:
        z=(np.arange(m)+.5)/m
        q=advance(z,T,512)
        rows.append(dict(T=T,grid=m,**pulse(q)))
    if T==32:
        qs=q
    if T==8:
        assert rows[-1]['joint']>1-1e-10
save(name+'-data',rows)
save(name+'-steps',steps)
N=500
cut=1/3+.01+np.sqrt(np.log(1000)/(2*N))
trials=[]
for b,bias in [(0,.01),(floor,-.01)]:
    q=1/3+best(5,b)+bias
    runs=rng.binomial(N,q,50000)
    trials.append(dict(beta=b,mean=q,cut=cut,n=N,first=int(cut*N)+1,sim=np.mean(runs/N>cut),
                       reject=binom.sf(np.floor(cut*N),N,q),miss=binom.cdf(np.floor(cut*N),N,q),
                       bound=np.exp(-2*N*(q-cut)**2)))
assert trials[1]['bound']<.05
save(name+'-trials',trials)
fig,(a,b)=figure(name,'One meter can detect sharing even when the center keeps some action',(11.25,4.25))
t=np.linspace(0,1,501)
a.plot(t,1.25*f(t),label='Reading one port',color=blue)
a.plot(t,1-1.25*f(t),label='Reading both together',color=orange)
a.axvline(.2,ls=':',color=gray)
a.set(xlabel='Measured fraction of initial action',ylabel='Score',title='Pick one of three readings at random',ylim=(-.04,1.23))
a.legend(fontsize=8,ncol=2,loc='upper center')
a.set_xticks(np.linspace(0,1,6))
c,x,y=qs
b.plot(z,response(x,y),color=green,label='Joint response')
b.plot(z,x,color=blue,label='First port')
b.plot(z,y,color=orange,label='Second port')
b.plot(z,c,color=gray,ls='--',label='Center')
b.set(xlabel='Programmed initial share',ylabel='Fraction or response',title='70/30 wave model, duration 32',ylim=(-.04,1.28))
b.legend(ncol=2,fontsize=8,loc='upper center')
finish(fig,name)
