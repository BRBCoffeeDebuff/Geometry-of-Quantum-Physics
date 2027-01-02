"""One laboratory, two arm readings. Independent checks of the two real overlaps."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm,null_space

name='twolags'
rng=np.random.default_rng(75017)
pi=np.pi
a=.30
h=np.arcsin(a)/2
k=np.cos(2*h)
d=pi/4
c,s=np.cos(h),np.sin(h)
P=np.array([c,s,0,0],complex)
Q=np.array([0,0,s,c],complex)
A=(P+Q)/np.sqrt(2)
B=np.array([1,0,0,1],complex)/np.sqrt(2)
C=np.array([c,-1j*s,1j*s,c])/np.sqrt(2)
axes=np.array([[[0.,1.],[1.,0.]],[[0.,-1j],[1j,0.]]])
X,Y=[np.kron(m,np.eye(2)) for m in axes]
M=(X+Y)/np.sqrt(2)


def gen(x,y,t):
    return 1j*(np.outer(y,x.conj())-np.outer(x,y.conj()))/np.sin(t)


def p0(z):
    return np.linalg.norm(z[:len(z)//2])**2


def score(abc):
    return sum(np.vdot(z,m@z).real for z,m in zip(abc,[X,-np.sqrt(2)*k*M,Y]))


def ceiling(r1,r2):
    b=(1+r2)/2
    return np.sqrt(2)*(np.sqrt(max(0.,(b+k)**2-4*k*r1*r1))+1-b+2*np.sqrt(b*(1-b)))


def same_step(x,y,z):
    # The two pairs must have equal Gram matrices for this isometry.
    U=np.column_stack((x,y))
    V=np.column_stack((y,z))
    assert np.linalg.norm(U.conj().T@U-V.conj().T@V)<1.e-9
    W=V@np.linalg.pinv(U)+null_space(V.conj().T)@null_space(U.conj().T).conj().T
    assert np.linalg.norm(W.conj().T@W-np.eye(len(W)))<1.e-9
    assert np.linalg.norm(W@U-V)<1.e-9
    return W


H0,H1,H2=gen(P,A,d),gen(A,B,h),gen(B,C,h)
U0=expm(-1j*d*H0)
full=expm(-1j*h*H2)@expm(-1j*h*H1)@U0
early=expm(-2j*h*H0)
forward=early@P
echo=U0.conj().T@full@P
assert np.linalg.norm(full@P-C)<1.e-10
assert abs(p0(forward)-k*k)<1.e-10 and abs(p0(echo)-c*c)<1.e-10
assert abs(np.vdot(P,echo)-c*c)<1.e-10
data=[]
for label,x,y,z in [('first',P,expm(-1j*h*H0)@P,forward),('middle',U0@P,
        expm(-1j*h*H1)@U0@P,full@P)]:
    r1=np.vdot(x,y).real
    r2=np.vdot(x,z).real
    W=same_step(x,y,z)
    data.append(dict(triple=label,r1=r1,r2=r2,score=score((x,y,z)),bound=ceiling(r1,r2),
              common_step_error=np.linalg.norm(W@W@x-z),global_return=abs(r2)**2,
              arm_return=p0(forward if label=='first' else echo)))
assert score((A,B,C))>ceiling(c,k)
# A constant shift of generator changes a coherent real overlap but not the arm.
for phase in [0.,.5,1.2,2.7]:
    q=expm(-2j*h*(H0+phase*np.eye(4)))@P
    assert abs(p0(q)-k*k)<1.e-10 and abs(np.vdot(P,q).real-k*np.cos(2*h*phase))<1.e-10
save(name+'-data',data)
# Keep only r2. Orthogonal partner flags make the adjacent inner products zero.
theta=.5*np.arcsin(np.sqrt(2)*a)
v=np.array([np.cos(theta),np.exp(1j*pi/4)*np.sin(theta)])
x=np.kron(v,[1.,0.,0.])
y=np.kron([1.,0.],[0.,0.,1.])
z=np.kron(v,[k,a,0.])
same_step(x,y,z)
assert abs(np.vdot(x,z)-k)<1.e-10
for Z,op,val in zip([x,y,z],[axes[0],sum(axes)/np.sqrt(2),axes[1]],[a,0.,a]):
    assert abs(np.vdot(Z,np.kron(op,np.eye(3))@Z)-val)<1.e-10
# Random homogeneous steps, even with arbitrarily changed common origins.
null=[]
for i in range(240):
    D=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    H=(D+D.conj().T)*rng.uniform(.01,25.)
    spec,R=np.linalg.eigh(H)
    def apply(t):
        return (R*np.exp(-1j*spec*t))@R.conj().T
    t0=rng.uniform(0.,5.)
    v=apply(t0)@P
    trip=[apply(d+j*h)@v for j in range(3)]
    r1=np.vdot(v,apply(h)@v).real
    r2=np.vdot(v,apply(2*h)@v).real
    U=apply(d).conj().T@apply(d+2*h)
    err=np.linalg.norm(U-expm(-2j*h*H))
    bound=ceiling(r1,r2)
    assert score(trip)<=bound+1.e-8 and err<1.e-8
    null.append(dict(run=i,origin=t0,r1=r1,r2=r2,score=score(trip),bound=bound,
                     direct=p0(apply(2*h)@v),echo=p0(U@v),operator_error=err))
save(name+'-null',null)
# All these generators have the same measured short returns. A tiny time mismatch matters.
aliases=[]
for m in [0,1,5,10,20,40,80,160,320,640]:
    f=1+2*pi*m/h
    phase=f*2*h
    direct=np.cos(phase)**2
    pert=np.cos(phase-.0001*f)**2
    assert abs(direct-k*k)<1.e-8
    aliases.append(dict(m=m,frequency=f,variance=f*f,R1=np.cos(h*f),R2=np.cos(phase),
                        correct=direct,mismatch=pert,diff=pert-direct))
save(name+'-aliases',aliases)
# A constant drive with a fresh random sign instead of the true inverse.
fast=pi/(4*h)
fresh=.5*(np.cos(2*h*fast)**2+np.cos(2*(d+h)*fast)**2)
n=4096
cut=.0003+np.sqrt(np.log(1000)/n)
tests=[]
for label,left,right in [('fixed',.5,.5),('fixed adverse',.5-.00015,.5+.00015),
                      ('switched',k*k,c*c),('switched adverse',k*k+.00015,c*c-.00015),
                      ('inverse too long',k*k,np.cos(2*h-.16)**2),
                      ('fresh inverse',0.,fresh),('delay alias',k*k,aliases[6]['mismatch'])]:
    values=(rng.binomial(n,right,20000)-rng.binomial(n,left,20000))/n
    tests.append(dict(law=label,n=n,direct=left,echo=right,difference=right-left,
                      simulated=values.mean(),cut=cut,reject=(values>cut).sum(),repeats=len(values)))
save(name+'-trials',tests)
fig,(l,r)=figure(name,'Does the same delay give the same return?',(11.7,4.2))
j=np.arange(3)
left=[k,k*k,k*k]
right=[c*c,c**4,c*c]
l.bar(j-.17,left,width=.34,label='Short run',color=blue)
l.bar(j+.17,right,width=.34,label='Across the switch',color=orange)
l.set_xticks(j,['Real overlap','Full return','Initial arm'])
l.set(ylim=(.87,1.035),ylabel='Mean or fraction (expanded scale)',title='The three comparisons give different signals')
l.legend(ncol=2,fontsize=8,loc='upper center',bbox_to_anchor=(.5,.96))
x=np.linspace(-.0001,.0001,401)
for m,col in [(0,blue),(20,green),(80,orange)]:
    f=1+2*pi*m/h
    r.plot(1.e6*x,np.cos(f*(2*h-x))**2-k*k,label='Alias '+str(m),color=col,lw=2)
r.axhline(cut,color=gray,ls=':',label='Rejection threshold')
r.set(xlabel='Extra inverse duration in millionths of one time unit',
      ylabel='Echo minus direct arm fraction',title='A timing mismatch can imitate the effect')
r.legend(fontsize=8,loc='lower right')
finish(fig,name)
