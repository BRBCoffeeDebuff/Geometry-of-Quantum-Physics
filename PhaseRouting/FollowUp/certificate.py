"""Integer a posteriori enclosures. No external dependencies. Do not use -O."""
from fractions import Fraction as F
from functools import lru_cache
import csv

S=10**22
L=18
# 3.1415926535897932384626 < pi < next decimal. Verify via Machin.
P=31415926535897932384626
def atan(z,n): return sum(F((-1)**j,(2*j+1)*z**(2*j+1)) for j in range(n))
assert P < S*(16*atan(5,20)-4*atan(239,7))
assert S*(16*atan(5,21)-4*atan(239,6)) < P+1

@lru_cache(None)
def mesh(T):
    m=4*T
    W=2*P//m
    C,D=S,0
    err=0
    steps=[]
    for i in range(m):
        co,si=[C],[D]
        for k in range(1,L+1):
            co.append(-W*si[-1]//(S*k))
            si.append(W*co[-2]//(S*k))
        C,D=sum(co),sum(si)
        assert sum(map(abs,co+si))<5*S
        err+=L*(L+1)+10+(W*(abs(co[-1])+abs(si[-1]))//S+1)
        # polynomial generator in local coordinate u in [0,1], h shifted by I/2
        a=[S*(-7*m**3+42*i*i*m-28*i**3)//(40*m**3),
           S*84*i*(m-i)//(40*m**3), S*42*(m-2*i)//(40*m**3), -28*S//(40*m**3)]
        b=[(S-co[0])//20]+[-v//20 for v in co[1:]]
        steps.append((a,b,err))
    return steps

def gap(x): return x/(x+F(7,10))-(1-x)/(F(13,10)-x)
def certificate(T,x):
    d=x/(x+F(7,10))
    e=(1-x)/(F(13,10)-x)
    u=int((d+e-1)*S//8)
    v=int((d-e)*S//8)
    # center, bright, dark as (real,imag), in units of 1/S.
    start=[S,0,0,0,0,0]
    error=0
    for a,b,trig in mesh(T):
        z=[[g] for g in start]
        for k in range(L):
            for j in (0,1):
                c,h,r=z[j],z[j+2],z[j+4]
                divisor=(1-2*j)*(k+1)*S
                z[1-j].append((sum(a[l]*c[k-l] for l in range(min(4,k+1)))+
                               sum(b[l]*h[k-l] for l in range(k+1)))//divisor)
                z[3-j].append((sum(b[l]*c[k-l] for l in range(k+1))+u*h[k]+v*r[k])//divisor)
                z[5-j].append((v*h[k]+u*r[k])//divisor)
        start=[sum(row) for row in z]
        assert sum(sum(map(abs,row)) for row in z)<6*S
        # Bound degrees >= L of H z via absolute coefficient sums.
        tail=0
        for j in (0,1):
            c,h,r=z[j],z[j+2],z[j+4]
            tail+=(abs(u)+abs(v))*(abs(h[L])+abs(r[L]))
            sc=sh=0
            for l in range(L+1):
                sc+=abs(c[L-l])
                sh+=abs(h[L-l])
                tail+=abs(b[l])*(sc+sh)
                if l<4: tail+=abs(a[l])*sc
        error+=3*L*(L+1)+tail//S+1+6*(L+8+trig)
    assert error*10**8<S
    a,b,c,d,e,f=start
    return (F(a*a+b*b,S*S),F((c+e)**2+(d+f)**2,2*S*S),
            F((c-e)**2+(d-f)**2,2*S*S)), F(error,S)

def cover(T,depth):
    stack=[(F(0),F(1),0)]
    n=0
    inside=unclear=F(0)
    while stack:
        l,h,k=stack.pop()
        x=(l+h)/2
        (c,a,b),err=certificate(T,x)
        n+=1
        # trace distance to true midpoint <= (2+err)*err in probability
        eps=3*err+T*max(gap(h)-gap(x),gap(x)-gap(l))/2
        if max(a,b)+eps<=F(3,4) and min(a,b)-eps>=F(1,5):
            inside+=h-l
        elif max(a,b)-eps>F(3,4):
            continue
        elif k==depth:
            unclear+=h-l
        else:
            stack.extend([(l,x,k+1),(x,h,k+1)])
    return n,inside,inside+unclear

if __name__=='__main__':
    with open('certified.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['T','tie_center_approx','amplitude_error_upper','evaluations','joint_lower','M75_upper'])
        for T in (8,32,128,512,2048):
            q,err=certificate(T,F(7,10))
            assert q[0]+3*err<F(1,100)
            n,lo,hi=cover(T,15) if T<=32 else ('','','')
            w.writerow([T,float(q[0]),'1e-8',n,lo,hi])
            print(T,float(q[0]),float(err),*([n,lo,hi] if n else []),flush=True)
            f.flush()
