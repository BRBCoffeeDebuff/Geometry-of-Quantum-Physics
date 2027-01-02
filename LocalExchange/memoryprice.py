"""Late-count variance and an independent perturbation check of the converse."""
from math import cos,sin,sqrt,log,pi
from scipy.optimize import brentq,root
from common import np,save,figure,finish,blue,orange,green,gray

name="memoryprice"
seed=83003
rng=np.random.default_rng(seed)
idx=np.arange(3)
o=np.ones(3)/3
phi=log(2)/sqrt(3)
beta=(1+cos(3*phi))/4
cc=1/(8*sqrt(beta))
P=np.array([[1.,0],[0.,1.],[-1.,-1.]])
dag=lambda A:A.conj().T
tr=lambda A:np.trace(A).real
peak=lambda A:np.max(abs(A))
norm=np.linalg.norm
random=lambda: rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
data,slacks,checks,stress=[],[],[],[]


def C(z):
    H=np.eye(3,dtype=complex)
    H[idx,(idx+1)%3]=z
    H[(idx+1)%3,idx]=np.conj(z)
    return H


def Z(x):
    g=.5*sqrt(1+x)*np.exp(1j*(phi-log(1+x)/(2*sqrt(3))))
    eig,U=np.linalg.eigh(C(g))
    s=-np.sqrt(eig)
    s[-1]*=-1
    return (U*s)@dag(U),g


def base(v,e):
    Q=np.diag((1-v)/2+0j)
    Q[idx,(idx+1)%3]=e*np.roll(v,1)
    Q[(idx+1)%3,idx]=np.conj(e)*np.roll(v,1)
    return Q


def coeff(v):
    F=sum(1/v)
    U=sum(v*np.roll(v,1))
    return (F-9)/(16*beta)-(F+6-27/F-4/U)/8


def boundary(f,angle):
    e=2**(-f)*np.exp(1j*phi*f)
    d=cos(angle)*np.array([-2.,1,1])/sqrt(6)+sin(angle)*np.array([0.,1,-1])/sqrt(2)
    r=brentq(lambda r:np.linalg.eigvalsh(base(o+r*d,e))[0],0,min(-o[d<0]/d[d<0]),xtol=1.e-15)
    return o+r*d,e


def verify_dual():
    for x in [.2,.04,.008,.001,.0001,.00001]:
        L,g=Z(x)
        l=tr(L)/3
        trace=1-3*l*l
        product=l*np.linalg.det(L).real
        slack=[np.outer(L[:,i],L[:,i].conj())-l*L for i in idx]
        eig=np.array([np.linalg.eigvalsh(S) for S in slack])
        ident=max(peak(eig[:,0]),peak(eig[:,1:].sum(axis=1)-trace),
                  peak(eig[:,1]*eig[:,2]-product),max(peak(slack[i][:,i]) for i in idx))
        for j in range(64):
            # Deliberately nonoptimal splitting of a branch.
            Y=random()
            if j>31:
                Y=Y*.01+np.eye(3)
            A=dag(Y)@Y
            loss=sum(tr(slack[i]@np.outer(Y[i].conj(),Y[i])) for i in idx)
            actual=norm((Y@L).diagonal())**2-l*tr(L@A)
            off=norm(A-np.diag(A.diagonal()))
            lower=product/trace*off**2/(2*tr(A))
            assert actual>=lower-1.e-11 and max(abs(actual-loss),ident)<1.e-8
            slacks.append(dict(seed=seed,x=x,case=j,slack=loss,computed=actual,bound=lower,
                               identity=ident,small_eigen=eig[0,1],small_over_x=eig[0,1]/x))


def form(v,G,W):
    # Quadratic coefficient of the factored root gap minimized over
    # both independent first variations of the spectral weights.
    d=G.diagonal().real
    b=W.diagonal().real
    A0=2*abs(G)**2-np.outer(d,d)
    A1=4*(G.conj()*W).real-np.outer(b,d)-np.outer(d,b)
    A2=2*abs(W)**2-np.outer(b,b)
    r=P.T@A1@v
    D=v@A2@v-r@np.linalg.solve(P.T@A0@P,r)
    return D/(32*np.prod(v)*beta)


def cost(X,v):
    # Optimize by the two independent score differences, then read
    # the actual diagonal of the final amplitude matrix.
    def calc(y):
        p=v+P@y
        q=np.sqrt(p)
        e,U=np.linalg.eigh(X*q[:,None]*q[None,:])
        s=-np.sqrt(e)
        s[-1]*=-1
        h=(abs(U)**2)@s
        return P.T@(h/p),np.sum(h*h/p),s.sum()
    fit=root(lambda y:calc(y)[0],np.zeros(2),tol=1.e-12)
    scores,err,d=calc(fit.x)
    assert peak(scores)<1.e-10 and d>0
    return err


