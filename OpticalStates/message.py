"""39O. Construct a five-bit controller for the 39N signal class."""
import numpy as np
from common import save
from encode import modes
from message_cert import verify

n=1024
_,_,_,U,W=modes(n,.125)
arr=np.rint(np.vstack([U[:3],W[:3]])*10**9).astype(np.int64)
arr[:,-1]=-arr[:,:-1].sum(axis=1)
save("message-rational",[dict(j=i,u1=a,u2=b,u3=c,w1=d,w2=e,w3=f)
                          for i,(a,b,c,d,e,f) in enumerate(arr.T)])
# Coordinates in the output metric. Integer millionths for reproducibility.
pack=[]
for i in range(-7,8,2):
    for sign in [-1,1]:
        pack.append(dict(x=i*10050,y=sign*10050))
pack += [dict(x=-95000,y=0),dict(x=95000,y=0)]
save("message-pack",pack)
# Positive first coordinate, both other sign choices by symmetry.
book=[]
for name,cuts in [("uniform",[i*12125 for i in range(9)]),
                  ("graded",[0,10000,20200,30800,42100,54300,67800,82900,97000])]:
    for i,(a,b) in enumerate(zip(cuts,cuts[1:])):
        height=(15250**2-3800**2)/(2*15250)*np.sqrt(1-(a/97000)**2)
        for sx in [-1,1]:
            for sy in [-1,1]:
                book.append(dict(layout=name,code=4*i+2*(sx>0)+(sy>0),lo=a,hi=b,
                                 x=sx*((a+b)/2),y=sy*round(height)))
save("message-book",book)
verify()
from message_run import main as demonstrate
demonstrate()
