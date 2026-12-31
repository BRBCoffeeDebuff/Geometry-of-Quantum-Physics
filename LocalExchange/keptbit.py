"""65U. Same first channel, different delayed records."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.linalg import expm
from scipy.optimize import brentq
rng=np.random.default_rng(65021)
ang=np.pi/6
bath=np.diag([.75,.25])
initial=np.array([.2,.8])
I=np.eye(2)
swap=np.eye(4)[[0,2,1,3]]
exc=np.diag([0.,1.])
P=np.kron(exc,I)+np.kron(I,exc)


def contact(x):
    u=expm(1j*x*swap)
    assert abs(u.conj().T@P@u-P).max()<1.e-12
    return u


def bit(rho):
    return rho.reshape(2,2,2,2).trace(axis1=1,axis2=3)


def keep(rho,kind,n,angle=ang):
    U=contact(angle)
    x=np.kron(rho,bath)
    for k in range(n):
        if k and kind=='fresh':
            x=np.kron(bit(x),bath)
        if k and kind=='copied':
            x=np.diag(x.diagonal())
        x=U@x@U.conj().T
    return bit(x)


def full(prob,kind,n):
    # All n thermal partners are present. Connect by permuting tensor indices.
    d=2**(n+1)
    rho=np.diag([1-prob,prob])
    for _ in range(n):
        rho=np.kron(rho,bath)
    idx=np.arange(d)
    init=rho.diagonal()@np.array([k.bit_count() for k in range(d)])
    for j in range(1,n+1):
        l=n-j if kind=='fresh' else n-1
        flip=((idx>>n)^(idx>>l))&1
        perm=idx^(flip<<n)^(flip<<l)
        U=np.cos(ang)*np.eye(d)+1j*np.sin(ang)*np.eye(d)[perm]
        rho=U@rho@U.conj().T
    pop=rho.diagonal().real
    assert abs(init-pop@np.array([k.bit_count() for k in range(d)]))<1.e-10
    return pop[d//2:].sum()


# Check the whole first map on an operator basis including coherences.
for x in np.eye(4).reshape(4,2,2):
    expect=.75*x+.25*np.trace(x)*bath+1j*np.sqrt(3)/4*(bath@x-x@bath)
    for kind in ('fresh','reuse','copied'):
        assert abs(keep(x,kind,1)-expect).max()<1.e-10
        zero=np.diag(x.diagonal()) if kind=='copied' else x
        assert abs(keep(x,kind,9,0.)-zero).max()<1.e-10

# A reversible thermal chain with a gate. States are (bit,gate).
# Closed -> open at rate 1, open -> closed at .1, reset the open bit
# to its thermal law at rate 1. Only the initial gate preparation changes.
R=np.array([[-.25,.25],[.75,-.75]])
H=np.array([[-1.,1.],[.1,-.1]])
Q=np.kron(I,H)+np.kron(R,exc)
pi=np.kron(bath.diagonal(),[1/11,10/11])
assert abs((pi[:,None]*Q)-(pi[:,None]*Q).T).max()<1.e-12


def hidden(x,aligned):
    g=[1/11,10/11] if aligned else [1.,0.]
    return np.array([np.kron([1-p,p],g)@expm(Q*x)@np.repeat([0.,1.],2) for p in initial])


scale=brentq(lambda x:np.diff(hidden(x,False))[0]-.45,0,3)
curves={}
data=[]
for k in range(13):
    for kind,F in [('fresh',.75**k),('reuse',np.cos(ang*k)**2),
                   ('copied',.5*(1+np.cos(2*ang)**k))]:
        prob=np.array([keep(np.diag([1-p,p]),kind,k)[1,1].real for p in initial])
        assert abs(prob-(.25+(initial-.25)*F)).max()<1.e-10
        if kind!='copied' and k<=5:
            assert abs(prob-[full(p,kind,k) for p in initial]).max()<1.e-10
        if kind=='fresh':
            assert abs(prob-np.array([np.array([1-p,p])@expm(-np.log(.75)*k*R)@np.array([0,1]) for p in initial])).max()<1.e-10
        curves[k,kind]=prob
    for aligned,name in [(True,'equilibrium gate'),(False,'closed gate')]:
        curves[k,name]=hidden(k*scale,aligned)
    for name in ('fresh','reuse','copied','equilibrium gate','closed gate'):
        p0,p1=curves[k,name]
        a=p1-p0
        data.append(dict(steps=k,case=name,excited0=p0,excited1=p1,score=a,correct=(1+a)/2,
                         bit_energy_change=(p0+p1)/2-.5))
save('keptbit-data',data)
assert abs(curves[1,'closed gate']-curves[1,'fresh']).max()<1.e-10
rows=[]
N=50000
for name in ('fresh','reuse','copied','equilibrium gate','closed gate'):
    true=np.array([np.diff(curves[k,name])[0] for k in range(3)])
    obs=2*rng.binomial(N,(1+true)/2)/N-1
    beta=np.array([.5625,-1.5,1.])
    rows.append(dict(case=name,initial=obs[0],first=obs[1],second=obs[2],
                     ideal=beta@true,observed=beta@obs,reject=int(beta@obs<-.06)))
assert rows[1]['reject'] and not rows[0]['reject'] and rows[-1]['ideal']<-.06
save('keptbit-trials',rows)
print('gate scale',scale)
fig,(a,b)=figure('keptbit','One delay misses how the record is stored')
for ax,names in [(a,[('fresh','Fresh partner',blue),('reuse','Same partner',orange),
                    ('copied','Copied after each step',green)]),
                 (b,[('fresh','Fresh partner',blue),('equilibrium gate','Thermal gate',green),
                     ('closed gate','Initially closed gate',orange)])]:
    for name,label,col in names:
        pts=[x for x in data if x['case']==name]
        ax.plot([x['steps'] for x in pts],[x['correct'] for x in pts],'o-',ms=3,c=col,label=label)
    ax.set(xlabel='Delay in contact intervals',ylabel='Probability of a correct answer',ylim=(.48,.96))
    ax.legend(fontsize=8,loc='upper right')
finish(fig,'keptbit')
