"""Unresolved real pads. Constructive lower bounds, independent dual search and rational check."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
from fractions import Fraction as Fr
from math import factorial
pi=np.pi
name='widearrival'
def cert():
    # Machin's alternating series certifies the clock enclosure.
    def atan(k,n):
        return sum(Fr((-1)**i,(2*i+1)*k**(2*i+1)) for i in range(n))
    assert 8*atan(5,16)-2*atan(239,5)>Fr('1.570796326')
    assert 8*atan(5,15)-2*atan(239,6)<Fr('1.570796327')
    a,b,g,d=map(Fr,['.50046','.96115','3.775','.35'])
    N=1024
    h=Fr('1.570796327')
    assert h**19/factorial(19)<Fr(1,10**12)
    v=0
    for i in range(N+1):
        x=Fr(i,N);z=x*h
        c=sum((-1)**j*z**(2*j)/factorial(2*j) for j in range(10))
        s=sum((-1)**j*z**(2*j+1)/factorial(2*j+1) for j in range(10))
        v=max(v,(abs(c-a)+Fr('0.000000002'))**2+g*(abs(s-b*x)+Fr('0.000000002'))**2)
    # |F''| <= 2(t^2+(1+a)t^2)+2g((t+b)^2+(1+b)t^2) < 101
    assert 2*h*h*(2+a)+2*g*((h+b)**2+(1+b)*h*h)<101
    v+=Fr(101,8*N*N)+g*b*b*d*d/(g-1)
    assert v<Fr('.410127')
    # Fixed explicit construction on two symmetric frequency pairs. Enclose odd-port direction.
    y,w=Fr('.285'),Fr('.556')
    # Squared output from the cosine and the directly constrained sine part.
    # odd amplitude (d E[xs] + sqrt((E[x²]-d²)w(1-w)) (sin(ty)-y)) / E[x²]
    n=w*y*y+1-w
    K=(n-d*d)*w*(1-w)
    from math import isqrt
    k=Fr(isqrt(K.numerator*10**24//K.denominator),10**12)
    z=y*h
    co=sum((-1)**j*z**(2*j)/factorial(2*j) for j in range(10))-Fr('0.000000002')
    si=sum((-1)**j*z**(2*j+1)/factorial(2*j+1) for j in range(10))-Fr('0.000000002')
    assert co>0 and si>y and k*k<=K
    lo=w*(1-w)*co**2+((d*(w*y*si+1-w)+k*(si-y))/n)**2
    assert lo>Fr('.410109')
    return float(lo),float(v)
def upper(t,d,n):
    x=np.linspace(0,1,n)
    c,s=np.cos(t*x),np.sin(t*x)
    def obj(v):
        a,b,g,h=v
        return h+d*d*g*b*b/(g-1)
    def slack(v):
        a,b,g,h=v
        return h-(c-a)**2-g*(s-b*x)**2
    z=minimize(obj,[.5,np.sin(t),2,.3],constraints={'type':'ineq','fun':slack},
          bounds=[(-1,1),(0,t),(1.00001,2000),(0,2)],method='SLSQP',
          options={'ftol':1.e-12,'maxiter':500})
    a,b,g,h=z.x
    bound=2*t*t*(2+abs(a))+2*g*((t+b)**2+(1+b)*t*t)
    return min(1,z.fun-min(slack(z.x))+bound/(8*(n-1)**2)),a,b,g
def device(t,d,y,w):
    # Work in a basis of two even and two odd modes.
    u=np.array([np.sqrt(w),np.sqrt(1-w)])
    x=u*np.array([y,1.])
    s=u*np.sin(t*np.array([y,1.]))
    n=np.linalg.norm(x)
    norm=np.linalg.norm(s)
    if x@s<=d*norm:
        p=s/norm
    else:
        p=(d*x+np.sqrt(max(0,n*n-d*d))*np.array([x[1],-x[0]]))/(n*n)
    # First even vector is the input, second even and first odd are outputs.
    U=np.stack([u,[-u[1],u[0]]])
    V=np.stack([p,[-p[1],p[0]]])
    L=V@np.diag([y,1.])@U.T
    zero=L*0
    return np.block([[zero,L.T],[L,zero]])
def evaluate(H,t):
    return np.linalg.norm(expm(-1j*t*H)[1:3,0])**2
def lower(t,d):
    def neg(z):
        return -evaluate(device(t,d,*z),t)
    trials=[minimize(neg,z,method='Nelder-Mead',bounds=[(1.e-6,1),(1.e-6,1-1.e-6)],
              options={'xatol':1.e-10,'fatol':1.e-13}) for z in [[.25,.5],[.65,.8]]]
    return min(trials,key=lambda z:z.fun).x
def run():
    lo,hi=cert()
    exact=device(pi/2,.35,.285,.556)
    assert lo<evaluate(exact,pi/2)<hi
    rows=[];runs=[]
    for t,d in [(pi/2,r) for r in [.1,.2,.35,.5,.6,.75,.9]]+[(1.314,.287),(2.4,.35),(1.58,.36)]:
        y,w=lower(t,d)
        H=device(t,d,y,w)
        q=evaluate(H,t)
        v=np.eye(4,dtype=complex)[0]
        z=solve_ivp(lambda t,u:-1j*(H@u),(0,t),v,method='DOP853',rtol=1.e-12,atol=1.e-14)
        err=np.max(abs(z.y[:,-1]-expm(-1j*t*H)@v))
        direct=np.linalg.norm(H[1:3,0])
        assert z.success and max(direct-d,err,np.linalg.norm(H,2)-1)<1.e-8
        for n in [65,257,1025]:
            top,a,b,g=upper(t,d,n)
            assert top>=q-1.e-9
            runs.append(dict(time=t,cap=d,grid=n,upper=top,lower=q,gap=top-q,a=a,b=b,g=g))
        r=min(d,1/np.tan(t/2));k=np.sqrt((1-r*r)/2)
        rot=np.array([[0,-k,-r],[k,0,-k],[r,k,0.]])
        broken=expm(t*rot)[2,0]**2
        rows.append(dict(time=t,cap=d,y=y,w=w,direct=direct,arrival=q,upper=top,
                     ode_error=err,complex_comparator=broken))
    save(name+'-data',rows);save(name+'-trials',runs)
    # Bad per-port assumption. Four equal independent outgoing links to the same source.
    H=np.zeros((5,5));H[0,1:]=.35;H[1:,0]=.35
    bad=np.linalg.norm(expm(-1j*pi/2*H)[1:,0])**2
    assert bad>.79
    save(name+'-checks',[dict(fixed_lower=lo,fixed_upper=hi,wrong_per_port=bad)])
    fig,(a,b)=figure(name,'Can a detector that sums several outputs mimic a loop phase?',(10.4,4.05))
    first=rows[:7]
    x=[v['cap'] for v in first]
    a.plot(x,[v['complex_comparator'] for v in first],'-o',color=orange,label='Complex example')
    a.plot(x,[v['upper'] for v in first],'-s',color=blue,label='Real upper limit')
    a.scatter(x,[v['arrival'] for v in first],color='white',edgecolor=blue,label='Two real outputs',zorder=6)
    a.set(xlabel='Total direct strength cap',ylabel='Arrival fraction',title='Time × half bandwidth = π/2',ylim=(0,1.17))
    a.legend(fontsize=8)
    for i,col in zip([1,2,5],[gray,blue,green]):
        data=runs[3*i:3*i+3]
        b.loglog([v['grid'] for v in data],[v['gap'] for v in data],'-o',color=col,label=f"d = {first[i]['cap']}")
    b.set(xlabel='Certificate grid points',ylabel='Upper minus attained fraction',title='Numerical bracketing error')
    b.legend(fontsize=8)
    finish(fig,name)
if __name__=='__main__':run()
