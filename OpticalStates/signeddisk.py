"""Real-vector circles, their sweep costs and a three-point null."""
from itertools import product
import numpy as np
from common import save

sweeps=np.array(list(product([-1,0,1],repeat=3)))
directions=sweeps[(sweeps!=0).all(axis=1)]
bits=np.array(list(product([0,1],repeat=3)))
W=(-1.)**(bits@bits.T)/8
rng=np.random.default_rng(55519)


def close(x,y):
    assert np.max(abs(np.asarray(x)-y))<1e-8,(x,y)


def trial(label,K,p,u=.5):
    K=np.array(K)
    p=np.array(p)
    Q=np.linalg.qr(rng.normal(size=(2*len(p),2*len(p))))[0]
    start=rng.uniform(0,2*np.pi,3)

    def wave(t):
        x=t@K.T
        return np.concatenate([np.cos(x)*np.sqrt(p),np.sin(x)*np.sqrt(p)],axis=-1)@Q

    n=2*int(abs(K).sum(axis=1).max())+8
    t=2*np.pi*np.arange(n)/n
    weights=np.prod(np.where(sweeps==0,1-u,u/2),axis=1)
    freqs=abs(np.fft.fftfreq(n)*n)
    curves=wave(start+t[None,:,None]*sweeps[:,None,:])
    close(np.linalg.norm(curves,axis=-1),1.)
    spec=np.fft.fft(curves,axis=1,norm="forward")
    price=weights@((abs(spec)**2).sum(axis=2)@freqs)/u
    close(price,weights@abs(sweeps@K.T)@p/u)
    x=t[None,:,None]*directions[:,None,:]
    r=wave(start+x)+wave(start-x)-2*np.cos(t[None,:,None])*wave(start)
    Z=(r*r).sum(axis=-1).mean()/16
    h=abs(directions@K.T)
    close(Z,(np.where(h==1,0,np.where(h==0,.375,.25))@p).mean())
    w=(abs(W@wave(start+np.pi*bits))**2).sum(axis=1)
    q=w[bits.sum(axis=1)!=1].sum()
    close(q,p@((K%2).sum(axis=1)!=1))
    b=p@(abs(K).sum(axis=1)!=1)
    dc=p@(abs(K).sum(axis=1)==0)
    assert q<=b+1e-8 and b<=16*Z+1e-8
    assert price>=1-dc+(1-u)*(b-dc)-1e-8
    return dict(case=label,parameter=u,order=int(abs(K).max()),cost=price,
                dark=Z,outside=b,wrong=q,first=w[4],second=w[2],third=w[1],
                pooled_quarter=np.dot(wave(start),wave(start+np.pi/2)))


def main():
    data=[]
    for u in np.linspace(.05,1,20):
        for K,s in [([1,0,0],"axis"),([1,1,0],"two"),([1,-1,1],"three")]:
            data.append(trial(s,[K],[1.],u))
    data.append(trial("constant",[[0,0,0]],[1.]))
    for sign in [1,-1]:
        data.append(trial("ideal",[[1,0,0],[0,sign,0],[0,0,1]],[.6,.3,.1]))
        close([data[-1][k] for k in ["cost","first","second","third"]],[1,.6,.3,.1])
    for k in [2,4,8,16,32,64,128,256,512,1024]:
        data.append(trial("rapid",[[1,0,0],[0,k,0]],[.99,.01]))
    # A real detector projecting on the sum of two cosine axes.
    x=np.array([1.,0.,1.,0.])/np.sqrt(2)
    J=np.kron(np.eye(2),np.array([[0.,-1.],[1.,0.]]))
    R=J.copy()
    R[2:,2:]*=-1
    for H in [J,R]:
        close(H@H,-np.eye(4))
    close([abs(x@x)**2,abs(x@J@x)**2],[1.,0.])
    close(np.linalg.norm((J-R)@x),np.sqrt(2))
    save("signeddisk-data",data)
    print(len(data),data[58],data[-1])


if __name__=="__main__":
    main()
