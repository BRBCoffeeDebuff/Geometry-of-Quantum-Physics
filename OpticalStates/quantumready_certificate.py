"""Integer Bernstein proof on a closed arc of scores. No floating point decisions."""
from math import comb, lcm
from functools import lru_cache
import numpy as np


class Poly(dict):
    """Power basis in a,t,c with integer coefficients."""
    def __add__(self, other):
        ans=Poly(self)
        if isinstance(other,int):
            other={(0,0,0):other}
        for key,value in other.items():
            ans[key]=ans.get(key,0)+value
        return ans

    __radd__=__add__

    def __mul__(self, other):
        if isinstance(other,int):
            return Poly({k:other*v for k,v in self.items()})
        ans=Poly()
        for i,u in self.items():
            for j,v in other.items():
                key=tuple(x+y for x,y in zip(i,j))
                ans[key]=ans.get(key,0)+u*v
        return ans

    __rmul__=__mul__

    def __neg__(self):
        return -1*self

    def __sub__(self,other):
        return self+(-other)

    def __rsub__(self,other):
        return other+(-self)

    def diff(self,axis):
        ans=Poly()
        for i,u in self.items():
            j=list(i)
            if j[axis]:
                j[axis]-=1
                ans[tuple(j)]=u*i[axis]
        return ans


a,t,c=(Poly({tuple(int(i==j) for j in range(3)):1}) for i in range(3))
v,w,d=1-a*a,2-a,a*a*(1+2*a-2*a*a)
M=w*v*v*v*t*t+d*d*c*c+c*t*d*(w+v)*v+c*(w-v)*(w-v)*v*v
R=-2*d*c*c+c*t*(d-w*v-v*v)+2*c*(w-v)*v+v*v*t*t
H=v*v*v*v+d*v*v*t+d*d*c
P=((2-5*a)*v+4*a*a*w*c)*M*H-a*w*v*v*(v*v*t+2*d*c)*M+3*a*w*v*v*R*H
hess=[P.diff(i).diff(j) for i,j in ((1,1),(1,2),(2,2))]
degree=tuple(max(key[i] for key in P) for i in range(3))


@lru_cache(None)
def matrix(n,l,r):
    """Map powers on [l/100,r/100] to Bernstein coefficients, up to a common positive factor."""
    scale=lcm(*(comb(n,i) for i in range(n+1)))
    return np.array([[100**(n-j)*sum(comb(j,k)*l**(j-k)*(r-l)**k*
                     comb(i,k)*(scale//comb(n,k)) for k in range(min(i,j)+1))
                     for j in range(n+1)] for i in range(n+1)],dtype=object)


def basis(poly,box):
    b=np.zeros(tuple(n+1 for n in degree),dtype=object)
    for i,x in poly.items():
        b[i]=x
    for n,(l,r) in zip(degree,box):
        b=np.moveaxis(np.tensordot(matrix(n,l,r),b,axes=1),0,-1)
    return b


def split(b,axis):
    """de Casteljau at the midpoint, clearing a common denominator."""
    x=np.moveaxis(b,axis,0)
    n=len(x)-1
    left,right=[],[]
    for j in range(n+1):
        left.append(x[0]*2**(n-j))
        right.append(x[-1]*2**(n-j))
        x=x[:-1]+x[1:]
    return tuple(np.moveaxis(np.array(arr,dtype=object),0,axis) for arr in (left,right[::-1]))


def prove(values,level=0):
    if len(values)==1:
        if values[0].min()>=0:
            return 1,level
    else:
        x,y,z=values
        if x.min()>0 and (x*z-y*y).min()>0:
            return 1,level
    if level>=24:
        raise ValueError("uncertified region")
    halves=zip(*(split(b,(1,2,0)[level%3]) for b in values))
    children=[prove(child,level+1) for child in halves]
    return sum(r[0] for r in children),max(r[1] for r in children)


def power(x,n):
    h=Poly({(0,0,0):1})
    for _ in range(n):
        h=h*x
    return h


def substitute(poly,tn,td,cn,cd):
    # Clear denominators td^m cd^n after substituting t=tn/td and c=cn/cd.
    _,m,n=degree
    ans=Poly()
    for (i,j,k),val in poly.items():
        ans=ans+val*power(a,i)*power(tn,j)*power(td,m-j)*power(cn,k)*power(cd,n-k)
    return ans


def run():
    out=[]
    # Enclose the contact and the two distinct positive roots below 3/4.
    V=a*a-a+1
    tn=4*a*a*a-2*a*a-a+2
    td=4*a*V
    cn=v*v
    cd=a*td
    for poly in (P,P.diff(1),P.diff(2)):
        assert not any(substitute(poly,tn,td,cn,cd).values())
    # At the two roots, (p+lambda(q))^2=3p(1-p). Reduce modulo p^2-tp+c.
    # Denominator v^2+dq. Numerator p v^2+d c + w v q.
    A=v*v-w*v
    B=d*c+w*v*t
    E=v*v+d*t
    # Pair (coefficient of p, constant) for both squares.
    top=(A*A*t+2*A*B,B*B-A*A*c)
    low=(d*d*t-2*d*E,E*E-d*d*c)
    # p(1-p) = (1-t)p+c. Use the actual degree of this remainder if needed.
    l,h=low
    for poly in (top[0]-3*((1-t)*(l*t+h)+c*l),top[1]-3*(c*h-(1-t)*l*c)):
        assert all(j<=degree[1] and k<=degree[2] for i,j,k in poly)
        assert not any(substitute(poly,tn,td,cn,cd).values())
    for test in (100*tn-72*td,76*td-100*tn,100*cn-6*cd,10*cd-100*cn,
                 a*tn*tn-4*cn*td,9*cd-12*a*tn+16*cn):
        assert basis(test,((76,79),(0,100),(0,100))).min()>0
    for l,r in ((0,72),(72,76),(76,200)):
        for b,e in ((0,6),(6,10),(10,100)):
            middle=l==72 and b==6
            box=((76,79),(l,r),(b,e))
            passes,depth=prove([basis(poly,box) for poly in (hess if middle else [P])])
            out.append(dict(tmin=l,tmax=r,cmin=b,cmax=e,check="Hessian" if middle else "gap",
                            cells=passes,depth=depth))
    return out


if __name__=="__main__":
    print(degree,run())
