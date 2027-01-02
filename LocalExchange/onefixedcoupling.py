"""One-time exchange. Independent complex amplitudes and three real invariants."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
from scipy.stats import binom

name='onefixedcoupling'
rng=np.random.default_rng(76024)
pi=np.pi
def spin(a,b):
    return np.array([2*(a.conj()*b).real,2*(a.conj()*b).imag,abs(a)**2-abs(b)**2])
def amplitude(a,b,kind,g):
    def rhs(_,v):
        a,b=v
        x,c=abs(a)**2,abs(b)**2
        N=x+c
        if kind=='boundary':
            # K=(x-1)(c-1) Y, Y=2 Im(a* b)
            F=(x-1)*(c-1)
            Y=2*(a.conj()*b).imag
            return -1j*g*np.array([(c-1)*Y*a-1j*F*b,(x-1)*Y*b+1j*F*a])
        X=2*(a.conj()*b).real
        if kind=='common':
            return -1j*(pi/2*np.array([b,a])+2*g*N*v)
        if kind=='speed':
            return -1j*(pi/2+g*(N-1))*np.array([b,a])-1j*g*X*v
        raise ValueError(kind)
    sol=solve_ivp(rhs,[0,1],np.array([a,b],complex),method='DOP853',rtol=2e-12,atol=1e-13)
    assert sol.success
    return sol.y[:,-1]
def mixer(a,b,theta):
    return np.array([np.cos(theta)*a-1j*np.sin(theta)*b,
                     np.cos(theta)*b-1j*np.sin(theta)*a])
def field(v,N):
    X,Y,D=v
    F=((N-2)**2-D**2)/4
    return np.array([2*F*D+D*Y**2,-D*Y*X,-2*F*X])
def act(v,N,g,steps):
    h=g/steps
    for _ in range(steps):
        k=field(v,N)
        l=field(v+k*h/2,N)
        m=field(v+l*h/2,N)
        n=field(v+m*h,N)
        v=v+h*(k+2*l+2*m+n)/6
    return v
def exchange(v):
    return np.array([v[0],-v[1],-v[2]])

# Uniform on the open triangle x+c<2, independent phases
n=16384
x,c=rng.random((2,n))*2
reflect=x+c>2
x[reflect]=2-x[reflect]
c[reflect]=2-c[reflect]
# Challenge both sides of both boundaries. Keep equality itself separate.
x=np.r_[x,np.tile(1+np.array([-1e-6,1e-6]),64),np.linspace(.01,.98,128)]
c=np.r_[c,np.linspace(.01,.98,128),np.tile(1+np.array([-1e-6,1e-6]),64)]
a=np.sqrt(x)*np.exp(2j*pi*rng.random(len(x)))
b=np.sqrt(c)*np.exp(2j*pi*rng.random(len(c)))
N=x+c
v=spin(a,b)
idx=np.r_[0:64,n:n+16,n+128:n+144]
checks=[]
g=.75
target=[]
for i in idx:
    ab=np.array([a[i],b[i]])
    first=amplitude(*ab,'boundary',g)
    last=amplitude(*(-1j*first[::-1]),'boundary',-g)
    ref=amplitude(*ab,'boundary',2*g)
    err=max(abs(last+1j*ref[::-1]))
    common=amplitude(*ab,'common',.44)
    slow=amplitude(*ab,'speed',.36)
    X=v[0,i]
    e1=max(abs(common+1j*ab[::-1]*np.exp(-.88j*N[i])))
    e2=max(abs(slow-mixer(*ab,pi/2+.36*(N[i]-1))*np.exp(-.36j*X)))
    rotated=np.exp(.78j)*ab
    cov=max(abs(amplitude(*rotated,'boundary',g)-np.exp(.78j)*first))
    norm=abs(sum(abs(last)**2)-N[i])
    assert max(err,e1,e2,cov,norm)<1e-8
    target.append(spin(*last))
    checks.append(dict(index=i,N=N[i],conjugation=err,phase=e1,speed=e2,covariance=cov,balance=norm))
save(name+'-controls',checks)
target=np.array(target).T
steps=[]
for m in [16,32,64,128,256]:
    vv=exchange(act(v[:,idx],N[idx],2*g,m))
    rev=exchange(act(vv,N[idx],2*g,m))
    err=max(abs(vv-target).ravel())
    steps.append(dict(steps=m,spin_error=err,reverse_error=np.max(abs(rev-v[:,idx])),
                      sphere=np.max(abs((vv**2).sum(0)-N[idx]**2))))
assert max(list(steps[-1].values())[1:])<1e-8
save(name+'-steps',steps)
records=[]
def describe(label,stored,returned):
    bad=((stored>=1)!=(x>=1))|((returned>=1)!=(c>=1))
    balance=np.max(abs(stored+returned-N))
    assert balance<1e-8
    r=dict(case=label,labels_wrong=bad[:n].sum(),edge_wrong=bad[n:].sum(),
           mse=np.mean((stored[:n]-x[:n])**2),max_error=np.max(abs(stored-x)),balance=balance)
    records.append(r)
    return r
# Ordered physical outputs are (returned,stored)
for tag,theta in [('linear',pi/2),('common phase',pi/2),('wrong angle',pi/2-.13),
                  ('depends on total',pi/2+.36*(N-1))]:
    y,z=mixer(a,b,theta)
    if tag=='common phase':
        y,z=y*np.exp(-.88j*N),z*np.exp(-.88j*N)
    describe(tag,abs(z)**2,abs(y)**2)
w=exchange(act(v,N,2*g,256))
assert max(abs((w*w).sum(0)-N**2))<1e-8
z,y=(N-w[2])/2,(N+w[2])/2
r=describe('conjugated',z,y)
assert r['labels_wrong']==0 and r['edge_wrong']==0 and r['mse']>.001
describe('no exchange',c,x)
save(name+'-data',records)
# One total action conceals the nonlinear speed dependence.
for n0 in (1.,1.4):
    x1=np.linspace(.01,n0-.01,99)
    a1,b1=np.sqrt(x1),np.sqrt(n0-x1)*np.exp(.71j)
    assert max(abs(abs(mixer(a1,b1,pi/2+.36*(abs(a1)**2+abs(b1)**2-n0))[1])**2-x1))<1e-9

shots=4000
cut=int(binom.isf(.001,shots,.005))+1
trials=[]
for pr in (.005,.02,.025,r['mse']):
    counts=rng.binomial(shots,pr,20000)
    trials.append(dict(flag_rate=pr,trials=shots,reject_at=cut,
                       reject=binom.sf(cut-1,shots,pr),miss=binom.cdf(cut-1,shots,pr),
                       simulated=np.mean(counts>=cut)))
assert trials[0]['reject']<=.001 and trials[1]['reject']>.95
save(name+'-trials',trials)
fig,(ax,bx)=figure(name,'The same threshold result can hide different motion',(10,4.2))
for p,stored,title,col in [(ax,x,'One polynomial interaction',blue),
                           (bx,z,'Exchange in changed coordinates',orange)]:
    p.scatter(x[:2000],stored[:2000],s=1.9,c=col,alpha=.45)
    p.axvline(1,c=gray,ls=':')
    p.axhline(1,c=gray,ls=':')
    p.set(xlim=(-.025,2.025),ylim=(-.025,2.025),xlabel='Incident action',
          ylabel='Stored action',title=title,xticks=[0,.5,1,1.5,2],yticks=[0,.5,1,1.5,2])
finish(fig,name)

# Orthographic view of the state sphere. Exchange is half a turn about X.
fig,(left,right)=figure(name,'What can a pair of on/off meters see?',(10.5,4.5))
fig.get_layout_engine().set(h_pad=.12)
az=.42
el=.27
def project(x,y,z):
    along=np.sin(az)*x+np.cos(az)*y
    return np.cos(az)*x-np.sin(az)*y,np.cos(el)*z-np.sin(el)*along,np.cos(el)*along+np.sin(el)*z
def line(p,x,y,z,col,width=1,style='-',alpha=1):
    a,b,d=project(x,y,z)
    p.plot(a,np.where(d<=0,b,np.nan),':',lw=width,color=col,alpha=alpha*.42)
    p.plot(a,np.where(d>=0,b,np.nan),ls=style,lw=width,color=col,alpha=alpha)
theta=np.linspace(0,2*pi,601)
for axis in (left,right):
    axis.set(aspect='equal',xlim=(-1.64,1.64),ylim=(-1.13,1.13))
    axis.axis('off')
    axis.fill(np.cos(theta),np.sin(theta),color='#f2f6f7')
    for j in np.arange(0,pi,pi/4):
        line(axis,np.sin(theta)*np.cos(j),np.sin(theta)*np.sin(j),np.cos(theta),gray,.65,alpha=.34)
    for z0 in (-.75,-.5,-.25,0,.25,.5,.75):
        radius=np.sqrt(1-z0*z0)
        line(axis,radius*np.cos(theta),radius*np.sin(theta),z0,gray,.65,alpha=.4)
    axis.plot(np.cos(theta),np.sin(theta),lw=1,color=gray)
    for sig,col in [(1,blue),(-1,orange)]:
        line(axis,np.sqrt(15/16)*np.cos(theta),np.sqrt(15/16)*np.sin(theta),sig*.25,col,2.1)
left.set_title('At total action 1.6, the threshold is 1',pad=12)
for z0,col,txt,pos in [(.25,blue,'First mode\nat threshold',(1.13,.42)),(-.25,orange,'Second mode\nat threshold',(1.13,-.43))]:
    left.annotate(txt,xy=(.9,z0-.08),xytext=pos,color=col,ha='left',va='center',fontsize=9,
                  arrowprops=dict(arrowstyle='-',color=col,lw=1))
left.text(0,.74,'First high',ha='center',fontsize=10,color=blue)
left.text(0,-.19,'Both low',ha='center',fontsize=10)
left.text(0,-.83,'Second high',ha='center',fontsize=10,color=orange)
right.set_title('Exchange turns one circle into the other',pad=12)
right.plot([-1.18,1.18],[.14,-.14],color=green,lw=1.8)
right.text(-1.23,.25,'Turn axis',ha='center',fontsize=9,color=green)
j=np.linspace(0,pi,601)
a0,b0,d0=project(0,np.sin(j),np.cos(j))
right.plot(a0,b0,color=green,lw=1.8)
right.annotate('',xy=(a0[352],b0[352]),xytext=(a0[314],b0[314]),
               arrowprops=dict(arrowstyle='-|>',color=green,lw=2,mutation_scale=17))
for j0,txt,side in [(0,'All in first',1),(pi,'All in second',-1)]:
    a0,b0,_=project(0,np.sin(j0),np.cos(j0))
    right.scatter(a0,b0,s=32,c=green,zorder=6)
    right.annotate(txt,xy=(a0,b0),xytext=(.91,.85*side),ha='left',va='center',fontsize=9,color=green,arrowprops=dict(arrowstyle='-',color=green,lw=.85))
finish(fig,name+'-sphere')
