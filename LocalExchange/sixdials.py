"""A finite product rule for the flag law of a three-path mixer."""
from common import np,save,figure,finish,blue,orange,green,gray

name='sixdials'
rng=np.random.default_rng(78005)
def angles(u):
    a=2*np.pi*u.copy()
    a[:,:3]=np.arcsin(np.sqrt(u[:,:3]))
    a[:,0]=np.arcsin(u[:,0]**.25)
    return a

def circuit(ang):
    a,b,c,h,p,q=ang.T
    def rot(i,j,t):
        R=np.tile(np.eye(3),(len(a),1,1))
        R[:,i,i]=R[:,j,j]=np.cos(t)
        R[:,j,i]=np.sin(t)
        R[:,i,j]=-np.sin(t)
        return R
    W=rot(1,2,c)*np.exp(1j*np.array([p*0,p,q]).T[:,None,:])
    W[:,2,:]*=np.exp(1j*h)[:,None]
    return rot(1,2,b)@rot(0,1,a)@W

def direct(ang,v):
    a,b,c,h,p,q=ang.T
    x,y,z=v
    s=y*np.exp(1j*p)*np.cos(c)-z*np.exp(1j*q)*np.sin(c)
    t=(y*np.exp(1j*p)*np.sin(c)+z*np.exp(1j*q)*np.cos(c))*np.exp(1j*h)
    r=x*np.sin(a)+s*np.cos(a)
    return np.array([x*np.cos(a)-s*np.sin(a),r*np.cos(b)-t*np.sin(b),r*np.sin(b)+t*np.cos(b)]).T

def check_grid(bits):
    # First input only. Count the exact pairs of midpoint settings giving one flag
    # by sorted searches for the two boundaries in the second setting.
    n=2**bits
    u=(np.arange(n)+.5)/n
    w=np.sqrt(u)
    t=3/7
    left=np.searchsorted(u,1-t/w,side='right')
    right=np.searchsorted(u,t/w,side='left')
    hits=np.where(1-w>=t,np.maximum(right-left,0),n-abs(right-left))
    return hits.sum()/n**2

rules=[]
for bits in range(1,19):
    n=2**bits
    r=check_grid(bits)
    rules.append(dict(bits=bits,positions=n,sole=r,error=abs(r-6/7),two_dial_bound=min(1,7/n),
        six_dial_bound=min(1,21/n),with_calibration=min(1,21/n+42*.000025)))
save(name+'-data',rules)
n=2**14
assert rules[13]['with_calibration']<.0025
v=np.array([1+1j,-2j,3-1j])/4
assert abs(np.linalg.norm(v)-1)<1e-10
B=np.array([[.1+1j,.4,.1j],[.25,.75,.31j],[.1,.28j,.7]])
field=B@B.conj().T
cases=[('one port',np.diag([7/3,0.,0.])),('complex',np.outer(v,v.conj())*2.46),
       ('mixed',field*(2.74/np.trace(field))),('equal',np.eye(3)),
       ('near tie',np.eye(3)+np.diag([-1e-5,0,1e-5]))]
def flags(U,dim):
    out=[]
    for k,(label,A) in enumerate(cases):
        T=np.ones((len(U),3))
        if k:
            T[:,1:]+=[.0005,.001]
            T*=dim[:,None]
        # Explicit subtraction keeps an isotropic equality exact.
        z=1 if k>=3 else 0
        x=z+((U@(A-z*np.eye(3)))*U.conj()).sum(axis=2).real
        out.append(np.sum(x>=T,axis=1)==1)
    return np.array(out).T
def qr(n):
    Q,R=np.linalg.qr(rng.normal(size=(n,3,3))+1j*rng.normal(size=(n,3,3)))
    d=R.diagonal(axis1=1,axis2=2)
    return Q*(d/abs(d))[:,None,:]
