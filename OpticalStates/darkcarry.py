"""A visible mode, a hidden register and a two-dimensional input."""
import numpy as np
from common import save

rng=np.random.default_rng(55605)
rows=[]


def near(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def floor(n,g):
    if n>=1 or g<np.sqrt(2*n)-1e-12:
        return 0.,0.,1.,1.
    s=np.sqrt(1-n)
    t=max(0.,(g*s-np.sqrt(2*n*max(0,1+n-g*g)))/(1+n))
    d=min(1.,np.sqrt(max(0.,2*(2-s-t))))
    leak=min(1.,np.sqrt(n)+np.sqrt(max(0.,1-t*t)))
    return t*t,(s+t)**2/4,d,leak


def audit(tag,a,b,save_row=True):
    near([np.vdot(a,a),np.vdot(b,b),np.vdot(a,b)],[1.,1.,0.])
    d=len(a)
    levels=np.arange(d)
    def field(x):
        # Apply the annihilator, without dense field matrices.
        y=np.sqrt(levels[1:,None])*x[1:]
        return np.vdot(x[:-1],y)
    m=np.array([field((a+w*b)/np.sqrt(2)) for w in [1,-1,1j,-1j]])
    g=((m[0]-m[1])-1j*(m[2]-m[3]))/2
    near(g,np.vdot(a[:-1],b[1:]*np.sqrt(levels[1:,None])))
    if tag in ("bright_blank","ideal"):
        near(m,np.array([1,-1,1j,-1j])/2)
    n=levels@(abs(a)**2).sum(axis=1)
    p=(abs(a[1:])**2).sum()
    delivery=(abs(b[1])**2).sum()
    ref=np.stack((a,b))/np.sqrt(2)
    rho=ref.reshape(2*d,-1)[[0,d+1]]
    bell=np.array([1.,1.])/np.sqrt(2)
    F=np.real(bell@rho@rho.conj().T@bell)
    D=abs(np.linalg.eigvalsh(a.conj().T@a-b.conj().T@b)).sum()/2
    G,F0,dist,leak=floor(n,g.real)
    assert delivery>=G-1e-8 and F>=F0-1e-8 and D<=leak+1e-8
    if tag=="sharp":
        near([delivery,F],[G,F0])
    if dist<1:
        target=np.zeros((d*a.shape[1],2),complex)
        target[:a.shape[1],0]=target[a.shape[1]:2*a.shape[1],1]=a[0]/np.linalg.norm(a[0])
        delta=np.column_stack([a.ravel(),b.ravel()])-target
        assert np.linalg.norm(delta,ord=2)<=dist+1e-8
    if save_row:
        rows.append(dict(case=tag,levels=d,blank=n,nonempty=p,response=g.real,
                         one=delivery,one_floor=G,entangled=F,entangled_floor=F0,
                         hidden=D,hidden_ceiling=leak,signal_mean=levels@(abs(b)**2).sum(axis=1)))
    return np.array([g.real,n,delivery,F,D])


def main():
    for n in np.r_[0.,.001,.005,.01,.05,.20]:
        for x in np.linspace(.001,1,31):
            # Realize the two-channel isometry directly with free angles.
            angle=x*np.pi/2+(1-x)*np.arctan2(np.sqrt(2*n),np.sqrt(1-n))
            a=np.zeros((4,2))
            b=a.copy()
            a[0,0],a[1,1]=np.sqrt(1-n),np.sqrt(n)
            b[1,0],b[2,1]=np.cos(angle),np.sin(angle)
            audit("sharp",a,b)
    for x in [.0001,.025,.12,.4,1.]:
        for k in range(24):
            V=np.zeros((6,3,2),complex)
            V[0,0,0]=V[1,0,1]=1
            V+=x*(rng.normal(size=V.shape)+1j*rng.normal(size=V.shape))/6
            Q=np.linalg.qr(V.reshape(-1,2))[0]
            Q*=np.exp(-1j*np.angle(Q[[0,3],[0,1]]))
            a,b=Q.T.reshape(2,6,3)
            z=audit("random",a,b)
            near(z,audit("padded",np.pad(a,((0,6),(0,0))),
                         np.pad(b,((0,6),(0,0))),False))
    for g in [0.,.5,.9,.99,.999,1.]:
        a=np.zeros((3,2))
        b=a.copy()
        a[0,0]=1
        b[1,0]=g
        b[0,1]=np.sqrt(1-g*g)
        audit("attenuation",a,b)
        b[0,1],b[1,1]=0.,np.sqrt(1-g*g)
        near(audit("dephase" if g<1 else "ideal",a,b)[4],np.sqrt(1-g*g))
    for k in [3,10,100,1000,10000,100000]:
        a=np.zeros((k+3,2))
        b=a.copy()
        a[0,0],a[k,1]=np.sqrt(k/(k+1)),1/np.sqrt(k+1)
        b[k+1,1]=1.
        z=audit("bright_blank",a,b)
        near(z,[1.,k/(k+1),0.,k/(4*(k+1)),k/(k+1)])
        a*=0
        b*=0
        a[0,0]=1.
        b[1,0],b[k,1]=.999,np.sqrt(1-.999**2)
        audit("bright_signal",a,b)
    save("darkcarry-data",rows)
    print(len(rows),floor(.001,.999),rows[-2:])


if __name__=="__main__":
    main()
