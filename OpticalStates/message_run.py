"""39O. Numerical encoder and decoder. Inputs in bins from newest to oldest."""
import numpy as np
from scipy.linalg import cho_factor,cho_solve
from common import read,save
from encode import parts

n=1024
scale=np.array([.09635,.01510,.00345])
arrays=read("message-rational")
W=np.array([[float(r[k]) for k in ("w1","w2","w3")] for r in arrays])/1e9
books={name:np.array([[float(r[k]) for k in ("x","y")] for r in read("message-book")
                     if r["layout"]==name])/1e6 for name in ("graded","uniform")}
K,C=parts(n)
A=K+np.eye(n)/8
G=W.T@A@W
# Precompute the two weights. The decoder does not read these weights or inputs.
filters=-(scale[:,None]*np.linalg.solve(G,W.T@C))[:2]


def encode(levels,layout="graded",noise=(0.,0.)):
    x=np.asarray(levels)/32
    if x.shape!=(1024,) or abs(x.sum())>1e-8 or np.linalg.norm(x)>1+1e-10:
        raise ValueError("Expected 1024 zero-area input levels of energy at most one")
    z=filters@x+noise
    return int(np.argmin(np.sum((books[layout]-z)**2,axis=1)))


def decode(index,layout="graded"):
    if not 0<=index<32:
        raise ValueError("Five-bit index out of range")
    return 32*W[:,:2]@(books[layout][index]/scale[:2])


def main():
    factor=cho_factor(A)
    u=cho_solve(factor,np.ones(n))
    test=[]
    first=np.array([float(r["u1"]) for r in arrays])/1e9
    second=np.array([float(r["u2"]) for r in arrays])/1e9
    for label,x in [("quiet",np.zeros(n)),("step",np.repeat([1.,-1.],n//2)/32),
                    ("first",first/np.linalg.norm(first)),("discarded",second/np.linalg.norm(second)),
                    ("fast",np.tile([1.,-1.],n//2)/32)]:
        v=cho_solve(factor,-C@x)
        v=v-u*(v.sum()/u.sum())
        for name in books:
            for delta in [0.,.0001]:
                word=encode(x*32,name,(0.,delta))
                y=decode(word,name)/32
                assert abs(sum(y))<1e-10
                gap=(v-y)@A@(v-y)
                if name=="graded":
                    assert gap<.0001
                test.append(dict(case=label,layout=name,error=delta,index=word,
                                 return_energy=y@y,finite_excess=gap,
                                 silence_excess=v@A@v))
    # Remove the second reading. Both signs below have first reading zero
    # by construction. Clamp the last floating-point roundoff to zero.
    row=filters[0]-filters[0].mean()
    pair=second-row*((second@row)/(row@row))
    pair/=np.linalg.norm(pair)
    assert abs(pair@filters[0])<1e-12
    gaps=[]
    for sign in (-1,1):
        x=sign*pair
        v=cho_solve(factor,-C@x)
        v=v-u*(v.sum()/u.sum())
        word=int(np.argmin(np.sum(books["graded"]**2,axis=1)))
        y=decode(word)/32
        gap=(v-y)@A@(v-y)
        gaps.append(gap)
        test.append(dict(case=f"pair{sign:+}",layout="first_only",error=0,index=word,
                         return_energy=y@y,finite_excess=gap,silence_excess=v@A@v))
    assert max(gaps)>.0001
    save("message-demo",test)


if __name__=="__main__":
    main()
