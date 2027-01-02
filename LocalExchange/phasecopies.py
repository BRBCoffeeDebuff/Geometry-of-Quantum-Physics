"""Simulate source-programmed phase gates, test exact finite bounds and clean return."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import brentq
from scipy.stats import binom
from scipy.linalg import eigvalsh
name='phasecopies'
pi=np.pi
def single(p,phase):
    return np.array([np.sqrt(1-p),np.sqrt(p)*np.exp(1j*phase)])
def distance(x,y):
    return np.abs(eigvalsh(x-y)).sum()/2
def pure(v):
    return np.outer(v,v.conj())
def direct(n,p,phi,a):
    # Basis order probe, then n controls. Rotate the probe on each marked program basis state.
    state=single(.5,0)
    for j in range(n):state=np.kron(state,single(p,phi))
    ideal=state.copy().reshape(2,-1)
    ideal[1]*=np.exp(1j*a*p)
    base=state.reshape(2,-1)[0].copy()*np.sqrt(2)
    for j in range(n):
        m=state.reshape(2,2**j,2,-1)
        m[0,:,1,:]*=np.exp(-.5j*a/n)
        m[1,:,1,:]*=np.exp(.5j*a/n)
    state=state.reshape(2,-1)
    rp=state@state.conj().T
    gate=distance(rp,ideal@ideal.conj().T)
    Z=(1+p*np.expm1(1j*a/n))**n
    binomial=binom.pmf(np.arange(n+1),n,p)@np.exp(1j*a*np.arange(n+1)/n)
    assert abs(2*rp[1,0]-Z)<1.e-10 and abs(binomial-Z)<1.e-10
    assert abs(gate-.5*abs(Z-np.exp(1j*a*p)))<1.e-10
    first=state.reshape(2,2,-1).transpose(1,0,2).reshape(2,-1)
    copy=distance(first@first.conj().T,pure(single(p,phi)))
    joint=distance(pure(state.ravel()),pure(ideal.ravel()))
    program=state.T@state.conj()
    error=distance(program,pure(base))
    failure=1-np.vdot(base,program@base).real
    assert abs(failure-(1-abs(1+p*np.expm1(.5j*a/n))**(2*n)))<1e-10
    if p==.5:
        assert abs(copy-np.sin(a/(4*n))**2)<1e-10
        assert abs(joint-np.sqrt(1-np.cos(a/(4*n))**(2*n)))<1e-10
    return dict(copies=n,p=p,phase=phi,scale=a,probe=gate,single_source=copy,
                all_sources=error,wrong_return=failure,joint=joint)
def floor(n,a):
    if a==0:return 0.
    h=min(.24*n**(-1/3),pi/(4*a))
    y=np.sin(a*h)
    return .5*brentq(lambda z:z+h*np.sqrt(n*z*(2-z)/(.25-h*h))-y,0,1,
                       xtol=1.e-22)
def jointfloor(n,a):
    d=min(.25/np.sqrt(n),pi/(4*a))
    w=(1-4*d*d)**n
    before=np.sqrt(1-w/2)
    after=np.sqrt(1-w*(1-np.sin(2*a*d))/2)
    return (after-before)/2
def stats(n,a):
    # Stable characteristic function by centering the linear term analytically.
    p=np.linspace(0,1,4001)
    phi=n*np.log1p(p*np.expm1(1j*a/n))-1j*a*p
    e=.5*abs(np.expm1(phi))
    e2=.5*abs(np.expm1(phi+phi[::-1].conj()))
    lo=floor(n,a)
    j=np.sqrt(-np.expm1(2*n*np.log1p(-2*np.sin(a/(8*n))**2)))
    small=np.sin(a/(4*n))**2
    assert lo<=e.max()+1e-12 and jointfloor(n,a)<=j+1e-12
    assert floor(2*n,2*a)<=e2.max()+1e-12
    assert j<=a/(4*np.sqrt(n))+1e-11
    return dict(copies=n,scale=a,worst_on_grid=e.max(),balance=e[len(p)//2],
                floor=lo,scaled_upper=n*e.max(),scaled_floor=n*lo,limit=a*a/16,
                two_on_line=e2.max(),two_floor=floor(2*n,2*a),two_limit_n=a*a/8,
                joint_balance=j,joint_floor=jointfloor(n,a),joint_upper=a/(4*np.sqrt(n)),one_copy=small)
def study():
    a=2.
    B=[direct(n,p,phi,scale) for n in (1,2,4,6) for p in (0.,.17,.5,.7,1.)
        for phi in (0.,1.31) for scale in (0.,a,pi)]
    R=[stats(2**k,s) for s in (a,.5,pi,5.) for k in range(21)]
    C=[]
    for n in (1,2,4,8,16,64,256):
        for reps in (1,2,4,8,16):
            # Reusing one program implements correlated phases on a path superposition.
            m=np.cos(a*reps/(2*n))**n
            fresh=np.cos(a/(2*n))**(n*reps)
            C.append(dict(copies=n,probes=reps,reuse_wrong=(1-m)/2,
                          independent_wrong=(1-fresh)/2,excess=(fresh-m)/2))
    save(name+'-data',R);save(name+'-trials',B);save(name+'-reuse',C)
    return [r for r in R if r['scale']==a]
def chart(rows):
    fig,(a,b)=figure(name,'What does it cost to make a phase from a source?',(11.3,4.1))
    col=lambda s:np.array([r[s] for r in rows])
    x=col('copies')
    a.semilogx(x,col('scaled_upper'),color=blue,label='count and rotate')
    a.semilogx(x,col('scaled_floor'),color=orange,label='bound for any processor')
    a.axhline(.25,ls=':',color=gray,label='limit 1/4')
    a.set(xlabel='Fresh source copies',ylabel='Copies × probe error',title='Only the output probe is checked')
    a.set_ylim(0,.31)
    a.legend(fontsize=8,loc='lower right')
    b.loglog(x,col('joint_balance'),color=blue,label='whole state, balanced launch')
    b.loglog(x,col('joint_floor'),color=orange,ls='--',label='worst-case lower bound')
    b.loglog(x,col('balance'),color=green,label='probe alone')
    b.loglog(x,col('one_copy'),color=gray,label='one source copy alone')
    b.set(xlabel='Fresh source copies',ylabel='Trace distance',title='Small local errors can hide a larger joint change')
    b.legend(fontsize=8,loc='lower left')
    for ax in (a,b):ax.grid(alpha=.2)
    finish(fig,name)
if __name__=='__main__':chart(study())
