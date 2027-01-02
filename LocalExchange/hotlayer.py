"""90L. Passive saturable uptake, thermal release and a single comparator."""
from itertools import product
from math import pi,sqrt
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from common import np, figure, save, finish, blue, green, orange, gray

name = "hotlayer"
rng = np.random.default_rng(90012)
a,g,H = .01,.002,9.4
S = 4.125e-9
tol = 1e-9
design,words,ode,controls,law,ledger,paths = [],[],[],[],[],[],[]


def step(p,x,h,dt=1.,a=a,g=g,linear=False):
    # x = layer loading, h = thermometer energy in units S
    r = (1.+(0 if linear else p))/a
    y = p/(a*r)
    v = np.exp(-dt*r)
    z = np.exp(-dt*g)
    x1 = y+(x-y)*v
    h1 = h*z+y*(-np.expm1(-g*dt))/g+(x-y)*(z-v)/(r-g)
    released = y*dt+(x-y)*(-np.expm1(-r*dt))/r
    # transmitted flux integrates p*x in the saturable case.
    through = 0.*p if linear else p*released
    bath = released-h1+h
    balance = dt*p-through-bath-(h1-h)-a*(x1-x)
    return x1,h1,through,bath,balance


def gate(p,x0=0.,h0=0.,**kwargs):
    x,h = x0,h0
    maxi = h
    path = []
    err = 0.
    for k in range(p.shape[-1]):
        x,h,q,l,w = step(p[...,k],x,h,**kwargs)
        maxi = np.maximum(maxi,h)
        err = max(err,np.max(abs(w)/(1+p.sum(axis=-1))))
        path.append(h)
    assert err<tol
    return np.array(path),maxi,err


# Independent optical construction via the positive square root and SU(2).
angles = np.exp(2j*pi*np.arange(3)/3)
U = np.array([[1,z*s] for z in angles for s in (1,-1)])/sqrt(2)
U = np.vstack((U,sqrt(.33)*np.eye(2)))
bset = np.array(list(product((0,1),repeat=8)))
r0 = np.stack((U[:,1],-U[:,0]))/np.linalg.norm(U,axis=1)
Glist = [np.eye(2),np.array([[1,.9],[.9,1]]),np.array([[1,.9999],[.9999,1]]),
         np.array([[.73,.21+.55j],[.21-.55j,1.35]])]
b = .0001
D = (1-(1-b)*(1-.33*.7))**2
C = b*(1-(1-b)*.3**2)
target = []
for j in range(4):
    e,double = (.33*.7,D) if j==3 else (.7,C)
    none = (1-b)**2*(1-e)**2
    target.append([none,(1-none-double)/2,(1-none-double)/2,double])
target = np.array(target)
prior = target[np.arange(4),bset[:,::2]+2*bset[:,1::2]].prod(axis=1)

for ig,G in enumerate(Glist):
    lam = np.linalg.eigvalsh(G)[0]
    cases = []
    for bits in bset:
        F = np.where(bits[None,:]>0,np.array([[1],[2]])/sqrt(5),r0)*sqrt(lam/16)
        ev,V = np.linalg.eigh(G-F@F.conj().T)
        L = (V*np.sqrt(ev))@V.conj().T
        for rep in range(1000):
            v = rng.normal(size=4)
            u,w = (v[:2]+1j*v[2:])/np.linalg.norm(v)
            K = L@np.array([[u,-w.conjugate()],[w,u.conjugate()]])
            if np.min(abs(U@K)**2)>=100*S:
                break
        else:
            raise ValueError("completion")
        W = np.hstack([F,K])
        assert np.linalg.norm(W@W.conj().T-G)<tol
        cases.append(abs(U@W)**2/S)
    p = np.array(cases)
    cold,_,err = gate(p)
    hot,_,err2 = gate(p,1.,.04)
    # A single low slot bounds every instant, including times between steps.
    ceiling = 9+.04+a+p.min(axis=-1)
    misses = bset==0
    assert np.min(p[~misses])>=100-1e-7 and p[misses].min(axis=1).max()<tol
    assert ceiling[misses].max()<H-.1 and cold[-1][~misses].min()>H+.1
    bits = cold[-1]>H
    assert (bits==bset).all() and ((hot[-1]>H)==bset).all()
    y = bits[:,::2].astype(int)+2*bits[:,1::2]
    for j in range(4):
        for k in range(4):
            total = prior[y[:,j]==k].sum()
            assert abs(total-target[j,k])<tol
            law.append(dict(G=ig,route=j,outcome=k,predicted=target[j,k],thermal=total))
    design.append(dict(G=ig,patterns=len(p),cold_min_hit=cold[-1][bits].min(),
                       hot_max_miss=hot[:,misses].max(),miss_bound=ceiling[misses].max(),
                       worst_balance=max(err,err2)))
    for j,word in enumerate(bits):
        words.append(dict(G=ig,word=j,value="b"+"".join(map(str,word.astype(int))),
                          min_signed_gap=np.min(np.where(word,cold[-1,j]-H,H-hot[-1,j]))))
    for mode,args in [("nominal",{}),("linear",dict(linear=True)),
                      ("rapid_cooling",dict(g=.4)),("slow_release",dict(a=5.))]:
        heat,peak,_ = gate(p,**args)
        code = heat[-1]>H
        controls.append(dict(G=ig,mode=mode,terminal_words=len(np.unique(code,axis=0)),
                             correct_terminal=int((code==bset).all(axis=1).sum())))

