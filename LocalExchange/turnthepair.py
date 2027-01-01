"""Sharp normalized rotation signal of the 79A mixtures. Rational certificates."""
from common import np,save,figure,finish,blue,gray,green,orange
from scipy.special import eval_legendre as P,roots_legendre
from fractions import Fraction as F
from math import comb,pi,sqrt,ceil,log
name='turnthepair'
rng=np.random.default_rng(79002)
class Poly:
    def __init__(self,c):
        self.coef=list(map(F,c))
        while len(self.coef)>1 and self.coef[-1]==0:self.coef.pop()
    def __add__(self,other):
        if not isinstance(other,Poly):other=Poly([other])
        a,b=self.coef,other.coef
        return Poly([(a[j] if j<len(a) else 0)+(b[j] if j<len(b) else 0)
                     for j in range(max(len(a),len(b)))])
    __radd__=__add__
    def __mul__(self,other):
        if not isinstance(other,Poly):return Poly([x*other for x in self.coef])
        v=[F(0)]*(len(self.coef)+len(other.coef)-1)
        for i,x in enumerate(self.coef):
            for j,y in enumerate(other.coef):v[i+j]+=x*y
        return Poly(v)
    __rmul__=__mul__
    def __sub__(self,other):return self+other*(-1)
    def __pow__(self,n):
        assert n==2
        return self*self
    def __call__(self,x):
        v=self.coef[-1]
        for c in reversed(self.coef[:-1]):v=x*v+c
        return v
    def deriv(self):return Poly([j*x for j,x in enumerate(self.coef) if j])
s=Poly([0,1])
one=Poly([1])
def legs(x,n):
    t=[one,x]
    for i in range(2,n+1):t.append((x*t[-1]*(2*i-1)-t[-2]*(i-1))*F(1,i))
    return t
p=legs(s,23)
u=legs(one-s*s*2,23)
def num(j):
    return (one-u[j])*2+(s*s*4-s*p[j]*8)*(j%2)
den=(one+s)**2
def bern(g,l,r):
    # Bernstein polynomial coefficients after affine substitution
    poly=g(one*l+s*(r-l))
    v=poly.coef
    n=len(v)-1
    assert all(isinstance(x,(F,int)) for x in v)
    return [sum(v[j]*F(comb(i,j),comb(n,j)) for j in range(i+1)) for i in range(n+1)]
def certify(g,l,r,goal,degree):
    b=bern(g,l,r)
    assert min(b)>0,(goal,l,r,degree,float(min(b)))
    cert.append(dict(claim=goal,left=l,right=r,degree=degree,bernstein_minimum=min(b),decimal=float(min(b))))
cert=[]
for j,l,r in [(2,0,370),(8,380,445),(14,445,460),(6,460,600),(4,600,850),(2,850,1000)]:
    certify(den*F(765,1000)-num(j),F(l,1000),F(r,1000),'below .765',j)
for j,sign in [(2,1),(8,-1)]:
    certify((num(j).deriv()*den-num(j)*den.deriv())*sign,F(37,100),F(38,100),'derivative sign '+str(sign),j)
def vals(j,t):return num(j)(t)/den(t)
lo=F(37424303909034,10**14)
hi=lo+F(1,10**14)
assert vals(2,lo)<vals(8,lo) and vals(2,hi)>vals(8,hi)
assert F('0.7652984823080')<vals(2,lo)<vals(2,hi)<F('0.7652984823081')
z=(s**2)*(one-s**2)
poly=z*(one-5*z)*(39*z*z-13*z+one)*132
assert (poly-(num(8)-num(2))).coef==[F(0)]
for j in range(3,24):
    if j!=8:certify(num(j)-den*F(77,100),F(37424,10**5),F(37425,10**5),'above .77',j)
def tail(x):
    return sum(comb(12,k)*x**(24-2*k)*(1-x*x)**k*F(comb(2*k,k),4**k) for k in range(13))
a,b=tail(F('.727')),tail(F('.38'))
assert a<F('.242') and b<F('.175')
assert min(2*(1-a),2*(1-a)+4*F('.37')**2-8*F('.38')*b)>F('.79')*F('1.38')**2
save(name+'-proof',cert)

opt=sqrt((1-sqrt(1-4*(13-sqrt(13))/78))/2)
def lam(x,j):
    return (2*(1-P(j,1-2*x*x))+(j%2)*(4*x*x-8*x*P(j,x)))/(1+x)**2
assert float(lo)<opt<float(hi)
assert max(abs(float(vals(j,lo))-lam(float(lo),j)) for j in range(2,24))<1e-12
# Deterministic and random rotations for zonal harmonics. The polar axis,
# expressed in the test frame, suffices to rotate a zonal test function.
def setup(x,u,v):
    a=np.sqrt(1-x*x)*u
    return np.stack([a+x*v,a-x*v,v,-v])
def defect(x,r):
    return (r[0]-r[1]-x*(r[2]-r[3]))/(1+x)
def quadrature(n):
    t,w=roots_legendre(n)
    a=2*pi*np.arange(2*n+1)/(2*n+1)
    q=np.sqrt(1-t*t)[:,None]*np.exp(1j*a)
    return q.real,q.imag,w[:,None]/(2*(2*n+1))
