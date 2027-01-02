"""Integrate continuous intensities before bounding any overlap."""
from scipy.special import roots_laguerre,eval_laguerre
from common import np,save,figure,finish,blue,orange,green
rows,tests=[],[]


def field(m,n,p):
    x,w=roots_laguerre(n)
    z=np.sqrt(x)
    Z=z[:,None].astype(complex)
    for _ in range(m-1):
        new=(z[:,None]*np.exp(2j*np.pi*np.arange(p)/p)).ravel()
        Z=np.c_[np.repeat(Z,len(new),axis=0),np.tile(new,len(Z))]
    mass=w
    for _ in range(m-1):
        mass=np.kron(mass,np.repeat(w/p,p))
    return Z,mass


def mixer(eta,phi):
    c,s=np.sqrt(eta),np.sqrt(1-eta)
    return np.array([[c,s],[-s,c]])*np.array([1,np.exp(1j*phi)])


def loss(Z,w,settings):
    # The oracle sees the field, but cannot know the late setting.
    m=Z.shape[1]
    h=np.array([eval_laguerre(2,abs(Z@U.T)**2).sum(axis=1)/np.sqrt(m)
                for U in settings])
    return np.mean((h-h.mean(axis=0))**2,axis=0)@w


magic=(1-1/np.sqrt(3))/2
for n,p in [(2,9),(3,9),(5,2),(5,3),(5,5),(7,9),(12,17)]:
    Z,w=field(2,n,p)
    x=abs(Z[:,0])**2
    P=np.array([eval_laguerre(k,x) for k in range(4)])
    err=0.
    for eta in [0,.12,.41,.73,1]:
        y=abs(Z@mixer(eta,.24)[0])**2
        Q=np.array([eval_laguerre(k,y) for k in range(4)])
        err=max(err,np.max(abs((P*w)@Q.T-np.diag(eta**np.arange(4)))))
    for a in [magic,.5]:
        predicted=1/3 if a==magic else .25
        v=loss(Z,w,[mixer(a,2*np.pi*i/3) for i in range(3)])
        tests.append(dict(modes=2,n=n,p=p,settings=3,transmission=a,loss=v,
                          target=predicted,correlation_error=err))
        if n>=4 and p>=5:
            assert max(err,abs(v-predicted))<1e-8
        if n==2:
            assert err>.1

for m in (3,4):
    Z,w=field(m,4,5)
    F=np.fft.fft(np.eye(m))/np.sqrt(m)
    v=loss(Z,w,[np.eye(m),F])
    tests.append(dict(modes=m,n=4,p=5,settings=2,transmission="",loss=v,
                      target=(1-1/m)/2,correlation_error=""))
    assert abs(v-(1-1/m)/2)<1e-8

Z,w=field(2,7,9)
for a in np.linspace(0,1,61):
    U=mixer(a,0.)
    y=abs(Z@U[0])**2
    c=[(w*eval_laguerre(k,abs(Z[:,0])**2))@eval_laguerre(k,y) for k in range(1,4)]
    val=loss(Z,w,[mixer(a,2*np.pi*i/3) for i in range(3)])
    # With fixed modulus and independent random phases, fourth moments change.
    phases=np.exp(2j*np.pi*np.arange(17)/17)
    broken=np.mean(abs(U[0,0]+U[0,1]*phases)**4)
    rows.append(dict(transmission=a,first=c[0],second=c[1],third=c[2],loss=val,
                     gaussian_fourth=w@(y*y),fixed_fourth=broken))
assert abs(rows[30]["fixed_fourth"]-1.5)<1e-10
save("continuous-data",rows)
save("continuous-tests",tests)
print(tests[-4:])
fig,(a,b)=figure("continuous","A continuous wave passes the same geometric test")
x=np.array([r["transmission"] for r in rows])
for lab,col in [("first",blue),("second",green),("third",orange)]:
    a.plot(x,[r[lab] for r in rows],color=col,label=lab.title()+" degree",lw=2)
a.set_ylabel("Normalized intensity correlation")
a.legend(fontsize=9)
b.plot(x,[r["loss"] for r in rows],lw=2.4,color=blue,label="Continuous field")
s=4*x*(1-x)
b.scatter(x[::5],(s-.75*s**2)[::5],color=orange,marker="x",s=55,label="Occupation formula",zorder=4)
b.legend(fontsize=9,loc="lower center")
b.set_ylabel("Error for a quadratic response")
for ax in (a,b):
    ax.set_xlabel("Power transmission")
finish(fig,"continuous")