def probe(f,angle):
    v,e=boundary(f,angle)
    early=base(v,e)
    L,g=Z(0.)
    mask=C(g/e)
    G=early*mask
    inv=np.linalg.inv(L)
    def target(x):
        B,z=Z(x)
        return (B@np.diag(v)@B)/C(z/e)
    def gamma(W):
        return .5*tr(inv@(W*mask))
    eps=.0001
    T=(target(-2*eps)-8*target(-eps)+8*target(eps)-target(2*eps))/(12*eps)
    K=coeff(v)
    Q=lambda M:form(v,G,M*mask)
    assert max(abs(Q(T)-cc*cc*K),abs(gamma(T)),peak(G-L@np.diag(v)@L))<1.e-8
    eig,U=np.linalg.eigh(early)
    N=np.outer(U[:,0],U[:,0].conj())
    def tangent(A):
        A=(A+dag(A))/2
        A-=tr(N@A)*N
        return A-early*tr(A)
    H=tangent(random())
    while abs(gamma(H))<.1:
        H=tangent(random())
    # A rank-two path with first derivative W. Remove the
    # strong, order-one penalty but allow general complex directions.
    root0=np.sqrt(eig[1:,None])*dag(U)[1:]
    proj=np.eye(3)-N
    def factor(W):
        F=np.linalg.pinv(dag(root0))@W@(N+.5*proj)
        assert peak(dag(F)@root0+dag(root0)@F-W)<1.e-9
        return F
    terms=np.array([.7,1.7,2.7,3.7])
    weights=.72**np.arange(4)
    b=(weights@terms**2)/(weights@terms)
    floor=cc*cc*K*sum(weights*terms*(terms-b)**2)
    for j in range(12):
        W=tangent(random())
        W-=gamma(W)/gamma(H)*H
        W*=.25/norm(W)
        A=factor(W)
        price=sum(w*t*Q(W-t*T) for t,w in zip(terms,weights))
        centered=floor+sum(weights*terms)*Q(W-b*T)
        assert price>=floor-1.e-9 and abs(price-centered)<1.e-8 and abs(gamma(W))<1.e-9
        for r in [.001,.0001,.00001]:
            R=root0+r*A
            M=dag(R)@R/tr(dag(R)@R)
            exact=0.
            for t,w0 in zip(terms,weights):
                B,z=Z(r*t)
                l=tr(B)/3
                X=M*C(z/e)
                loss=cost(X,v)-l*tr(np.linalg.solve(B,X))
                assert loss>=-1.e-12
                exact+=w0*loss/r**3
            stress.append(dict(seed=seed,early=f,angle=angle,case=j,step=r,scaled=exact,
                               predicted=price,relative=exact/price-1,finite_floor=floor))
    checks.append(dict(early=f,angle=angle,a=v[0],b=v[1],c=v[2],K=K,
                       quadratic=Q(T),expected=cc**2*K,normal=gamma(T),four_ending_floor=floor))


verify_dual()
for f,angle in [(.25,.45),(.5,0.),(.5,.35),(.5,1.15),(.75,.48)]:
    probe(f,angle)
for r in [.001,.0001,.00001]:
    print("step",r,max(abs(q["relative"]) for q in stress if q["step"]==r))

for mu,f in [(.5,.5),(.75,.75),(1.,.25)]:
    v,e=boundary(f,0.)
    K=coeff(v)
    h=2*log(2)/(3*mu)
    for alpha in [0.,.25,.50,.75,1.]:
        k=np.arange(2000)
        u=k+alpha
        s1,s2,s3=[h**k@u**i for i in [1,2,3]]
        target=s2/s1
        upper=3*mu*K*(s3-s2**2/s1)/s2
        prev=0.
        for count in [2,3,4,6,8,12,16,24,32,48,64,96,128,192,256,512,1024]:
            d=u[:count]
            v=h**k[:count]*d
            b=(v@d)/v.sum()
            common=3*mu*K/s2
            lower=common*(v@(d-b)**2)
            future=common*(v@(d-d)**2)
            assert prev-1.e-10<=lower<=upper+1.e-10
            prev=lower
            data.append(dict(mu=mu,early=f,alpha=alpha,endings=count,target=target,center=b,
                             converse=lower,achieved=upper,threshold=common*s3,
                             future_control=future))
        assert abs(upper-prev)<1.e-10

for suffix,rows in [("-data",data),("-slacks",slacks),("-checks",checks),("-stress",stress)]:
    save(name+suffix,rows)

fig,(a,b)=figure(name,"What it costs to prepare for several possible endings",(10.8,4.1))
for mu,col in [(.5,blue),(.75,orange),(1.,green)]:
    rows=[r for r in data if r["mu"]==mu and r["alpha"]==.5]
    a.semilogx([r["endings"] for r in rows],[r["converse"]/r["achieved"] for r in rows],
               color=col,marker="o",ms=3,label=f"Signal mean {mu:g}")
a.set_xlabel("Number of endings used in the lower bound")
a.set_ylabel("Fraction of achievable penalty proved")
a.set_ylim(-.04,1.06)
a.legend(loc="lower right",fontsize=9)
a.grid(alpha=.16)
rows=[r for r in data if r["mu"]==.5 and r["alpha"]==.5]
r=rows[-1]
x=np.linspace(-7,58,220)
h=2*log(2)/(3*.5)
k=np.arange(1200)+.5
y=np.array([(h**(k-.5)*k)@(k-b0)**2 for b0 in x])
y*=r["threshold"]/((h**(k-.5))@k**3)
b.plot(x,y,color=blue,lw=2)
b.scatter([0,r["target"]],[r["threshold"],r["achieved"]],color=[orange,green],zorder=3)
b.annotate("At threshold",(0,r["threshold"]),xytext=(7,4),textcoords="offset points")
b.annotate("Best target",(r["target"],r["achieved"]),xytext=(10,4),textcoords="offset points")
b.axhline(0,color=gray,ls="--")
b.text(2,.14,"If the ending were known in advance",fontsize=9,color=gray)
b.set_xlabel("Target shortfall from threshold (photons)")
b.set_ylabel("Leading relative penalty × reference mean")
b.set_ylim(-.15,5.2)
finish(fig,name)
