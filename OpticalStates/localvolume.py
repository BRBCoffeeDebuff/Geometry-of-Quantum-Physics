"""Select a fixed local table using simulated means only. Normalization is exact."""
from itertools import combinations,product
import numpy as np
from scipy.optimize import brentq
from common import save
from tworeadings import extra,phi,delta,z,rot

BOX=np.array(list(product((-1,1),repeat=12))).reshape(-1,4,3)
SIGNS=np.array([(1,*s) for s in product((-1,1),repeat=3)],float).T
BALL=16/(3*np.sqrt(3))


def augment(T):
    return np.column_stack((T,np.ones(4)))


def determinant(T):
    return np.linalg.det(augment(T))


def corner_range(T,e):
    tables=np.empty((len(BOX),4,4))
    tables[:,:,:3]=T+e*BOX
    tables[:,:,3]=1
    val=np.linalg.det(tables)
    return val.min(),val.max()


def closest(T,e):
    low,high=corner_range(T,e)
    return max(low,-high,0.)


def library():
    states=[]
    for a in (0,1):
        for i in range(12):
            if a and i in (3,9): # x=0 so neither flag conveys anything
                continue
            x,y=z(i*delta)
            states.append((((i-a)%12,a),[x*(1-a),x*a,y,1.]))
    effects=[]
    for b in (0,1):
        for j in range(6):
            x,y=z(phi-j*delta)
            effects.append(((b,(j-b)%12),[x,x*(-1)**b,y]))
    return states,effects


def search():
    states,effects=library()
    A=np.array([v for _,v in states])
    B=np.array([v for _,v in effects])
    rows=np.array(list(combinations(range(len(A)),4)))
    cols=np.array(list(combinations(range(len(B)),3)))
    total=len(rows)*len(cols)
    rows=rows[abs(np.linalg.det(A[rows]))>1e-10]
    cols=cols[abs(np.linalg.det(B[cols]))>1e-10]
    # T augmented = A times blockdiag(B.T,1).
    directions=(np.linalg.inv(A[rows])@SIGNS)[:,:3,:]
    candidates=[]
    for c in cols:
        D=np.linalg.inv(B[c].T)@directions
        radius=1/np.max(np.abs(D).sum(axis=1),axis=1)
        ids=np.where(radius>radius.max()-1e-10)[0]
        determinants=np.abs(np.linalg.det(A[rows[ids]]))*abs(np.linalg.det(B[c]))
        for k,w in zip(ids,determinants):
            candidates.append((round(radius[k],10),round(w,10),tuple(rows[k]),tuple(c)))
    f=max(v[:2] for v in candidates)
    best=min(v for v in candidates if v[:2]==f)
    R,C=list(best[2]),list(best[3])
    T=A[R,:3]@B[C].T
    print("all, nonsingular, best radius, volume",total,len(rows)*len(cols),f)
    return [states[i][0] for i in R],[effects[j][0] for j in C],T


def main():
    pre,post,T=search()
    data=[]
    wave=np.zeros_like(T)
    for i,(u,a) in enumerate(pre):
        for j,(b,v) in enumerate(post):
            d=(u,a,b,0,0,0,0,0,0,v)
            wave[i,j]=np.cos(delta*sum(d)-phi)
            assert abs(extra(d)-T[i,j])<1e-12
            data.append(dict(i=i,j=j,initial=u,first=a,second=b,final=v,wave=wave[i,j],split=T[i,j]))
    save("localvolume-data",data)
    radius=1/np.max(np.abs(np.linalg.solve(augment(T),SIGNS)[:3]).sum(axis=0))
    sign=np.sign(determinant(T))
    min_det=lambda e: sign*corner_range(T,e)[int(sign<0)]
    edge=brentq(min_det,0,1,xtol=1e-13)
    assert abs(radius-edge)<1e-9
    assert abs(determinant(wave))<1e-12
    # A three-dimensional round ball with a regular tetrahedron and orthogonal readers.
    tetra=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
    assert abs(abs(determinant(tetra))-BALL)<1e-10
    assert abs(determinant(T[[1,1,2,3]]))<1e-10
    assert abs(abs(determinant(T[:,[1,0,2]]))-abs(determinant(T)))<1e-10
    # Even a shared classical coin can give rank three by switching between planar models.
    mix=(tetra*[1,1,0]+tetra*[0,1,1])/2
    assert abs(determinant(mix))>.1
    h=np.sqrt(2*np.log(24/.01)/20000)
    bias=.005
    ball_dist=brentq(lambda e:min_det(e)-BALL,0,edge)
    print("settings",pre,post,"D",determinant(T),"radius",radius,"ball threshold",ball_dist)
    print("joint radius",h+bias,"double budget minimum",closest(T,2*(h+bias)))
    curves=[]
    for tau in (1.,.9,.8,.6):
        for e in np.linspace(0,.55,111):
            curves.append(dict(transmission=tau,error=e,minimum=closest(T*tau,e)))
    save("localvolume-interval",curves)
    designs=[]
    for scale in (1.,.9,.8,.6):
        for cap in [0.,BALL]:
            s=closest(scale*T,2*(h+bias))
            designs.append(dict(transmission=scale,null_cap=cap,ideal_D=abs(determinant(scale*T)),
                                protected_lower=s,power_guaranteed=int(s>cap)))
    save("localvolume-power",designs)


if __name__=="__main__":
    main()
