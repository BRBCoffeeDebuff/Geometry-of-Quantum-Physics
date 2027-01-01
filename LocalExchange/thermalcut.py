"""A thermal cut on a circle. Resolve the occupation, pulses and energy separately."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import logsumexp
from scipy.linalg import svdvals
name='thermalcut'
pi=np.pi
rng=np.random.default_rng(72020)
def logmass(a,j):
    l=np.arange(2,161,dtype=float)
    weight=l*np.log(2)-2**(a*l)
    return -j*np.log(2)+logsumexp(weight[l>j])-logsumexp(weight)
def analytic(a,j):
    return np.exp(logmass(a,j))
def basis(L):
    n=2**L
    cols,levels=[],[]
    def add(start,r,l,haar=False):
        v=np.zeros(n)
        v[start:start+r]=1/np.sqrt(r)
        if haar:
            v[start+r//2:start+r]*=-1
        cols.append(v)
        levels.append(l)
    for j in range(2,L+1):
        width=2**(L-j)
        for start in [width,n-2*width]:
            add(start,width,j)
            for l in range(j,L):
                r=2**(L-l)
                for offset in range(start,start+width,r):
                    add(offset,r,l,True)
    add(0,1,L+1)
    add(n-1,1,L+1)
    B=np.column_stack(cols)
    assert B.shape==(n,n)
    assert np.linalg.norm(B.T@B-np.eye(n))<1.e-10
    return B,np.array(levels)
def pulses(B,w,x,s,t):
    n=len(x)
    def ramp(v,t):
        return np.exp(-1j*t*x)[:,None]*v
    def shift(v,s):
        return np.roll(v,-round(n*s),axis=0)
    out=shift(ramp(shift(ramp(B,-t),-s),t),s)
    return np.sum(abs(out-np.exp(-1j*s*t)*B)**2,axis=0)@w/4
scan=[]
for a in [.25,.5,.75,1.]:
    for j in range(1,23):
        h=2.**-j
        lp=logmass(a,j)+2*np.log(np.sin(h/2))
        scan.append(dict(alpha=a,j=j,h=h,log10mass=logmass(a,j)/np.log(10),
           log10dark=lp/np.log(10),uniform=h*np.sin(h/2)**2))
save(name+'-data',scan)
grid=[]
cost=[]
for L in range(6,10):
    n=2**L
    x=(np.arange(n)+.5)/n
    B,lev=basis(L)
    # Gibbs state of the grid Hamiltonian. Integrate over all thermal inputs.
    for a in [.25,.5,.75,1.]:
        E=2**(a*lev)
        w=np.exp(-E)
        w/=w.sum()
        p=(B**2)@w
        assert max(abs(p-p[::-1]))<1.e-12
        for j in range(1,L+1):
            h=2.**-j
            mass=p[-(n>>j):].sum()
            expected=analytic(a,j)
            dark=pulses(B,w,x,h,h)
            assert abs(dark-mass*np.sin(h/2)**2)<1.e-10
            if a==.5 and n==512 and j<=3:
                assert max(abs(mass-expected),abs(dark-expected*np.sin(h/2)**2))<1.e-5
            grid.append(dict(n=n,a=a,j=j,mass=mass,continuum=expected,diff=mass-expected,
                         dark=dark,exact=expected*np.sin(h/2)**2))
        if a==.5:
            for s,t,goal in [(.5,pi,.5),(.25,2*pi,0.)]:
                assert abs(pulses(B,w,x,s,t)-goal)<1.e-10
            # A kinetic energy diagonal in Fourier modes gives uniform position.
            F=np.fft.fft(np.eye(n),axis=0)/np.sqrt(n)
            u=np.exp(-np.fft.fftfreq(n,1/n)**2)
            u/=u.sum()
            assert max(abs(abs(F)**2@u-1/n))<1.e-12
            assert abs(pulses(F,u,x,.125,.125)-.125*np.sin(.125/2)**2)<1.e-10
        for j,t in [(3,0.),(3,pi),(L-2,0.)]:
            h=2.**-j
            T=B.T@(np.exp(-1j*t*x)[:,None]*np.roll(B,-(n>>j),axis=0))
            if not t:
                T=T.real
            assert np.linalg.norm(T.conj().T@T-np.eye(n))<1.e-10
            M=T*np.sqrt(E[:,None]/E[None,:])
            maximum=svdvals(M)[0]**2
            v=np.zeros(n)
            v[n>>j:2*(n>>j)]=1/np.sqrt(n>>j)
            ratio=np.linalg.norm(M@(B.T@v))**2
            assert ratio<=maximum+1.e-11
            series=sum(2**((a-1)*r) for r in range(1,L-j+1))+2**((a-1)*(L-j)+a)
            if t==0:
                assert abs(ratio-series)<1.e-10
            gain=E@(abs(T)**2@w)-E@w
            assert gain>-1.e-10
            cost.append(dict(n=n,a=a,j=j,s=h,t_pi=t/pi,input_mean=E@w,
                mean_increase=gain,ratio=ratio,worst=maximum,
                infinite_shell_no_ramp=1/(2**(1-a)-1) if a<1 else 'diverges'))
save(name+'-grid',grid)
save(name+'-cost',cost)
trials=[]
e=analytic(.5,3)
for test,p0,p1,threshold in [('edge',.125,e,(.125+e)/2),('loop',0.,.5,.25)]:
    for key,p in [('comparator',p0),('thermal',p1)]:
        N=10000
        y=(rng.random(N)<p).mean()
        se=np.sqrt(p*(1-p)/N)
        margin=abs(threshold-p)-.005
        risk=np.exp(-2*N*margin**2)
        assert margin>0 and 2*risk<.001
        assert abs(p-y)<5*se+2/N
        trials.append(dict(test=test,model=key,p=p,threshold=threshold,n=N,
                     obs=y,se=se,log10risk=-2*N*margin**2/np.log(10)))
save(name+'-trials',trials)
fig,(ax,bx)=figure(name,'A thermal wave can hide a boundary',(10.6,4.3))
for a,c in [(.25,green),(.5,blue),(.75,orange)]:
    sub=[r for r in scan if r['alpha']==a and r['j']<=10]
    ax.plot([r['j'] for r in sub],[r['log10dark'] for r in sub],marker='o',
           color=c,label=f'Exponent {a}')
ax.plot([r['j'] for r in sub],[np.log10(r['uniform']) for r in sub],color=gray,ls='--',
        label='Uniform on circle')
ax.set(xlabel='Number of times the side has been halved',ylabel='Log₁₀ dark probability',
        title='Small square on a thermal input')
ax.legend(fontsize=8)
for a,c in [(.25,green),(.5,blue),(.75,orange),(1.,gray)]:
    sub=[r for r in cost if r['a']==a and r['j']==3 and r['t_pi']==0]
    bx.plot([r['n'] for r in sub],[r['ratio'] for r in sub],marker='o',color=c,label=f'Exponent {a:g}')
bx.legend(fontsize=8)
bx.set(xlabel='Grid size',ylabel='Output energy divided by input energy',
    title='Move one interval against the cut',xticks=[64,128,256,512])
finish(fig,name)
