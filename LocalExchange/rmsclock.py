"""An all-frequency certificate checked using integer arithmetic."""
from fractions import Fraction as Fr
from math import factorial as fac
from common import np,save,figure,finish,blue,orange,green,gray

name='rmsclock'
rng=np.random.default_rng(75016)
# Entries in units of 1e-5. Reflection in both indices leaves these arrays unchanged.
R=[[29069,-88695,43184,14702,-9790],
   [-88695,1384047,-1960503,658325,14702],
   [43184,-1960503,3821588,-1960503,43184],
   [14702,658325,-1960503,1384047,-88695],
   [-9790,14702,43184,-88695,29069]]
I=[[0,135262,-272004,138632,0],
   [-135262,0,192588,0,-138632],
   [272004,-192588,0,-192588,272004],
   [-138632,0,192588,0,-135262],
   [0,138632,-272004,135262,0]]
base=10**5
for i in range(5):
    for j in range(5):
        assert R[i][j]==R[j][i]==R[4-i][4-j]
        assert I[i][j]==-I[j][i]==I[4-i][4-j]


def pivots():
    # Real block form of the complex matrix. Use k0=.95394.
    # Require 1e-5 of extra room to cover the exact k.
    assert 95393**2<91*10**8<95394**2
    # 0.953935 < k < 0.953945 implies sqrt(2)*abs(k-k0)<1e-5.
    assert 953935**2<91*10**10<953945**2
    U=[[int(i%2==j%2)*R[i//2][j//2]-int(i==j) for j in range(10)] for i in range(10)]
    V=[[int(i%2==j%2)*I[i//2][j//2] for j in range(10)] for i in range(10)]
    U[1][1]+=18*base
    U[8][8]+=18*base
    U[2][3]=U[3][2]=-base
    U[4][5]=U[5][4]=95394
    V[4][5],V[5][4]=-95394,95394
    V[6][7],V[7][6]=base,-base
    A=[u+[-x for x in v] for u,v in zip(U,V)]+[v+u for u,v in zip(U,V)]
    assert A==[list(v) for v in zip(*A)]
    den=1
    out=[]
    for d in range(20):
        num=A[d][d]
        assert num>0
        out.append(dict(size=d+1,minor=num,pivot=num/den/base))
        for i in range(d+1,20):
            for j in range(d+1,20):
                x=A[i][j]*num-A[i][d]*A[d][j]
                assert x%den==0
                A[i][j]=x//den
        den=num
    return out


# Bound the two positive time constants using alternating series.
scale=10**12
h0,L0=152346327008,937744490405
def sinpoly(x,n):
    return sum((-1)**j*x**(2*j+1)/fac(2*j+1) for j in range(n+1))


assert sinpoly(2*Fr(h0-1,scale),6)<Fr(3,10)<sinpoly(2*Fr(h0+1,scale),7)
def atan(x,n):
    return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n+1))


def arcsin_half(n):
    from math import comb
    return sum(Fr(comb(2*j,j),2*(2*j+1)*4**j)*Fr(3,10)**(2*j+1) for j in range(n))


# Machin identity and a geometric upper bound on the positive arcsine tail.
lo=4*atan(Fr(1,5),11)-atan(Fr(1,239),4)+arcsin_half(14)
hi=4*atan(Fr(1,5),12)-atan(Fr(1,239),5)+arcsin_half(14)+Fr(3,10)**29
assert Fr(L0-1,scale)<lo<hi<Fr(L0+1,scale)
tt=[-L0,-h0,0,h0,L0]
den=10**18
def cosine(x):
    # cos(x/(100*scale)), x an integer. Outward bounds using fixed-point intervals.
    # Divide the angle by 256 and use the alternating series for cos.
    D=100*scale*256
    assert 3*x<=D
    A=x*x
    B=D*D
    low=high=den
    term=den
    for j in range(1,9):
        term*=A
        m=B**j*fac(2*j)
        val=(-1)**j*term
        low+=val//m
        high+=-((-val)//m)
    low-=1
    assert 3**18*fac(18)>den
    for _ in range(8):
        aa=0 if low<=0<=high else min(low*low,high*high)
        bb=max(low*low,high*high)
        low=(2*aa)//den-den
        high=-((-2*bb)//den)-den
    return low,high


def frequencies():
    # All functions are even. Certify a gap at i/100 from zero to twenty.
    coeff={}
    for i in range(5):
        for j in range(5):
            d=abs(tt[i]-tt[j])
            coeff[d]=coeff.get(d,0)+R[i][j]
    total=sum(abs(x) for x in coeff.values())
    assert Fr(total,base)<Fr(556*400-175,1000)
    curvature=Fr(1112,1000)+sum(Fr(abs(y)*(d+2)**2,scale**2*base) for d,y in coeff.items())
    allowance=curvature/80000+Fr(total*40,base*scale)
    checks=[]
    for i in range(2001):
        upper=0
        for d,y in coeff.items():
            low,high=cosine(d*i)
            upper+=y*(high if y>=0 else low)
        floor=Fr(556*i*i-175*10000,10**7)-Fr(upper,den*base)-allowance
        assert floor>0,(i,float(floor))
        checks.append(dict(energy=i/100,margin=float(floor),allowance=float(allowance)))
    return checks


save(name+'-minors',pivots())
freq=frequencies()
save(name+'-frequencies',freq)

from scipy.linalg import expm
from scipy.optimize import brentq
a=.30
h=np.arcsin(a)/2
L=np.pi/4+h
T=2*L
k=np.cos(2*h)
t=np.array([0,L-h,L,L+h,T])
c=np.array([1.,-np.sqrt(2)*k,1.])
angles=np.array([0,np.pi/4,np.pi/2])
def signs(paths):
    a,b=paths[0:2,1:4],paths[2:4,1:4]
    return 2*np.real(np.exp(-1j*angles)*np.sum(a.conj()*b,axis=0))
def spec(high):
    def test(d):
        w=(1-d*d)/(high**2-d*d)
        return (1-w)*np.cos(T*d)+w*np.cos(T*high)
    d=brentq(test,.69,.96,xtol=2.e-15)
    w=(1-d*d)/(high**2-d*d)
    E=np.array([d,-d,high,-high])
    u=np.sqrt(np.array([1-w,1-w,w,w])/2)
    S=u[:,None]*np.exp(-1j*E[:,None]*t)
    A=S[:,[0,4]]
    # Two complementary directions from cosine and sine parity at the middle.
    e0=np.sqrt(1-w)*np.cos(L*d)
    e1=np.sqrt(w)*np.cos(L*high)
    o0=np.sqrt(1-w)*np.sin(L*d)
    o1=np.sqrt(w)*np.sin(L*high)
    N=np.exp(-1j*L*E[:,None])*np.array([[e1,o1],[e1,-o1],[-e0,-o0],[-e0,o0]])
    assert np.linalg.norm(N.conj().T@A)<1.e-9
    return E,w,S,A,N
def embed(A,N,z):
    a,b,d,e,f,g=z
    W=np.array([[np.exp(1j*b)*np.cos(a),-np.sin(a)],
                [np.sin(a),np.exp(-1j*b)*np.cos(a)]])
    U=np.exp(1j*g)*np.array([[np.exp(1j*e)*np.cos(d),-np.exp(-1j*f)*np.sin(d)],
               [np.exp(1j*f)*np.sin(d),np.exp(-1j*e)*np.cos(d)]])
    V=np.eye(4,dtype=complex)
    V[2:,2:]=W
    return V[:,[0,2]]@A.conj().T+V[:,[1,3]]@U@N.conj().T

# Chosen once in an exploratory optimization, held fixed even in the tails.
z=np.array([-1.28915316,np.pi/4,-3*np.pi/4,1.09390792,1.09390792-np.pi/2,-1.11289864])
Z=(np.array(R)+1j*np.array(I))/base
rows=[]
ham=[]
for high in [2.,3.,4.,4.4,4.5,5.,6.,12.3,25.,100.,1000.]:
    E,w,S,A,N=spec(high)
    Q=embed(A,N,z)
    H=(Q*E)@Q.conj().T
    v0=np.eye(4)[:,0]
    psi=np.array([expm(-1j*x*H)@v0 for x in t]).T
    variance=np.linalg.norm(H@v0)**2-abs(v0@H@v0)**2
    err=max(abs(variance-1.),np.linalg.norm(psi-Q@S),np.linalg.norm(psi[:2,-1]),
            np.linalg.norm(Q.conj().T@Q-np.eye(4)))
    readings=signs(psi)
    score=c@readings
    mid=np.trace(psi.conj()@Z@psi.T).real
    assert err<1.e-8 and score<=mid+1.e-8 and mid<=.381+1.e-8
    rows.append(dict(high=high,low=E[0],tail=w,variance=variance,early=readings[0],
                center=readings[1],late=readings[2],score=score,certificate=mid,error=err))
    if high==4.4:
        assert .3638<score<.364
        control=readings.copy()
        for i in range(4):
            for j in range(4):
                ham.append(dict(row=i,col=j,real=H[i,j].real,imag=H[i,j].imag))
save(name+'-data',rows)
save(name+'-generator',ham)
# A constant two-mode drive exactly transfers the arms after a half turn.
slow=np.cos(2*(t[1:4]-L)*np.pi/(2*T))*np.cos(angles-np.pi/4)
fast=-np.cos(2*(t[1:4]-L)*5*np.pi/(2*T))*np.cos(angles-np.pi/4)
assert c@fast>.9 and c@slow<.02
n=16384
cut=.381+36*1.e-4+.008*sum(abs(c))+np.sqrt(2*c@c*np.log(1000)/n)
trials=[]
for law,u,b in [('two',slow,1),('broad',control,0),('broad adverse',control,1),
                 ('switched',[.3,0.,.3],0),('switched adverse',[.3,0.,.3],-1),
                 ('over budget',fast,0)]:
    p=(1+np.asarray(u))/2+.003*b*np.sign(c)
    scores=(2*rng.binomial(n,p,size=(20000,3))/n-1)@c
    trials.append(dict(law=law,n=n,exact=c@u,mean=scores.mean(),cut=cut,
                       reject=(scores>cut).sum(),repeats=len(scores)))
save(name+'-trials',trials)
fig,(left,right)=figure(name,'A fixed drive still has a limit when high frequencies are allowed',(11.4,4.3))
left.semilogy([r['energy'] for r in freq],[r['margin'] for r in freq],color=blue,lw=2)
left.set(xlabel='Absolute energy relative to the mean',ylabel='Proved positive margin',
         title='Check between samples and beyond the last one',xlim=(0,20))
left.text(.96,.06,'Beyond 20 the quadratic dominates',ha='right',
          transform=left.transAxes,fontsize=8)
labels=['Two modes','Four modes\nwith a tail','Upper bound\none drive','Switched\nexample']
bars=right.bar(range(4),[slow@c,control@c,.381,.6],color=[green,green,blue,orange],width=.62)
right.bar_label(bars,fmt='%.3f',padding=3)
right.axhline(np.sqrt(2)*.3,ls=':',color=gray)
right.text(-.37,.44,'Pure two-mode limit with switching',fontsize=8,color=gray)
right.set_xticks(range(4),labels,fontsize=9)
right.set(ylabel='Three-reading score',title='One unit of variance available',ylim=(0,.695))
finish(fig,name)
