"""Parallel transport of a transverse vector and an independent phase product."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
pi=np.pi
rng=np.random.default_rng(69017)
tol=1e-9
def pol(n,h):
    ref=np.eye(3)[np.argmin(abs(n))]
    x=ref-(ref@n)*n
    x/=np.linalg.norm(x)
    y=np.cross(n,x)
    return (x+1j*h*y)/np.sqrt(2)
def turn(n,m):
    a,b,c=np.cross(n,m)
    K=np.array([[0,-c,b],[c,0,-a],[-b,a,0]])
    return np.eye(3)+K+K@K/(1+n@m)
def loop(path,h):
    e0=pol(path[0],h)
    e=e0.copy()
    w=np.array([pol(x,h) for x in path])
    w*=np.exp(2j*pi*rng.random(len(w)))[:,None]
    p=1.
    for i,x in enumerate(path):
        y=path[(i+1)%len(path)]
        e=turn(x,y)@e
        z=np.vdot(w[(i+1)%len(path)],w[i])
        p*=z/abs(z)
    z=np.vdot(e0,e)
    assert abs(z-p)<tol and abs(abs(z)-1)<tol
    return z,p
def latitude(theta,n):
    phi=np.arange(n)*2*pi/n
    return np.column_stack([np.sin(theta)*np.cos(phi),np.sin(theta)*np.sin(phi),
                            np.cos(theta)*np.ones(n)])

rows=[]
for h in [1,-1]:
    for rev in [False,True]:
        path=np.eye(3)
        if rev:path=path[::-1]
        z,p=loop(path,h)
        goal=np.exp(-1j*h*pi/2*(-1 if rev else 1))
        assert abs(z-goal)<tol
        rows.append(dict(h=h,reverse=rev,real=z.real,imag=z.imag,
                        linked=np.angle(p),wrong_sign=abs(z-np.conj(goal))))
save('skyturn-data',rows)
err=[]
for theta in [pi/6,pi/3,pi/2,2*pi/3,5*pi/6]:
    for n in [8,16,32,64,128,256,512]:
        z,A=loop(latitude(theta,n),1)
        g=np.exp(-2j*pi*(1-np.cos(theta)))
        if n==512:assert abs(z-g)<5.e-5
        err.append(dict(theta=theta*180/pi,segments=n,phase=np.angle(z),target=np.angle(g),
                        link_check=abs(z-A),error=abs(z-g)))
save('skyturn-latitude',err)
# Geodesic faces from pole to first ring, quadrilateral bands and south cap.
flux=[]
for N in [4,8,16,32]:
    for h in (1,-1):
        rings=[latitude(pi*j/N,2*N) if 0<j<N else
               np.tile([0,0,1 if j==0 else -1],(2*N,1)) for j in range(N+1)]
        total=0.
        for t,u in zip(rings,rings[1:]):
            for i in range(2*N):
                j=(i+1)%(2*N)
                verts=[t[i],u[i],u[j],t[j]]
                es=[pol(q,h) for q in verts]
                total+=np.angle(np.prod([np.vdot(es[(k+1)%4],es[k]) for k in range(4)]))
        C=total/(2*pi)
        q=-h*pi/N*np.sin((np.arange(N)+.5)*pi/N).sum()
        assert abs(C+2*h)<tol
        flux.append(dict(meridians=2*N,steps=N,h=h,flux=C,midpoint=q,error=abs(C-q)))
save('skyturn-flux',flux)
scale=[]
for a in [.25,.5,1,1.5,2,3]:
    for h in (1,-1):
        v=pol(np.array([0.,0.,1.]),h)*a
        J=np.imag(np.cross(v.conj(),v))[2]
        norm=np.vdot(v,v).real
        assert abs(J-h*norm)<tol
        scale.append(dict(amplitude=a,h=h,energy=norm,absorbed=J,reversed=2*J,
                          phase=np.angle(loop(np.eye(3),h)[0])))
save('skyturn-scale',scale)
trials=[]
for name,r in [('zero phase',.48),('octant',.05)]:
    K=50000
    n=160
    bad=binom.cdf(30,n,r) if name=='zero phase' else binom.sf(30,n,r)
    assert bad<.001
    x=rng.binomial(n,r,K)
    se=np.sqrt(r*(1-r)/(n*K))
    assert abs(x.mean()/n-r)<5*se
    trials.append(dict(case=name,N=n,cut=30,error=r,risk=bad,batches=K,simulated=x.mean()/n,
                   se=se,pass_fraction=(x<=30).mean()))
save('skyturn-trials',trials)
fig,(a,b)=figure('skyturn','Two phase turns can accompany many different amounts of action',(10.6,4.0))
theta=np.linspace(0,pi,100)
for h,c in [(1,blue),(-1,orange)]:
    a.plot(theta*180/pi,-h*(1-np.cos(theta)),color=c,label=f'helicity {h:+}')
    b.plot([u["amplitude"] for u in scale if u["h"]==h],[u["absorbed"] for u in scale if u["h"]==h],
           'o-',color=c,label=f'helicity {h:+}')
a.set(xlabel='polar angle of direction loop (degrees)',ylabel='unwrapped phase (turns)',xticks=[0,45,90,135,180])
a.legend(fontsize=8)
b.set(xlabel='relative wave amplitude',ylabel='axial impulse in reference units')
b.axhline(0,lw=.8,color=gray)
b.legend(fontsize=8)
finish(fig,'skyturn')
