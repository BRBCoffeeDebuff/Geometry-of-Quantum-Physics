"""Energy-preserving local measurements on a pulse and two complementary stores."""
import numpy as np
from common import save


def close(x,y):
    assert np.max(abs(np.asarray(x)-y))<1e-9,(x,y)


def circuit(K,p,rule):
    # Both local indices encoded by the corresponding left label.
    r=(p/(1-p))**(.5*np.arange(K+1))
    r/=np.linalg.norm(r)
    N=K+1
    U=np.eye(2*N,dtype=complex)
    for j in range(K):
        theta={"direct":0,"swap":np.pi/2,"turn":.2+.67*(j+1)/K,
               "single":np.pi/2 if j==0 else 0.,"broken":np.pi/2,"balanced":np.pi/4}[rule]
        a,b=np.cos(theta),np.exp(1j*(.387*j+.12))*np.sin(theta)
        ix=np.ix_([N+j,j+1],[N+j,j+1])
        U[ix]=[[a,b],[-b.conjugate(),a]]
    V=U.conj() if rule!="broken" else np.eye(2*N)
    for side,W in enumerate((U,V)):
        Q=np.arange(2*N)%N+np.arange(2*N)//N
        if side:
            Q=K+1-Q
        close(W.conj().T@W,np.eye(2*N))
        close(W*Q[None,:],W*Q[:,None])

    def run(left,right):
        # Incoming weights are vectors in the external timing register.
        inputs=np.stack([np.diag(np.r_[y*r,x*r]) for x,y in zip(left,right)])
        arr=(U@inputs@V.T).reshape(len(left),2,N,2,N)
        prob=np.sum(abs(arr)**2,axis=(0,2,4))[:,::-1]
        close(prob.sum(),1.)
        returned=np.einsum("iajbj,j->iab",arr,r)
        return prob,np.linalg.norm(returned)**2
    return run


def main():
    data=[]
    for p in (.5,.7,.23):
        q=1-p
        for K in (1,2,3,5):
            for rule in ("direct","swap","turn","balanced","single","broken"):
                run=circuit(K,p,rule)
                L,_=run([1],[0])
                R,_=run([0],[1])
                z=p*L[0,:].sum()
                close(z,q*R[1,:].sum())
                for clock,v,w in [("phase",np.ones(1),np.zeros(1)),
                                  ("pair",np.sqrt([.5,.5]),np.array([-1,1.])),
                                  ("skew",np.sqrt([.17,.35,.48]),np.array([-1.4,.1,1.2]))]:
                    for h in range(33):
                        theta=h*np.pi/16
                        e=v*np.exp(1j*theta*(1+w))
                        d2=np.linalg.norm(v-e)**2
                        P,F=run(np.sqrt(p)*v,np.sqrt(q)*e)
                        close(P.sum(axis=1),[q,p])
                        close(P.sum(axis=0),[p,q])
                        pred=1-d2*z*(2-z/(p*q))
                        if rule!="broken":
                            close(F,pred)
                            close(P[1,1],p*L[1,1]*d2)
                            close(P[0,0],P[1,1])
                            if h==0:
                                close(F,1.)
                            if K==1 and rule=="swap":
                                close(F,1-p*q*d2)
                        elif h==0:
                            assert F<.99
                        data.append(dict(p=p,K=K,rule=rule,clock=clock,index=h,theta=theta,
                                         chord2=d2,z=z,left_change_rate=2*z,
                                         arm_L_double=L[1,1],F=F,predicted=pred,
                                         miss=P[0,0],left=P[1,0],right=P[0,1],both=P[1,1]))
    for key in ("left","right","miss","both","F"):
        def extract(rule,field=key):
            return np.array([t[field] for t in data if t["K"]==3 and t["p"]==.5 and t["rule"]==rule])
        close(extract("single"),extract("swap"))
        close(extract("single","left_change_rate"),.25)
        close(extract("swap","left_change_rate"),.75)
    save("armexchange-data",data)
    print([(t["rule"],t["F"],t["both"],t["z"]) for t in data if t["K"]==1 and
           t["p"]==.7 and t["clock"]=="phase" and t["index"]==16])


if __name__=="__main__":
    main()