tot=np.zeros((3,len(cases)))
checks=[]
samples=[]
for i in range(64):
    m=4096
    u=rng.random((m,6))
    ang=angles(u)
    U=circuit(ang)
    fine=circuit(angles((np.floor(n*u)+.5)/n))
    err=np.max(abs(U@v-direct(ang,v)))
    unit=np.max(abs(U@U.conj().transpose(0,2,1)-np.eye(3)))
    assert max(err,unit)<1e-8
    checks.append(dict(chunk=i+1,unit=unit,direct=err))
    dim=1+.05*rng.integers(0,2,size=m)
    for j,mat in enumerate([U,fine,qr(m)]):
        flag_dim=dim if j<2 else 1+.05*rng.integers(0,2,size=m)
        tot[j]+=flags(mat,flag_dim).sum(axis=0)
    if i in (0,7,63):
        count=(i+1)*m
        for k,(label,_) in enumerate(cases):
            real,disc,other=tot[:,k]/count
            sigma=np.sqrt((real*(1-real)+other*(1-other))/count)
            assert abs(real-other)<=6*sigma+1e-12
            assert abs(disc-other)<=6*np.sqrt((disc*(1-disc)+other*(1-other))/count)+21/n
            if k==0:
                assert abs(real-6/7)<6*np.sqrt((6/49)/count)
            samples.append(dict(n=count,case=label,continuous=real,finite=disc,qr=other,
                    se_cont_minus_qr=sigma))
save(name+'-checks',checks)
save(name+'-samples',samples)

# Deliberate failures. Each marginal of the shared index stays on its correct grid.
u=(np.arange(n)+.5)/n
controls=[]
for label,w,r in [('shared index',np.sqrt(u),u),('shift by half',np.sqrt(u),(u+.5)%1)]:
    for t in [3/7,.5]:
        y=np.array([1-w,w*(1-r),w*r])
        controls.append(dict(case=label,threshold=t,estimate=np.mean((np.sum(y>=t,axis=0)==1)),
                         target=3*(1-t)**2-6*(1-2*t)**2))
# Wrong law of the first rotation gives a wrong one-row tail at 1/2.
controls.append(dict(case='uniform first angle marginal',threshold=.5,
                     estimate=np.mean(np.cos(u*np.pi/2)**2>=.5),target=.25))
# Flag at a tangential maximum. Only the exact middle phase meets threshold.
for j in [7,31,127,511]:
    phase=(np.arange(j)+.5)*2*np.pi/j
    z=np.abs((1-np.exp(1j*phase))/2)**2
    assert np.count_nonzero(z>=1)==1
    controls.append(dict(case='touch on '+str(j)+' levels',threshold=1,estimate=np.mean(z>=1),target=0))
save(name+'-controls',controls)
# Calibration check in the probability coordinate. Test all settings, both CDF limits.
rows=[]
for k in range(6):
    a=angles(np.repeat(u[:,None],6,axis=1))[:,k]
    # One illustrative independent control error function, in radians.
    a+=1e-5*np.cos(7*a)
    F=np.sin(a)**4 if k==0 else np.sin(a)**2 if k<=2 else a/(2*np.pi)
    observed=max(np.max(abs(np.sort(F)-np.arange(n)/n)),np.max(abs(np.sort(F)-(np.arange(n)+1)/n)))
    assert observed<=.5/n+.000025
    rows.append(dict(dial=['alpha','beta','gamma','chi','phi','psi'][k],
              weight=[10,4,12,4,6,6][k],discrepancy=observed,limit=.5/n+.000025))
save(name+'-trials',rows)
fig,(a,b)=figure(name,'How many settings does a three-path mixer need?',(11.6,4.0))
idx=np.arange(1,19)
a.semilogy(idx,[r['six_dial_bound'] for r in rules],color=blue,label='All fields and flag events')
a.semilogy(idx,[r['error'] for r in rules],color=orange,label='Error on one input')
a.axvline(14,c=gray,ls=':')
a.axhline(.0025,c=green,ls='--',label='Mixer allowance')
a.set(xlabel='Independent bits per control',ylabel='Absolute probability error',title='A sufficient bound and an example',xticks=[2,6,10,14,18])
a.legend(fontsize=8)
b.bar([0,1,2],[rules[13]['sole'],controls[0]['estimate'],controls[2]['estimate']],color=[blue,orange,orange],width=.57)
b.axhline(6/7,c=green,ls='--',label='Ideal 6/7')
b.set(xticks=[0,1,2],xticklabels=['Independent','Same index','Half-cycle shift'],ylim=(0,1.06),
      title='Correct individual dials can still fail together',ylabel='Probability of exactly one mark')
b.legend(loc='upper left',fontsize=9)
finish(fig,name)