nr=100000
Z=rng.normal(size=(nr,3))
Z/=np.linalg.norm(Z,axis=1)[:,None]
res=[]
for x in [0,.0075,.5,1/sqrt(2),.81963,opt,1]:
    tests=[]
    for n in [8,16,32]:
        u,v,w=quadrature(n)
        tests.append((setup(x,u,v),w))
    random=setup(x,Z[:,0],Z[:,1])
    for j in range(13):
        e=0. if j<2 else lam(x,j)/(2*j+1)
        a,b,c=[np.sum(w*defect(x,P(j,z))**2) for z,w in tests]
        m=np.mean(defect(x,P(j,random))**2)
        assert max(abs(b-e),abs(c-e))<1e-9 and abs(m-e)<.025
        res.append(dict(distance=x,degree=j,expected=e,order8=a,order16=b,order32=c,random=m,
                         abs_error=abs(c-e),sample_error=abs(m-e)))
save(name+'-data',res)
xs=np.linspace(.0,1.,1001)
j=np.arange(2,101)
L=lam(xs[:,None],j)
save(name+'-scan',[dict(distance=x,min_through_100=max(0,row.min()),degree=j[row.argmin()]) for x,row in zip(xs,L)])
# Control at a special angle on a single real circle. Angular harmonics of
# order 6 slip past every rotated comparison on that circle.
angles=np.linspace(0,2*pi,1001)
t=np.pi/6
val=.5+.4*np.cos(6*(angles[None,:]+np.array([[t],[-t],[pi/2],[-pi/2]])))
circle=np.max(abs(defect(.5,val)))
assert circle<2e-14
control=[]
for x in [.5,opt,1/sqrt(2)]:
    r=setup(x,Z[:,0],Z[:,1])
    # Put the exceptional point on the first vertex in one deliberate orientation.
    zero=(r==1).astype(float)
    assert not zero.any()
    control.append(dict(distance=x,point_random=np.max(abs(defect(x,zero))),point_target=1/(1+x),
                        harmonic6_sphere=np.mean(defect(x,.5+.4*P(6,r))**2),
                        circle6_worst=circle if x==.5 else 'untested'))
save(name+'-controls',control)
# A prospective size estimate. Two independent signed pairs use four
# independent launches per random rotation. Bounded score in [-1,1].
trials=[]
for rms in [.05,.1,.2]:
    for key,gap in [('square',.30923888),('new',.76529848)]:
        mu=gap*rms*rms
        for bias in [0,.001]:
            # Allow a systematic error in each signed expectation, same for both repetitions.
            # Under the null E(score)<=bias^2, under the alternative >=(sqrt(mu)-bias)^2.
            null=bias*bias
            lower=max(0,sqrt(mu)-bias)**2
            assert lower>null
            m=ceil(8*log(1000)/(lower-null)**2)
            trials.append(dict(shape=key,rms=rms,bias=bias,null=null,lower=lower,threshold=(lower+null)/2,
                       groups=m,launches=4*m,one_sided_risk=.001))
save(name+'-trials',trials)
# Independent coin-and-flag simulation using two pulse choices per recipe.
# f=.5+sqrt(5)*.1 P2 has RMS non-affine part .1.
results=[]
for degree in [1,2,8]:
    x=opt
    r=setup(x,Z[:,0],Z[:,1])
    f=.5+.1*sqrt(2*degree+1)*P(degree,r)
    assert 0<=f.min()<=f.max()<=1
    def draw():
        a=np.where(rng.random(nr)<x/(1+x),f[3],f[0])
        b=np.where(rng.random(nr)<x/(1+x),f[2],f[1])
        return (rng.random(nr)<a).astype(int)-(rng.random(nr)<b).astype(int)
    q1=draw();q2=draw()
    truth=0 if degree==1 else .01*lam(x,degree)
    assert abs(np.mean(q1*q2)-truth)<.025
    results.append(dict(degree=degree,n=nr,target=truth,direct=np.mean(defect(x,f)**2),
                          sample=np.mean(q1*q2),se=np.std(q1*q2,ddof=1)/sqrt(nr),wrong_reuse=np.mean(q1*q1)))
save(name+'-counts',results)
fig,(a,b)=figure(name,'One shape, repeated at every orientation',(11.4,4.35))
x=opt
r=sqrt(1-x*x)
t=np.linspace(0,2*pi,400)
a.plot(np.cos(t),np.sin(t),color=gray,lw=1)
a.plot([r,0],[x,-1],'o-',lw=2.5,color=blue,label='List A')
a.plot([r,0],[-x,1],'o-',lw=2.5,color=orange,label='List B')
a.scatter([r/(1+x)],[0],color=green,s=55,zorder=6)
a.text(.24,0,'Same mean',ha='center',va='center',color=green)
for y0,sign in [(-1,'−'),(1,'+')]:
    a.text(-.08,1.1*y0,sign+'   27.23%',ha='center',va='center',fontsize=9.5)
    a.text(r+.05,y0*x,('u' if y0>0 else 'v')+'   72.77%',ha='left',va='center',fontsize=9.5)
a.set(aspect='equal',title='The most sensitive shape in this family',xlim=(-1.3,1.78),ylim=(-1.25,1.25))
a.legend(frameon=False,loc='center left',fontsize=9)
a.axis('off')
for col,k in [(orange,2),(green,8)]:
    b.plot(xs,L[:,k-2],ls=':',color=col,lw=1.6,label=f'Degree {k}')
b.plot(xs,L.min(axis=1),color=blue,lw=2.3,label='Smallest through degree 100')
b.plot([opt],[lam(opt,2)],'o',color=blue)
b.axhline(.309238883164,color=gray,lw=1.3,ls='--',label='Best earlier square')
b.set(xlim=(0,1),ylim=(-.01,1.12),xlabel='Distance between the two main rays',
       ylabel='Mean square sensitivity',title='The two weakest signals meet at the optimum')
b.legend(fontsize=8,loc='upper center',ncol=2,bbox_to_anchor=(.5,-.165))
finish(fig,name)
