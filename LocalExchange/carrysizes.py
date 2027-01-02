"""Causal two-path filters. Frequency quadrature and an independent path sum."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
name='carrysizes'
L=16.
cases=[(1.8,1.),(-1.4,.5)]
def weights(b,c,k,r):
    j=np.arange(1,k+1)
    return b*c*(1-(-1.)**j*np.exp(-c*L))/(L*(c*c+(np.pi*j/L)**2)*r)

def paths(a,r):
    taps=np.ones(1)
    for j,y in enumerate(a,1):
        filt=np.zeros(j+1)
        filt[0],filt[-1]=1,y
        for _ in range(r):
            taps=np.convolve(taps,filt/(1+abs(y)))
    delay=np.arange(len(taps))*np.pi/L
    dt=delay[:,None]-delay
    return taps@((1+1j*dt)**-2).real@taps

data,tests,controls=[],[],[]
for dx in [.002,.001]:
    x=np.arange(dx/2,40,dx)
    base=x*np.exp(-x)
    base/=sum(base)
    for b,c in cases:
        target=base*np.exp(b*np.exp(-c*x))
        target/=target.sum()
        levels={r:np.ones(len(x),complex) for r in (1,4,16)}
        for j in range(1,65):
            phase=np.exp(-1j*j*np.pi*x/L)
            for r,amp in levels.items():
                a=weights(b,c,j,r)
                amp*=((1+a[-1]*phase)/(1+abs(a[-1])))**r
                if j not in (4,16,64):
                    continue
                power=base*abs(amp)**2
                p=power.sum()
                post=power/p
                tv=.5*np.abs(post-target).sum()
                data.append(dict(b=b,c=c,dx=dx,harmonics=j,repeats=r,devices=j*r,
                                 transmitted=p,tv=tv,mean_x=post@x,p3=p**3,p10=p**10,
                                 initial_tv=.5*abs(base-target).sum()))
                if j==4:
                    exact=paths(a,r)
                    tests.append(dict(b=b,r=r,dx=dx,quadrature=p,paths=exact,err=abs(p-exact)))
                    if dx==.001: assert abs(p-exact)<1e-6
                if j==64 and r==16 and dx==.001:
                    assert tv<.01
                if dx==.001 and j==4 and r==1:
                    # Reject a fixed family if the no-rejection rate misses its band.
                    for n in (1,3):
                        m=10000
                        tol=np.sqrt(np.log(2/.01)/(2*m))+.005
                        p0=exact**n
                        alt=np.exp(-n*(1-exact))
                        power=binom.cdf(np.ceil(m*(p0-tol))-1,m,alt)+binom.sf(np.floor(m*(p0+tol)),m,alt)
                        controls.append(dict(b=b,n=n,trials=m,fixed=p0,coherent=alt,
                                             coherent_action_given_vacuum=n*exact,tol=tol,power=power))
                if dx==.001 and b>0 and r==16 and j==64:
                    fig,(left,right)=figure(name,'How much survives a change of spectrum?',(10.6,4.15))
                    q=x<7
                    left.plot(x[q],base[q]/dx,label='Initial',color=gray)
                    left.plot(x[q],target[q]/dx,label='Target',lw=3,color=orange)
                    left.plot(x[q],post[q]/dx,'--',label='Filtered and normalized',color=blue)
                    left.set(xlabel='Frequency in reference units',ylabel='Action density',title='More weight at low frequencies')
                    left.legend(fontsize=9)
                    counts=np.arange(1,11)
                    right.semilogy(counts,p**counts,'o-',color=green,label='Fixed number')
                    right.semilogy(counts,np.exp(-counts*(1-p)),'s--',color=orange,label='Coherent')
                    right.set(xlabel='Number sent or coherent mean',ylabel='Probability',title='All rejected ports read vacuum')
                    right.legend(fontsize=9)
                    finish(fig,name)
save(name+'-data',data)
save(name+'-paths',tests)
save(name+'-trials',controls)
neg=[]
a=weights(1.8,1.,4,1)
for x0 in (1.,1.+2*L):
    field=np.prod((1+a*np.exp(-1j*x0*np.arange(1,5)*np.pi/L))/(1+abs(a)))
    neg.append(dict(x=x0,p=abs(field)**2,initial=.5,target=.9 if x0==1 else .1))
assert abs(neg[0]['p']-neg[1]['p'])<1e-13
save(name+'-alias',neg)
print(controls,tests[-1])