for power,x,h in [(0.,1.,.04),(.02,0.,0.),(1.,.3,.2),(100.,0.,.1),(1/S,.2,.01)]:
    ref = np.array(step(power,x,h)[:2])
    sol = solve_ivp(lambda _,y: [(power*(1-y[0])-y[0])/a,y[0]-g*y[1]],
                    (0.,1.),[x,h],method="Radau",rtol=1e-10,atol=1e-12)
    err = max(abs(sol.y[:,-1]-ref))
    assert sol.success and err<1e-7
    ode.append(dict(p=power,x0=x,h0=h,x=ref[0],h=ref[1],error=err))

for power in [0.,25.,100.,200.,1e5]:
    if power and step(power,0.,0.,10.)[1]>H:
        u = brentq(lambda v: step(power,0.,0.,v)[1]-H,0,10)
        x,h,t,bath,bal = step(power,0.,0.,u)
        for omega in [1.,2.]:
            ledger.append(dict(p=power,omega=omega,first=u,input=u*power,through=t,
                       layer=a*x,store=h,bath=bath,captured=u*power-t,action_at_reading=h/omega))
    for j in range(101):
        u = j/10
        x,h,t,bath,bal = step(power,0.,0.,u)
        paths.append(dict(p=power,u=u,x=x,h=h,through=t,bath=bath))

leaks = []
for pos,leak in product(range(10),[0.,.01,.1,.3,.6,1.,10.]):
    p = np.full(10,100.)
    p[pos] = leak
    curve,pk,err = gate(p,1.,.04)
    if leak<=.1:
        assert pk<=9.05+leak+tol and pk<H
    leaks.append(dict(position=pos,leak=leak,terminal=curve[-1],sample_peak=pk,
                      terminal_flag=int(curve[-1]>H)))

for label,R in (("data",design),("words",words),("ode",ode),("controls",controls),
                ("law",law),("ledger",ledger),("path",paths),("leaks",leaks)):
    save(name+"-"+label,R)

fig,(ax,bx) = figure(name,"A saturating layer can recognize one missing interval",(11.,3.95))
for p,c,txt in [(np.full(10,100.),blue,"Ten equally lit windows"),
                (np.r_[np.full(4,1000/9),0,np.full(5,1000/9)],orange,"Same energy, one gap")]:
    v = gate(p)[0]
    ax.plot(np.arange(11),np.r_[0,v],"o-",ms=3,color=c,label=txt)
ax.axhline(H,ls=":",color=gray,label="Heat threshold")
ax.set(title="One store accumulates heat",xlabel="Time in window lengths",ylabel="Heat / S")
ax.legend(fontsize=8,loc="upper left")
x = np.logspace(1.3,5,100)
u = [brentq(lambda dt: step(p,0.,0.,dt)[1]-H,0.,10.) for p in x]
bx.loglog(x,x*u,label="Incident energy",color=orange)
bx.loglog(x,[p*t-step(p,0.,0.,t)[2] for p,t in zip(x,u)],label="Absorbed energy",color=green)
bx.axhline(H,color=gray,ls=":",label="Stored at crossing")
bx.set(title="What does a fixed reading fix?",xlabel="Power / saturation power",ylabel="Energy at first crossing / S")
bx.legend(fontsize=8)
finish(fig,name)
