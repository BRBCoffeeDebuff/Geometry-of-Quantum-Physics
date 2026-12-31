"""Intersections of polarization caps, checked directly on time-domain intensity profiles."""
from itertools import product
from common import np,save,figure,finish,blue,orange,green
rng=np.random.default_rng(610203)
rows,tests=[],[]
U=np.eye(3)
dirs=np.vstack((U,-U))
def angle(v,w):
    return np.arccos(np.clip(v@w/np.linalg.norm(v)/np.linalg.norm(w),-1,1))

def caps(t,A):
    out=[]
    for k,i,j in product(range(6),repeat=3):
        if (A and i%3==j%3) or (not A and (j-i)%6!=3):
            continue
        V=t*dirs[k]-dirs[i]
        W=t*dirs[k]-dirs[j]
        if min(np.linalg.norm(V),np.linalg.norm(W))<=1-t+1.e-12:
            continue
        gap=angle(V,W)-np.arccos((1-t)/np.linalg.norm(V))-np.arccos((1-t)/np.linalg.norm(W))
        out.append(max(0.,gap))
    return min(out)
def gap(t,u):
    f=np.arccos((1-t)/np.sqrt(1+t*t))
    a=np.arctan2(1.,t)-np.arccos((1-t)/(1+t))-f
    b=np.arccos(t*t/(1+t*t))-2*f
    c=np.pi-2*np.arctan(u)-2*np.arccos((1-u)/np.sqrt(1+u*u))
    return max(0.,min(a,b)),max(0.,c)

def score(A,B,ta,tb,az,bz):
    def judge(V,x,y):
        power=(1+np.stack([V,-V],axis=-1))/2
        return np.all(x*power>y[:,None,None],axis=0)
    P,Q=judge(A,ta,az),judge(A,1.,az)
    R,S=judge(B,tb,bz),judge(B,1.,bz)
    return np.array([(P&R).sum(),(Q&R[:,::-1]).sum(),(Q&S[:,::-1]).sum()])

def excess(mu,t,u):
    sa=lambda x:.9999/(1+mu*x)
    def p(v,w):
        return 1-sa(v)-sa(w)+.9999**2/(1+mu*(v+w-v*w))
    def q(v,w):
        return (1-sa(v))*(1-sa(w))
    return p(.8*t,.75*u)-q(.8,.75*u)-.5*q(.8,.75)

for t,u in [(.16,.49),(.10,.45),(.16,.40),(.05,.3),(.17,.2),(.2,.4),(.12,.53)]:
    A,B=gap(t,u)
    assert max(abs(A-caps(t,True)),abs(B-caps(u,False)))<1.e-9
    for mu in (.02,.08,.37):
        d=excess(mu,t,u)
        rows.append(dict(t=t,u=u,mu=mu,angleA=np.degrees(A),angleB=np.degrees(B),
                         excess=d,required=max(0.,2*d) if min(A,B)>0 else "no bound"))
t,u=.16,.49
A,B=gap(t,u)
print("nominal angles",np.degrees([A,B]))
# Independent search in the plane. Only compare the raw incident powers.
for size in (361,3601,36001,360001):
    w=np.linspace(0,np.pi/2,size)
    dim=t*(1+np.cos(w))
    first=w[dim>1-np.cos(w)]
    second=w[dim>1-np.sin(w)]
    gap_grid=second.min()-first.max()
    assert -1.e-12<=gap_grid-A<=np.pi/(size-1)+1.e-12
    tests.append(dict(case="grid radians",size=size,value=gap_grid,reference=A))
for delta in (.01,.001,1.e-5,1.e-7):
    angles=np.array([np.arccos((1-t)/(1+t))-delta,
                     np.arctan2(1,t)-np.arccos((1-t)/np.sqrt(1+t*t))+delta])
    x,y=np.cos(angles),np.sin(angles)
    r=np.stack([x,y,0*x],axis=1)
    s=np.tile([np.sqrt(.82),.3,.3],(2,1))
    z=(t*(1+x)+1-np.array([x[0],y[1]]))/4
    got=score(r,s,t,u,z,np.array([.4,.4]))
    assert list(got)==[1,0,1]
    d=angle(*r)
    assert abs(d-A-2*delta)<1.e-9
    tests.append(dict(case="approach radians",size=delta,value=d,reference=A+2*delta))
# Independent trials of pure and partially polarized profiles, including imperfect axes.
for c in (0.,.02):
    gram=np.full((3,3),c)
    np.fill_diagonal(gram,1.)
    M=np.linalg.cholesky(gram)
    ta,tb=t*1.005/.995,u*1.005/.995
    D=2*((1-ta)/(1+ta)-np.sqrt((1+c)/2))
    E=2*(1-2*tb)
    assert min(D,E)>0.
    print("chord bound",c,D,E)
    for size in (1000,10000,40000):
        def field():
            q=rng.normal(size=(size,2,3))
            q/=np.linalg.norm(q,axis=2,keepdims=True)
            q[:size//2]*=rng.uniform(.3,1.,(size//2,2,1))
            q[size//2:3*size//4,1]=q[size//2:3*size//4,0]
            return q
        R=field()
        Q=field()
        def read(v,x):
            profile=v@M.T
            trial=(1+np.stack([profile,-profile],axis=-1))/2
            th=rng.uniform(0.,x,(size,2,1,1))
            return np.all(x*trial>th,axis=1),np.all(trial>th,axis=1)
        ad,af=read(R,ta)
        bd,bf=read(Q,tb)
        val=((ad&bd).sum((1,2))-(af&bd[:,:,::-1]).sum((1,2))-.5*(af&bf[:,:,::-1]).sum((1,2)))/6
        good=(np.linalg.norm(R[:,0]-R[:,1],axis=1)<=D)&(np.linalg.norm(Q[:,0]-Q[:,1],axis=1)<=E)
        assert good.any() and val[good].max()<=0 and val.max()<=.5
        tests.append(dict(case=f"partial c={c}",size=size,value=val[good].max(),reference=0))
save("motion-data",rows)
save("motion-tests",tests)
fig,(a,b)=figure("motion","A minimum polarization excursion inside one gate")
x=np.linspace(38,50,480)
r=np.radians(x)
a.plot(x,t*(1+np.cos(r))/2,label="Dim +x",color=blue,lw=2)
a.plot(x,(1-np.cos(r))/2,label="Full −x",color=orange)
a.plot(x,(1-np.sin(r))/2,label="Full −y",color=green)
lo=np.degrees(np.arccos((1-t)/(1+t)))
a.axvspan(lo,lo+np.degrees(A),color=blue,alpha=.12)
a.legend(fontsize=8)
a.set_xlabel("Stokes angle from +x toward +y (degrees)")
a.set_ylabel("Fraction of incident power")
a.set_title("Two reversals need different times",fontsize=10)
T=np.linspace(.04,.17157,251)
for v,col in [(.49,blue),(.45,orange),(.40,green)]:
    b.plot(T,[np.degrees(min(gap(x,v))) for x in T],label=f"B transmits {100*v:g}%",color=col)
b.axvline(t,color=blue,ls="--",lw=1,ymax=.65)
b.legend(fontsize=8)
b.set_xlabel("Transmission at A")
b.set_ylabel("Necessary excursion (degrees)")
b.set_title("If the three-rate score is positive",fontsize=10)
finish(fig,"motion")
