from itertools import combinations,product
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from common import save
results=[]
framesout=[]
def peres():
    V=np.array([v for v in product([-1,0,1],repeat=4) if v>tuple(-q for q in v)
                and np.dot(v,v) in (1,2,4)])
    frames=[J for J in combinations(range(len(V)),4)
            if all(V[a]@V[b]==0 for a,b in combinations(J,2))]
    pairs=sorted({(v,w) for J in frames for v in J for w in J if v!=w})
    mat=[]
    Jlist=[]
    for J in frames:
        for v in J:
            mat+=[[int(k==v and l in J) for k,l in pairs],
                  [int(l==v and k in J) for k,l in pairs]]
            Jlist.append(v)
    W=V/np.linalg.norm(V,axis=1)[:,None]
    rng=np.random.default_rng(55723)
    for j in range(6):
        U=np.eye(4) if not j else np.linalg.qr(rng.standard_normal((4,4)))[0]
        margins=(W@U[:,:2])**2
        b=margins[Jlist].ravel()
        sol=linprog(np.zeros(len(pairs)),A_eq=mat,b_eq=b)
        assert sol.success and np.max(abs(mat@sol.x-b))<1e-8
        product_bound=max(margins[list(J),0]@margins[list(J),1] for J in frames)
        put("peres",len(frames),j,0.,np.max(abs(mat@sol.x-b)),product_bound)


def put(name,num,drop,minimum,err,product):
    results.append(dict(test=name,settings=num,variant=drop,minimum=minimum,
                        residual=err,max_product_collision=product))


def norm(v):
    return v/np.linalg.norm(v)


def complete(*items):
    A=np.array(items)
    assert np.linalg.norm(A@A.T-np.eye(len(items)))<1e-10
    tail=np.linalg.qr(A.T,mode="complete")[0][:,len(items):].T
    return np.vstack([A,tail])


a,b,e,h=np.eye(4)
def chain(w,calibrated):
    # Work in the three-space perpendicular to w. A lies on the first axis.
    x=norm(a-w[0]*w)
    y=np.sign(w[1])*norm(w[1]*a-w[0]*b)
    frames=[]
    if not calibrated:
        frames.append(complete(y,norm(w[0]*a+w[1]*b),e,h))
    for j in range(12):
        c=x@y
        u,v=norm(x+y),norm(x-y)
        z=complete(w,u,v)[-1]
        f=np.sqrt((1+c)/2)
        g=np.sqrt((1-c)/2)
        l=2*c/(1-c)
        shift=0. if l>1-1e-12 else np.arcsinh(np.sqrt((1-l)/(l+2*c/(1+c))))
        k=np.sqrt(c)*np.exp(shift)
        m=c/k
        new=[]
        for sign in [1,-1]:
            r=norm(-g*u+f*v+sign*k*z)
            s=norm(g*u+f*v-sign*m*z)
            t=norm((k+m)/(2*g)*u+(m-k)/(2*f)*v+sign*z)
            frames.append(complete(w,r,s,t))
            if j or not calibrated:
                frames.append(complete(w,r,x) if j else complete(a,r))
            frames.append(complete(w,s,y))
            new.append(t)
        x,y=new
        if c<=1/3+1e-10:
            assert abs(x@y)<1e-10
            frames.append(complete(w,x,y))
            return frames
    raise ValueError("chain too long")


def identify(v):
    return tuple(np.round(v*np.sign(v[np.flatnonzero(abs(v)>1e-9)[0]]),9))


def check(name,frames,calibrated,drop=-1):
    keys={}
    coords=[]
    ids=[]
    for i,F in enumerate(frames):
        if i==drop:continue
        assert np.linalg.norm(F@F.T-np.eye(4))<1e-9
        key=[]
        for ray,r in enumerate(F):
            value=identify(r)
            if value not in keys:
                keys[value]=len(keys)
                coords.append(r)
            key.append(keys[value])
            if drop==-1:
                framesout.append(dict(test=name,setting=i,output=ray,ray=key[-1],
                            a=r[0],b=r[1],empty1=r[2],empty2=r[3]))
        ids.append(key)
    # Variables: event (A=i,B=j) depends only on the ordered pair, including
    # i=j. Local one-item marginal variables are shared across all settings.
    pairs=sorted({(i,j) for F in ids for i in F for j in F})
    idx={edge:k for k,edge in enumerate(pairs)}
    v=len(pairs)
    t=v+2*len(keys)
    coef=[];rhs=[]
    obj=np.zeros(t+1);obj[t]=1
    def eq(row,b):
        coef.append(row);rhs.append(b)
    for F in ids:
        for i in F:
            eq([(idx[i,j],1) for j in F]+[(v+2*i,-1)],0.)
            eq([(idx[j,i],1) for j in F]+[(v+2*i+1,-1)],0.)
        eq([(v+2*i,1) for i in F],1.)
    if calibrated:
        for i,r in enumerate(coords):
            for j in range(2):
                eq([(v+2*i+j,1)],r[j]**2)
    else:
        eq([(idx[ids[0][0],ids[0][1]],1)],1.)
    def matrix(rows):
        triplets=[(i,j,a) for i,row in enumerate(rows) for j,a in row]
        i,j,q=zip(*triplets)
        return coo_matrix((q,(i,j)),shape=(len(rows),t+1)).tocsr()
    H=matrix(coef)
    C=matrix([[(idx[i,i],1.) for i in F]+[(t,-1.)] for F in ids])
    # A passing product assignment also tests the event identifications.
    product=np.r_[[coords[i][0]**2*coords[j][1]**2 for i,j in pairs],
                  np.array(coords)[:,:2].ravel()**2,0.]
    assert np.max(abs(H@product-rhs))<1e-8
    prop=max(C@product)
    sol=linprog(obj,A_eq=H,b_eq=rhs,A_ub=C,b_ub=np.zeros(len(ids)),
                options={"primal_feasibility_tolerance":1e-10,"dual_feasibility_tolerance":1e-10})
    assert sol.success
    error=max(max(abs(H@sol.x-rhs)),max(C@sol.x),-min(sol.x))
    assert error<1e-8
    print(name,len(ids),drop,sol.fun,error,prop)
    if name=="five":assert abs(sol.fun-(q/2 if drop==-1 else 0))<1e-8
    if name=="full":assert len(ids)==223 and sol.fun>=1/1025-1e-9
    put(name,len(ids),drop,sol.fun,error,prop)


peres()
q=(3-2*np.sqrt(2))**2
p=(1-q)/2
small=chain(np.sqrt(p)*a+np.sqrt(q)*b+np.sqrt(p)*e,True)
for j in range(-1,len(small)):
    check("five",small,True,j)
W=np.array([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])/2
large=[np.eye(4),W]
for w in W:
    T=chain(w,False)
    for M in T:
        k={identify(r) for r in M}
        if all({identify(r) for r in F}!=k for F in large):
            large.append(M)
check("full",large,False)
save("finitecollision-data",results)
save("finitecollision-frames",framesout)
print(len(results),len(framesout))
