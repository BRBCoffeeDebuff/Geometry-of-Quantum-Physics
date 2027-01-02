"""Adjacent-charge storage. Dyadic enclosures, then independent optical checks."""
from math import isqrt
from common import np,save,figure,finish,blue,orange,green,gray

name="neighborchain"
scale=2**128


class I:
    """Real closed interval with outward rounding on scale**(-1)."""
    def __init__(self,l,h=None):
        self.l=l
        self.h=l if h is None else h
        assert type(l)==int and type(self.h)==int and l<=self.h

    def __neg__(self):
        return I(-self.h,-self.l)

    def __add__(self,x):
        if isinstance(x,Z):
            return x+self
        x=iv(x)
        return I(self.l+x.l,self.h+x.h)

    __radd__=__add__

    def __sub__(self,x):
        return self+(-x)

    def __rsub__(self,x):
        return x+(-self)

    def __mul__(self,x):
        if isinstance(x,Z):
            return x*self
        x=iv(x)
        p=(self.l*x.l,self.l*x.h,self.h*x.l,self.h*x.h)
        return I(min(p)//scale,-(-max(p)//scale))

    __rmul__=__mul__

    def __truediv__(self,x):
        x=iv(x)
        if x.h<0:
            return (-self)/(-x)
        assert x.l>0
        return self*I(scale**2//x.h,-(-scale**2//x.l))

    def __rtruediv__(self,x):
        return iv(x)/self

    def sqrt(self):
        assert self.l>=0
        return I(isqrt(scale*self.l),isqrt(scale*self.h)+1)

    def __repr__(self):
        return f"[{self.l/scale:.12g},{self.h/scale:.12g}]"


def iv(x):
    if isinstance(x,I):
        return x
    assert type(x)==int
    return I(x*scale)


def span(x,y):
    return I(x.l,y.h)


def certify(x,a,b):
    assert x.l>int(a)*scale//10**6 and x.h*10**6<b*scale,(x,a,b)


class Z:
    def __init__(self,x,y=0):
        self.x=iv(x)
        self.y=iv(y)

    def bar(self):
        return Z(self.x,-self.y)

    def n2(self):
        return self.x*self.x+self.y*self.y

    def __neg__(self):
        return Z(-self.x,-self.y)

    def __add__(self,y):
        if isinstance(y,Z):
            return Z(self.x+y.x,self.y+y.y)
        return Z(self.x+y,self.y)

    __radd__=__add__

    def __sub__(self,y):
        return self+(-y)

    def __rsub__(self,y):
        return y+(-self)

    def __mul__(self,y):
        if isinstance(y,Z):
            return Z(self.x*y.x-self.y*y.y,self.x*y.y+self.y*y.x)
        return Z(self.x*y,self.y*y)

    __rmul__=__mul__

    def __truediv__(self,y):
        if isinstance(y,Z):
            return (self*y.bar())/y.n2()
        return Z(self.x/y,self.y/y)


def series(x,step,first):
    # First 38 terms, |x|<1. The omitted magnitude is <2/38!.
    assert max(abs(x.l),abs(x.h))<scale
    s=v=first
    for i in range(1,38):
        v=v*step*x/i
        s=s+v
    return s+I(-1,1)


def rot(x):
    # Complex exponential via two real Taylor recurrences.
    assert max(abs(x.l),abs(x.h))<scale
    a,b=iv(1),iv(0)
    ca,sb=iv(1),x
    b=x
    for i in range(2,39,2):
        ca=-ca*x*x/(i*(i-1))
        sb=-sb*x*x/(i*(i+1))
        a,b=a+ca,b+sb
    return Z(a+I(-1,1),b+I(-1,1))


l2=sum(iv(2)/((2*k+1)*3**(2*k+1)) for k in range(45))+I(0,1)
unit=iv(1)
rt3=iv(3).sqrt()
angle=l2/rt3
w=Z(-unit/2,rt3/2)
g=rot(angle)/2
beta=unit/4+2*(g*g*g).x
c=1/(8*beta.sqrt())
F=[[([Z(1),w.bar(),w][(i*j)%3])/rt3 for j in range(3)] for i in range(3)]
ir=range(3)
mat=lambda f:[[f(i,j) for j in ir] for i in ir]
adj=lambda A:mat(lambda i,j:A[j][i].bar())
mul=lambda A,B:mat(lambda i,j:sum(A[i][k]*B[k][j] for k in ir))
outer=lambda a:mat(lambda i,j:a[i]*a[j].bar())
sub=lambda A,B:mat(lambda i,j:A[i][j]-B[i][j])
inner=lambda A,B:sum((A[i][j].bar()*B[i][j]).x for i in ir for j in ir)
vm=lambda A,b:[sum(A[i][j]*b[j] for j in ir) for i in ir]
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
records=[]


def triple(t,s):
    return [unit/3-2*t,unit/3+(1+s)*t,unit/3+(1-s)*t]


def solve_radius(level,s):
    # Reciprocal sum is strictly increasing on this ray.
    def one(value,lower):
        l,r=0,scale//6-100
        for _ in range(88):
            mid=(l+r)//2
            x=sum(1/v for v in triple(I(mid),s))
            left=(x.h<value) if lower else (x.l<value)
            if left:
                l=mid
            else:
                r=mid
        return l if lower else r
    return I(one(level.l,True),one(level.h,False))


def matrix(v,z):
    def entry(i,j):
        if i==j:
            return Z((1-v[i])/2)
        return v[3-i-j]*(z if (j-i)%3==1 else z.bar())
    return mat(entry)


def quadratic(v,D):
    # Compute the second degree coefficient by minimizing over x,y,-x-y.
    G=matrix(v,g)
    a=[G[i][i].x for i in ir]
    b=[D[i][i].x for i in ir]
    A=mat(lambda i,j:2*G[i][j].n2()-a[i]*a[j])
    B=mat(lambda i,j:4*(G[i][j].bar()*D[i][j]).x-a[i]*b[j]-b[i]*a[j])
    C=mat(lambda i,j:2*D[i][j].n2()-b[i]*b[j])
    def block(i,j):
        return A[i][j]-A[i][2]-A[2][j]+A[2][2]
    r=vm(B,v)
    x,y=r[0]-r[2],r[1]-r[2]
    u,a,t=block(0,0),block(0,1),block(1,1)
    det=u*t-a*a
    assert det.l>0 and u.l>0
    return 2*(dot(v,vm(C,v))-(t*x*x+u*y*y-2*a*x*y)/det)/(v[0]*v[1]*v[2])


def limit(f,central=False):
    e=series(-f*l2,1,unit)*rot(f*angle)
    level=3+8*(unit/4+2*(e*e*e).x)/(4*e.n2()-1)
    s=iv(5)/4
    t=solve_radius(level,s)
    v=triple(t,s)
    H=mul(mul(adj(F),matrix(v,e)),F)
    # Kernel vector from first two rows. The third row vanishes on
    # this vector by the exact determinant condition defining t.
    k=[H[0][i-2]*H[1][i-1]-H[0][i-1]*H[1][i-2] for i in ir]
    q=[H[i][i].x for i in ir]
    lengths=[k[i].n2()*q[i] for i in ir]
    x=(lengths[0]+lengths[1]-lengths[2])/(2*lengths[0])
    y2=lengths[1]/lengths[0]-x*x
    y=y2.sqrt()
    assert y.l>0
    def vector(sign):
        b=q[0].sqrt()
        z0=b*k[0].bar()
        z1=-z0*Z(x,sign*y)
        return [Z(b),z1/k[1].bar(),(-z0-z1)/k[2].bar()]
    a,b=outer(vector(1)),outer(vector(-1))
    E=sub(a,b)
    den=inner(E,E)
    p=inner(sub(H,b),E)/den
    if p.h<scale//2:
        p=1-p
        E=sub(b,a)
    assert p.l>scale//2
    if central:
        W=mul(mul(F,E),adj(F))
        eta=1/(2*l2*(1-f))
        w0=rot(-angle/2)/iv(2).sqrt()
        def entry(i,j):
            d=p*(1-p)*W[i][j]*eta
            if i==j:
                return -d
            a=(1-3*v[3-i-j])*c
            if (j-i)%3==1:
                return a*w0-d*g/e
            return a*w0.bar()-d*g.bar()/e.bar()
        K=quadratic(v,mat(entry))
        a,b,_=triple(solve_radius(level,iv(0)),iv(0))
        K0=(a-b)*(a-b)*(1-4*b*beta)/(8*a*b*beta)
        print("K,K0,p",K,K0,p,flush=True)
        certify(K,154162,154163)
        certify(K0,285035,285036)
        certify(p,677575,677576)
        return K,K0
    return [p,v[0],y,den]


def box():
    limit(iv(3)/4,True)
    def cover(a,b,k):
        f=span(iv(a)/k,iv(b)/k)
        try:
            p,v,y,den=limit(f)
            certify(p,650000,710000)
            certify(v,120000,140000)
            assert min(y.l,den.l)>0
        except (AssertionError,ValueError):
            if k>10**8:
                raise
            cover(2*a,2*a+1,2*k)
            cover(2*a+1,2*b,2*k)
            return
        records.append(dict(a=a,b=b,divisor=k,p_lo=p.l*10**6//scale,p_hi=-(-p.h*10**6//scale),
                            min_weight_lo=v.l*10**6//scale,min_weight_hi=-(-v.h*10**6//scale),
                            altitude_lo=y.l*10**6//scale,chord2_lo=den.l*10**6//scale))
    for i in range(746,756):
        cover(i,i+1,1000)
    print(len(records),max(r["divisor"] for r in records),flush=True)
    save(name+"-boxes",records)


box()

# Numerical tests at finite powers use floating point arithmetic. They do
# not rely on the enclosure or its predicted value as a measured response.
from scipy.stats import poisson,binom
from scipy.optimize import root

w0=np.exp(2j*np.pi/3)
omega=np.arange(3)
basis=w0**(-np.outer(omega,omega))/np.sqrt(3)
o=np.ones(3)/3
f=.75
data,first,perf,precision=[],[],[],[]
zdiag=lambda a:a.conj().T
norm=np.linalg.norm
maximum=lambda a:np.max(abs(a))


def moments(mu,alpha):
    h=2*np.log(2)/(3*mu)
    u=h/(1-h)
    m1=alpha+u
    m2=alpha**2+2*alpha*u+u+2*u**2
    m3=alpha**3+3*alpha**2*u+3*alpha*(u+2*u**2)+u+6*u**2+6*u**3
    k=np.arange(2000)
    target_2000=(h**k@(alpha+k)**2)/(h**k@(alpha+k))
    return m2/m1,3*mu*(m3/m2-m2/m1),target_2000


def config(mu,R):
    p=mu/(R+mu)
    lam=-.5*np.log1p(-3*p*(1-p))
    z=1+p*(w0-1)
    lz=-lam+1j*np.angle(z)
    nu=np.log(2)/lam
    L=int(np.ceil(nu))-1
    b,coef,cut=moments(mu,nu-L)
    return nu,L,b,coef,cut,z,lz


def circle(g):
    C=np.eye(3,dtype=complex)
    C[omega,(omega+1)%3]=g
    C[(omega+1)%3,omega]=np.conj(g)
    return C


def rank_one(e,phases):
    q=np.real(np.diag(zdiag(basis)@circle(e)@basis))/3
    a=basis@(np.sqrt(q)*np.exp(1j*np.r_[0,phases]))
    return np.outer(a,a.conj())


def solve_window(mu,R):
    nu,L,b,coef,cut,z,lz=config(mu,R)
    h=2*np.log(2)/(3*mu)
    N0=nu-b
    g0=np.exp(N0*lz)
    eig,U=np.linalg.eigh(circle(g0))
    r=-np.sqrt(eig)
    r[-1]*=-1
    Z=(U*r)@zdiag(U)
    axis=np.array([-2.,2.25,-.25])
    a=int(np.ceil(.746*nu))
    end=int(np.floor(.756*nu))
    n0=N0
    # Starting points for nonlinear root finding only. Check every equation.
    x=np.array([.103,.678,-.984,1.117,1.686,-1.069])
    car=badcar=0.
    loads=np.zeros(end-a+1)
    complete=err=length=0.
    large=[]
    for n in range(a,end):
        e=np.exp(n*lz)
        J=circle(g0/e)
        V=circle(g0/(e*z))
        def constraint(x):
            p=x[1]
            X=p*rank_one(e,x[2:4])*J+(1-p)*rank_one(e*z,x[4:])*V
            diff=X-Z@np.diag(o+axis*x[0])@Z
            q=(zdiag(basis)@diff@basis)[omega,(omega+1)%3]
            return np.r_[q.real,q.imag]
        x=root(constraint,x,tol=1.e-11).x
        p=x[1]
        A=rank_one(e,x[2:4])
        B=rank_one(e*z,x[4:])
        target=Z@np.diag(o+axis*x[0])@Z
        err=max(err,maximum(p*A*J+(1-p)*B*V-target))
        assert min(o+axis*x[0])>0 and 0<p<1
        for signal,S in [(e,A),(e*z,B)]:
            Y=sum(np.roll(S,(j,j),axis=(0,1)) for j in omega)
            complete=max(complete,maximum(Y-circle(signal)))
        rho=(N0-n)*f/((n+1)*(1-f))
        slope=(1-p)/p/rho
        assigned=1-car
        car=assigned*slope
        loads[n-a]+=assigned
        loads[n-a+1]+=car
        badcar=(1-badcar)*p/(1-p)/rho if abs(badcar)<10 else badcar
        large.append((assigned,car,badcar))
        if n in [a,a+1,a+2,int(np.rint(f*nu)),end-2,end-1]:
            first.append(dict(mu=mu,R=R,early=n,edge=n-a,p=p,slope=slope,lower=assigned,
                              upper=car,inverted_control=badcar))
        if n==int(np.rint(f*nu)):
            for k in [3,128,500,900,2048]:
                N=L-k
                if N<=n+1:
                    continue
                t=nu-N
                m=p/(p+(1-p)*(N-n)/(N0-n))
                g=np.exp(N*lz)
                X=m*A*circle(g/e)+(1-m)*B*circle(g/(e*z))
                # Direct late KKT conditions in two independent coordinates.
                def meter(d):
                    weights=o+axis*x[0]+np.r_[d,-sum(d)]
                    assert min(weights)>0
                    D=np.sqrt(weights)
                    vals,Q=np.linalg.eigh(D[:,None]*X*D[None,:])
                    s=-np.sqrt(vals)
                    s[-1]*=-1
                    h0=abs(Q)**2@s
                    return (h0/weights)[:2]-h0[2]/weights[2],sum(h0*h0/weights)
                fit=root(lambda d:meter(d)[0],np.zeros(2),tol=1.e-11)
                grad,cost=meter(fit.x)
                assert maximum(grad)<1.e-9
                ss=np.sqrt(np.linalg.eigvalsh(circle(g)))
                joint=(ss[2]-ss[1]-ss[0])**2/9
                perf.append(dict(mu=mu,R=R,n=n,k=k,m=m,actual=R*(cost/joint-1),
                                 theory=3*mu*.154162760398*(t-b)**2/t))
    loads[-1]+=1-car
    good=np.array(large)
    assert good[:,:2].min()>=0 and good[:,:2].max()<=1
    assert good[0,2]>1.
    assert max(err,complete,maximum(loads-1))<1.e-9
    # Cost of outside numbers if a uniform guess is used.
    mt=f*(mu+R)
    outside=poisson.cdf(a-1,mt)+poisson.sf(end-1,mt)
    data.append(dict(mu=mu,R=R,nu=nu,left=a,right=end,b=b,cutoff2000=cut,
                     limit=.154162760398*coef,recorded=.285035562766*coef,
                     first_inverted=good[0,2],smallest=good[:,:2].min(),biggest_upper=good[:,1].max(),
                     gram=err,complete=complete,loads=maximum(loads-1),last_guess=1-car,
                     tail_mass_upper=outside,tail_error_upper=outside/3))
    print(R,b,cut,err,good[0,2],outside,flush=True)


for R in [16384,32768,65536,131072]:
    solve_window(.463,R)


def rate(x,m):
    return x*np.log(x/m)+m-x


for mu in [.4622,.4625,.463,.47,.50]:
    h=2*np.log(2)/(3*mu)
    u=1/h
    cost=rate(1,u)
    for x,mean,kind,side in [(.746,.75*u,"early low",-1),(.756,.75*u,"early high",1),
                              (1.006,u,"total high",1)]:
        bound=rate(x,mean) if (x-mean)*side>0 else 0.
        precision.append(dict(mu=mu,h=h,event=kind,rate=bound,joint_rate=cost,
                              margin=bound-cost,adequate=int(bound>cost)))
for tag,rows in [("-data",data),("-allocations",first),("-checks",perf),("-tails",precision)]:
    save(name+tag,rows)

fig,(ax,bx)=figure(name,"Using both sides of each early photon number",(10.8,4.1))
ax.set_xlim(-.5,6.6)
lo,up=1.,0.
for n in range(7):
    lo=1-up
    ax.bar(n,up,bottom=lo,color=orange,width=.65,label="Used with previous" if n==0 else None)
    ax.bar(n,lo,color=green,width=.65,label="Used with next" if n==0 else None)
    up=lo*(1-.677575262079)/.677575262079
ax.set_xlabel("Early number measured from start of window")
ax.set_ylim(0,1.23)
ax.legend(loc="upper center",ncol=2,fontsize=9)
ax.set_ylabel("Fraction available for each pairing")
xs=np.linspace(.46211,.463,160)
sg=2*np.log(2)/(3*xs)
u=1/sg
for level,color,label in [(.154162760398,green,"Adjacent numbers"),
                          (.285035562766,blue,"Recorded early count")]:
    vals=[level*moments(mu,.5)[1] for mu in xs]
    bx.semilogy(xs,vals,color=color,label=label,lw=2)
bx.set_ylabel("Leading relative excess × reference mean")
bx.set_xlabel("Mean signal count")
bx.set_xticks([.4622,.4624,.4626,.4628,.463])
bx.ticklabel_format(axis="x",style="plain",useOffset=False)
bx.legend(fontsize=9)
bx.grid(alpha=.18)
finish(fig,name)
