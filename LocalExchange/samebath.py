"""Recover the marginal of an auxiliary store while changing its energy per write."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.linalg import expm
name='samebath'
rng=np.random.default_rng(76003)
h=np.log(2.)
def probabilities(e,b):
    a=np.exp(-b*e)
    return a/a.sum()


def contact(e,P,E=2,angle=np.pi/2,rotation=None,leak=0):
    # Input sector = live signal, empty meter, partner. Output = exhausted signal,
    # meter with integral label q, partner, and optional unobserved fixed loss.
    n=len(e)
    m=int(E+max(e)+1)
    a=np.eye(n)
    U=np.eye(n,dtype=complex) if rotation is None else rotation
    assert np.linalg.norm(U@np.diag(e)-np.diag(e)@U)<1.e-10
    assert np.linalg.norm(U.conj().T@U-a)<1.e-10
    y=np.zeros((m,n,n),complex)
    for j in range(n):
        for k in range(n):
            if P[k,j]==0:continue
            q=int(E+e[j]-e[k]-leak)
            assert q>=0
            y[q,:,j]+=np.sqrt(P[k,j])*U[:,k]
    columns=y.reshape(m*n,n)
    assert np.linalg.norm(columns.conj().T@columns-a)<1.e-9
    H=np.r_[E+e,(np.arange(m)[:,None]+e+leak).ravel()]
    G=np.zeros((len(H),len(H)),complex)
    G[n:,:n]=1j*columns
    G[:n,n:]=-1j*columns.conj().T
    assert np.max(abs(G*(H[None,:]-H[:,None])))<1.e-9
    evol=expm(-1j*angle*(np.diag(H)+G))[:,:n]
    T=abs(evol[:n])**2
    amp=evol[n:].reshape(m,n,n)
    T+=np.sum(abs(amp)**2,axis=0)
    def read(b):
        law=probabilities(e,b)
        rho=(evol*law)@evol.conj().T
        partner=rho[:n,:n]+np.einsum('ijik->jk',rho[n:,n:].reshape(m,n,m,n))
        D=(abs(amp)**2)@law
        q=np.arange(m)
        mass=D.sum(axis=1)
        out=partner.diagonal().real.copy()
        err=np.max(abs(out-T@law))
        assert err<1.e-9
        Pmark=mass.sum()
        if Pmark==0:
            return dict(p=0.,mean='undefined',var='undefined',wrong=0.,
                        disturbance=np.linalg.norm(partner-np.diag(law),ord='nuc')/2,
                        correlated='undefined',heat=e@(out-law),error=err),law,out,mass
        expected=q@mass/Pmark
        wrong=mass[q!=E].sum()
        joint=D/Pmark
        product=np.outer(joint.sum(axis=1),joint.sum(axis=0))
        return dict(p=Pmark,mean=expected,var=((q-expected)**2)@mass/Pmark,wrong=wrong,
                    disturbance=np.linalg.norm(partner-np.diag(law),ord='nuc')/2,
                    correlated=np.sum(abs(joint-product))/2,heat=e@(out-law),error=err),law,out,mass
    return T,read


def flip(t):
    return np.array([[1-t,1.],[t,0.]])


e=np.arange(2)
# A cubic with roots 1, 1/2, 1/4 gives zero mean heat at both temperatures.
f=np.array([1/8,-7/8,7/4,-1.])/2
P=np.diag(1-abs(f))
for j,y in enumerate(f):
    P[j+int(np.sign(y)),j]=abs(y)
rotation=np.kron(np.eye(2),np.array([[1,1j],[1j,1]])/np.sqrt(2))
cases=[('full return',e,np.eye(2),{}),('stationary',e,flip(.5),{}),
       ('less exchange',e,.8*np.eye(2)+.2*flip(.5),{}),
       ('two means',np.arange(4),P,{}),
       ('degenerate',e.repeat(2),np.kron(flip(.5),np.eye(2)),dict(rotation=rotation)),
       ('partial',e,flip(.5),dict(angle=np.pi/4)),
       ('zero coupling',e,flip(.5),dict(angle=0.)),
       ('leak',e,np.eye(2),dict(leak=1)),
       ('changed input',e,np.eye(2),dict(E=3)),
       ('changed gate',e,flip(.5),{})]
rows=[]
tables={}
cost=[]
for label,levels,law,opts in cases:
    T,read=contact(levels,law,**opts)
    R,pi,A,mass=read(h)
    if label=='changed gate':
        _,read=contact(e,flip(.25))
    S,sig,B,_=read(2*h)
    x=np.exp(-h*levels)
    k=pi@x
    W=x**2@(A-pi)-2*k*x@(B-sig)
    exact=np.sum(T*pi[None,:]*(x[:,None]-x[None,:])**2)
    if label!='changed gate':
        assert abs(W-exact)<1.e-9
    else:
        assert abs(W)<1.e-9 and exact>.1
    if label=='stationary':
        assert np.linalg.norm(mass[1:4]-1/3)<1.e-9 and R['disturbance']<1.e-9
    if label=='two means':
        assert abs(R['heat'])+abs(S['heat'])<1.e-9 and W>.01
    rows.append(dict(case=label,**R,cold_disturbance=S['disturbance'],cold_heat=S['heat'],
                     observed=W,squared=exact,ratio=k))
    for j,t in enumerate(mass):
        cost.append(dict(case=label,q=j,marked=t))
    if len(levels)==2:
        tables[label]=(pi,A,sig,B,k)
save(name+'-data',rows)
save(name+'-deposits',cost)
N=2**16
tests=[]
for label,(pi,A,sig,B,k) in tables.items():
    r1=1-np.exp(-2*h)
    r2=2*k*(1-np.exp(-h))
    cut=.002+np.sqrt((r1*r1+r2*r2)*np.log(1000)/(2*N))
    Va=rng.binomial(N,A[1],size=20000)/N
    Vb=rng.binomial(N,B[1],size=20000)/N
    actual=-r1*(Va-pi[1])+r2*(Vb-sig[1])
    for bias in [.0,.002 if label=='full return' else -.002]:
        tests.append(dict(case=label,n=N,repeats=len(actual),bias=bias,median=np.median(actual+bias),
                       cut=cut,reject=sum(actual+bias>cut)))
save(name+'-trials',tests)
fig,(l,r)=figure(name,'An unchanged auxiliary store can hide a fluctuating deposit',(11.2,4.2))
for j,(lab,col) in enumerate([('full return',blue),('stationary',orange)]):
    a=np.array([v['marked'] for v in cost if v['case']==lab])
    l.bar(np.arange(1,4)+(2*j-1)*.17,a[1:],width=.32,color=col,
          label=['No exchange','Same auxiliary state'][j])
l.set(xticks=[1,2,3],xlabel='Energy received by the meter',ylabel='Probability',ylim=(0,1.32),
      title='The input carries two units every time')
l.legend(loc='upper center',fontsize=8,ncol=2)
p=np.linspace(.35,2.5,250)
initial=1/(1+2**p)
r.plot(p,initial,color=blue,lw=2,label='Before writing')
r.plot(p,(1-initial)/2,color=orange,lw=2,ls='--',label='After writing with exchange')
r.scatter([1,2,2],[1/3,.2,.4],s=35,color=green,zorder=4)
r.set(xlabel='Inverse temperature divided by log 2',ylabel='Excited fraction of the auxiliary',
      title='Cooling it reveals the exchange',ylim=(.13,.53))
r.legend(loc='upper center',fontsize=8,ncol=2)
finish(fig,name)
