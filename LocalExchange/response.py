"""Direct projections on classical waves. Dark events are restored after fitting."""
from itertools import product
from common import np,save,figure,finish,blue,orange,green
rng=np.random.default_rng(13076)
rows,tests=[],[]
mu,a,b,x,y=.08,.80,.75,.0001,.0001
basis=np.array([[[1.,1.],[1.,-1.]],[[1.,1j],[1.,-1j]],np.sqrt(2.)*np.eye(2)])/np.sqrt(2.)

def wave(r):
    u,v,w=r.T
    c=np.sqrt((1+w)/2)
    return np.stack([c,(u+1j*v)/(2*c)],axis=1)

def ports(v):
    return abs(v@basis.conj().reshape(6,2).T).reshape(-1,3,2)**2

def score(L,R):
    return (np.sum(L*R-2*L*R[:,:,::-1],axis=(1,2)))/3

def curve(t,law):
    # slopes in log-log space can increase at a join
    if law=="kink":
        return np.minimum(1.,.6*np.where(t<.4,(t/.4)**.3,(t/.4)**.94))
    if law=="poisson":
        return 1-.99*np.exp(-t)
    if law=="cap":
        return np.minimum(t,1.)
    if law=="power":
        return np.minimum(t**3,1.)
    return t

for size in (256,2048,32768):
    def field():
        v=rng.normal(size=(size,2))+1j*rng.normal(size=(size,2))
        return v/np.linalg.norm(v,axis=1)[:,None]
    v=field()
    u=field()
    for law,right in [("poisson","kink"),("kink","cap"),("cap","cap"),("kink","kink")]:
        def fire(z,kind):
            return curve(ports(z)*np.exp(rng.uniform(-3,3,(size,1,1))),kind)
        L=fire(v,law)
        for tag,z in [("independent",u),("same",v),("partial",.9*v+.1*u)]:
            R=fire(z,right)
            vals=score(L,R)
            assert vals.max()<1.e-10
            tests.append(dict(case=law+"-"+right+"-"+tag,N=size,result=vals.max(),limit=0.))
    L=ports(v)
    assert abs(score(L,L)).max()<1.e-10
    tests.append(dict(case="linear",N=size,result=abs(score(L,L)).max(),limit=1.e-10))
    bad=score(curve(L,"power"),curve(L,"power")).max()
    assert bad>0
    tests.append(dict(case="superlinear",N=size,result=bad,limit=0.))
Z=ports(np.array([[1.,0.]]))[:,[2,2,2]]
tests.append(dict(case="repeated axis",N=1,result=score(Z,Z)[0],limit=0.))
assert score(Z,Z)[0]>.99 and score(0*Z,Z)[0]==0.
tests.append(dict(case="vacuum",N=1,result=score(0*Z,Z)[0],limit=0.))

def quantum(t,aligned,dA=x,dB=y):
    sa=(1-dA)/(1+mu*a*t)
    sb=(1-dB)/(1+mu*b)
    q=(1-dA)*(1-dB)/((1+mu*a*t)*(1+mu*b)-aligned*mu*(1+mu)*a*t*b)
    return np.array([q,sa-q,sb-q,1-sa-sb+q])

# Fit the noiseless optical rates. Both models then add the same measured dark events.
U,V=quantum(1.,1,0.,0.),quantum(1.,0,0.,0.)
p,q=U[3],V[3]
mA,mB=U[2]+p,U[1]+p
lit=2*mA*mB/(p+q)
vis=np.sqrt((p-q)/(p+q))
hi,lo=(1+1/np.sqrt(3))/2,(1-1/np.sqrt(3))/2
nu=np.log((1+vis)/(1-vis))/np.log(hi/lo)
ka,kb=np.array([mA,mB])/lit*(1+vis)/hi**nu
assert 0.<lit<=1. and max(ka,kb)*hi**nu<1.
directions=np.array(list(product([-1,1],repeat=3)))/np.sqrt(3.)
v=wave(directions)
# The conjugate partner is measured in a conjugated basis.
L=ports(v)
R=abs(v.conj()@basis.reshape(6,2).T).reshape(8,3,2)**2
print("lit, exponent, gains",lit,nu,ka,kb)
for t in np.arange(101)/100:
    pa=x+(1-x)*np.minimum(1.,ka*(t*L)**nu)
    pb=y+(1-y)*np.minimum(1.,kb*R**nu)
    for i,h,j in product(range(3),range(2),range(2)):
        def product_table(p1,p2):
            return np.array([(1-p1)*(1-p2),(1-p1)*p2,p1*(1-p2),p1*p2])
        wave_cells=(1-lit)*product_table(x,y)+lit*product_table(pa[:,i,h],pb[:,i,j]).mean(axis=1)
        target=quantum(t,int(h==j))
        err=abs(target-wave_cells).max()
        assert t!=1 or err<1.e-10
        assert abs((wave_cells[1]+wave_cells[3])-(target[1]+target[3]))<1.e-10
        for tag,cells in [("quantum",target),("steep",wave_cells)]:
            rows.append(dict(transmission=t,axis="xyz"[i],A=h,B=j,model=tag,
                             quiet=cells[0],only_B=cells[1],only_A=cells[2],both=cells[3],
                             local_A=cells[2]+cells[3],local_B=cells[1]+cells[3]))
        if t==.5 and i==h==j==0:
            print("half power, local A",target[2:].sum(),wave_cells[2:].sum())
save("response-data",rows)
save("response-tests",tests)
fig,(a,b)=figure("response","A fit at full power fails when one arm is dimmed")
for name,color,label in [("quantum",blue,"Squeezed pairs"),("steep",orange,"Steep classical counter")]:
    data=[s for s in rows if s["model"]==name and s["axis"]=="x" and s["A"]==s["B"]==0]
    for ax,key,title in [(a,"local_A","A fires"),(b,"both","Both fire, corresponding choices")]:
        ax.plot([s["transmission"] for s in data],[100*s[key] for s in data],color=color,lw=2,label=label)
        ax.axvline(.5,color=green,lw=.7,ls="--") if name=="steep" else None
        ax.set_xlabel("Fraction of light transmitted at A")
        ax.set_title(title,fontsize=10)
        ax.legend(fontsize=8)
a.set_ylabel("Percent of scheduled pumps")
finish(fig,"response")
