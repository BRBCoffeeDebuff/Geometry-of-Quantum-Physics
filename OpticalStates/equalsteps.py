"""Equal action increments compose. Compute full trials and a separate spectral price."""
from itertools import permutations,product
import numpy as np
from scipy.optimize import linprog,brentq
from common import save


def close(a,b):
    assert np.max(abs(np.asarray(a)-b))<1e-8,(a,b)


def spectral(orders,w):
    grid=np.arange(64)/32
    Y=np.exp(1j*np.pi*grid[:,None]*orders)*np.sqrt(w)
    coeff=np.fft.fft(Y,axis=0)/len(grid)
    cost=(abs(np.fft.fftfreq(64,1/64))@(abs(coeff)**2).sum(axis=1))
    close(cost,abs(orders)@w)
    z=Y[0].conj()@Y[16]
    close(z,np.exp(.5j*np.pi*orders)@w)
    return cost,z


def score(case,x,probs,w,orders,tag,mid=None):
    close(np.sum(probs),1.)
    fail=0.
    loss=0.
    for pr,bits in zip(probs,product([0,1],repeat=3)):
        fail+=pr*(sum(bits)!=1)
        L=x[bits.index(1)] if sum(bits)==1 else 0.
        loss+=pr*(1-L)**2
    fail=min(1.,max(0.,fail))
    B,z=spectral(orders,w)
    R=fail+np.sqrt(6*fail*(1-fail))
    assert B>=(1-R)/2-1e-8
    assert loss<=2*B-1+2*R+1e-8
    assert 1-B-1e-8<=z.real<=B+R+1e-8
    return dict(case=case,parameter=tag,x=x[0],y=x[1],z=x[2],cost=B,fail=fail,
                squared_loss=loss,loss_limit=2*B-1+2*R,
                half_real=z.real,half_imag=z.imag,half_flag=mid)


def direct(case,x,orders,w,P,tag):
    def prob(a):
        psi=np.sqrt(w)*np.exp(1j*np.pi*orders*a)
        return np.vdot(psi,P@psi).real
    q=np.array(list(map(prob,x)))
    probs=[np.prod(np.where(mask,q,1-q)) for mask in product([0,1],repeat=3)]
    return score(case,x,probs,w,orders,tag,prob(.5))


def optimize(gap,reverse=False):
    # Negative and positive pairs allow zero imaginary overlap. Independently
    # ask an LP with 49 signed orders for orthogonality in the complex plane.
    n=np.arange(1,25)
    benefit=(1-np.cos(np.pi*gap*n))/n
    i=np.argmax(benefit)
    k=n[i]
    assert 2/25<benefit[i] and k*benefit[i]>=1-1e-10
    orders=np.array([-k,0,k])
    active=1/(k*benefit[i])
    w=np.array([active/2,max(0.,1-active),active/2])
    v=np.arange(-24,25)
    opt=linprog(abs(v),A_eq=[np.ones(len(v)),np.cos(np.pi*v*gap),np.sin(np.pi*v*gap)],
                b_eq=[1,0,0],bounds=(0,None),method="highs")
    assert opt.success
    close(opt.fun,abs(orders)@w)
    s=-gap if reverse else gap
    x=np.array([(1+2*s)/3,(1-s)/3,(1-s)/3])
    psi=np.sqrt(w)*np.exp(1j*np.pi*orders*x[0])
    d=direct("small" if reverse else "large",x,orders,w,np.outer(psi,psi.conj()),gap)
    close(d["fail"],0.)
    close(d["squared_loss"],(1-x[0])**2)
    return d


def entangled(j):
    rng=np.random.default_rng(55200+j)
    a=rng.normal(size=16)+1j*rng.normal(size=16)
    a/=np.linalg.norm(a)
    x=rng.dirichlet([1.,2.,.5])
    orders=np.arange(2)
    q=[np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0] for _ in range(4)]
    probs=[]
    w=np.zeros(2)
    for pos in permutations(range(4)):
        state=a.reshape((2,)*4).transpose(pos).reshape(8,2)
        w+=np.sum(abs(state)**2,axis=0)/24
        X=[q[i]@np.diag(np.exp(1j*np.pi*t*orders)) for i,t in zip(pos,x)]
        out=np.kron(np.kron(X[0],X[1]),X[2])@state
        probs.append((abs(out)**2).sum(axis=1))
    return score("entangled",x,np.mean(probs,axis=0),w,orders,j)


def main():
    data=[]
    for j in range(2,21):
        data.append(optimize(j/20))
        if j<=10:
            data.append(optimize(j/20,True))
    orders=np.array([-1,0,1])
    w=np.array([.25,.5,.25])
    blank=np.sqrt(w)
    full=blank*np.array([-1,1,-1])
    for name,P in [("narrow",np.outer(full,full)),("wide",np.eye(3)-np.outer(blank,blank))]:
        for v in np.linspace(0.,.35,36):
            d=direct(name,np.array([1-v,v/2,v/2]),orders,w,P,v)
            data.append(d)
            close(d["half_flag"],.25 if name=="narrow" else .75)
            if v==0:
                close(d["fail"],0.)
    for j in range(20):
        data.append(entangled(j))
    t=brentq(lambda x:np.tan(x/2)-x,2.,3.)
    c=(1-np.cos(t))/t
    ww=np.array([1.,0.,1.])/(2*(1-np.cos(t)))
    ww[1]=1-sum(ww)
    close(ww@np.exp(1j*t*orders),0.)
    close(ww@abs(t*orders),1/c)
    print(len(data),t,c,1/c)
    save("equalsteps-data",data)


if __name__=="__main__":
    main()
