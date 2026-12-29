"""Test a local blank/first-mark calibration without using parity as a probability."""
from math import pi,exp,factorial,log,ceil
from decimal import Decimal,localcontext
import numpy as np
from scipy.special import roots_laguerre
from common import save
from rays import extend,propagate,special

f=np.longdouble
two=f(2)
rt=np.sqrt(two)
signed=np.array([.5,.25,-.01,.26])


def stencil(step):
    # 8th-order second derivative on each real coordinate, plus identity.
    u=np.array([-1/560,8/315,-1/5,8/5,-205/72,8/5,-1/5,8/315,-1/560],dtype=f)
    u[4]=-sum(u[j] for j in range(9) if j!=4)
    a=np.arange(-4,5,dtype=f)*step
    return np.r_[0,a,1j*a],np.r_[1,u/(4*step**2),u/(4*step**2)]


def differentiated(name,phi,theta,step):
    z,w=stencil(f(step))
    x=(z[:,None]+z[None,:])/rt
    y=(z[:,None]-z[None,:])/rt
    t=abs(x)**2
    if name=="signed":
        q=sum(f(c)*t**j/factorial(j) for j,c in enumerate(signed))
        pulse=0.
    else:
        q=(1+t**2/2)/2
        if name!="mixture":
            q+=(np.exp(-1j*f(theta))*x*x).real/rt
        pulse=np.exp(1j*f(phi))
    Q=q*np.exp(-t-abs(y-pulse)**2)
    return float(w@Q@w)


def two_paths(name,phi,theta):
    U=np.array([[1,1],[1,-1]],float)/np.sqrt(2)
    if name=="signed":
        return signed[2]*abs(propagate(U,(2,0),2))**2
    x=propagate(U,(2,0),2)*np.exp(1j*theta)
    y=propagate(U,(0,2),2)*np.exp(2j*phi)/np.sqrt(2)
    return exp(-1)/2*((abs(x)**2+abs(y)**2) if name=="mixture" else abs(x+y)**2)


def signal():
    rows,mesh=[],[]
    for name,phi,theta in [("plus",0,0),("mixture",0,0),("opposite",0,pi),
                            ("complex",.61,-.37),("signed",0,0)]:
        target=two_paths(name,phi,theta)
        for step in [.4,.2,.1,.05,.025,.0125,.00625,.003125]:
            p=differentiated(name,phi,theta,step)
            mesh.append(dict(label=name,step=step,value=p,error=abs(p-target)))
        p=differentiated(name,phi,theta,.025)
        assert abs(p-target)<1e-8
        rows.append(dict(label=name,wave_phase=phi,signal_phase=theta,
                         derivative=p,paths=target))
    save("screen-data",rows)
    save("screen-mesh",mesh)
    p,q=[v["paths"] for v in rows[:2]]
    margin=(q-p)/2-.002
    n=ceil(log(100)/(2*margin**2))
    save("screen-test",[dict(superposition=p,mixture=q,midpoint=(p+q)/2,
                             launches=n,bias=.002,risk=exp(-2*n*margin**2))])


def local():
    grid=[]
    for t in [0,.1,.5,1,2,3,4,6,10,20]:
        p0=exp(-t)*sum(h*t**j/factorial(j) for j,h in enumerate(signed))
        p1=exp(-t)*(signed[0]*t+sum(signed[j]*t**(j-1)*(j-t)**2/factorial(j)
                                    for j in range(1,4)))
        assert min(p0,p1,1-p0-p1)>=0
        grid.append(dict(radius_squared=t,blank=p0,first=p1,other=1-p0-p1))
    save("screen-local",grid)
    jitter=[]
    for v in [.0001,.001,.005,.01,.02,.05,.1,.2,.5,1]:
        # Gamma integral of each number term with a translated Gaussian.
        scale=v/(1+v)
        b=1/(v*(1+v))
        exact=sum(h*scale**j*(scale**2/2+j*scale*b+j*(j-1)*b*b/4)
                  for j,h in enumerate(signed))/(1+v)
        a=1-1/v
        # Independent integration by parts: evaluate curvature of the Gaussian test.
        for nodes in [1,2,3,6,12]:
            x,w=roots_laguerre(nodes)
            t=scale*x
            g=sum(c*t**i/factorial(i) for i,c in enumerate(signed))/(1+v)
            value=w@(g*(.5*a*a+a*t/v**2+t*t/(4*v**4)))
            jitter.append(dict(variance=v,nodes=nodes,probability=exact,
                               integrated=value,abs_error=abs(value-exact)))
        if v>=.001:
            assert abs(value-exact)<1e-8
        # Integrate the original signed polynomial by exact monomial moments at 40 digits.
        with localcontext() as ctx:
            ctx.prec=40
            vv=Decimal(str(v))
            aa=1-1/vv
            hi=sum(Decimal(str(h))*k*factorial(j+i)*(vv/(1+vv))**(j+i)
                   /factorial(j)/(1+vv)
                   for j,h in enumerate(signed)
                   for i,k in enumerate([aa*aa/2,aa/vv**2,1/(4*vv**4)]))
            assert abs(float(hi)-exact)<1e-12
            jitter.append(dict(variance=v,nodes="moments40",probability=exact,
                               integrated=float(hi),abs_error=abs(float(hi)-exact)))
    save("screen-jitter",jitter)


def many():
    B=special()
    # Four independent one-mark sources replace the four-mark source.
    T=np.column_stack([B[:,:3],np.repeat(B[:,3:]/2,4,axis=1)])
    U=extend(T)
    H=extend(B)
    trace=[]
    for x,y in [(0,0),(1,0),(1j,0),(.37+.25j,-.81j)]:
        ans=base=0j
        for i in range(3):
            for j in range(3-i):
                w=2-i-j
                weight=x**i*y**j/np.sqrt(factorial(i)*factorial(j)*factorial(w))
                ans+=weight*propagate(U,(i,j,w,1,1,1,1),6)
                base+=weight*propagate(H,(i,j,w,4),6)
        norm=exp(-1-abs(x)**2-abs(y)**2)
        t=norm*abs(ans)**2
        old=norm*abs(base)**2
        predicted=norm*abs(1+x*x+y*y)**2/216*(24/256)
        assert abs(t-predicted)+abs(t-old*24/256)<1e-9
        trace.append(dict(x_real=x.real,x_imag=x.imag,y_real=y.real,y_imag=y.imag,
                          ports=len(U),four_singles=t,one_four=old,formula=predicted))
    save("screen-many",trace)
    save("screen-cost",[dict(q=n,penalty=factorial(n)/n**n,
                            independent_required=n**n/factorial(n))
                        for n in [1,2,3,4,5,8,10,12,16,24,32,48]])


if __name__=="__main__":
    signal()
    local()
    many()
