"""Passive propagation, bounded velocity, and distributed references."""
from common import np,figure,finish,save,blue,green,orange,gray
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from scipy.stats import nbinom,binom
name='reachcost'
def bounds(U,T):
    n=len(U);x=np.arange(n)
    reach=np.max(np.sum(abs(U)**2*(x[:,None]-x)**2,axis=1))**.5
    p=np.max(abs(U.sum(axis=1)))**2/n
    cap=min(1,2*(1+np.pi*2*T)/n)
    return reach,p,cap
def integrate(f,n,T):
    sol=solve_ivp(lambda t,u:(-1j*f(t)@u.reshape(n,n)).ravel(),(0,T),
                  np.eye(n,dtype=complex).ravel(),rtol=2e-12,atol=2e-14,method='DOP853')
    assert sol.success
    return sol.y[:,-1].reshape(n,n)
def generate(n,kind):
    i=np.arange(n)
    def H(t):
        d=np.zeros(n);v=np.ones(n-1)
        if kind=='ripple':
            d=1.2*np.sin(t+i*.79)
            v=np.cos(t*1.1-i[1:]*.39)*np.exp(.6j*np.sin(t+i[1:]))
        M=np.diag(v,1)
        return np.diag(d)+M+M.conj().T
    return H
checks=[]
for n in (9,16,31):
    for kind in ('uniform','ripple'):
        H=generate(n,kind)
        for T in (.25,1.6,4.):
            U=integrate(H,n,T)
            reach,p,cap=bounds(U,T)
            err=np.linalg.norm(U.conj().T@U-np.eye(n))
            assert max(reach-2*T,p-cap,err)<1e-8
            previous=1e10
            for m in (16,32,64,128):
                V=np.eye(n)
                for j in range(m):
                    V=expm(-1j*T/m*H((j+.5)*T/m))@V
                e=np.linalg.norm(U-V)
                if kind=='ripple':
                    assert e<previous*.35
                else: assert e<1e-8
                previous=e
                checks.append(dict(n=n,schedule=kind,time=T,steps=m,peak=p,cap=cap,rms=reach,
                            rms_bound=2*T,unitarity=err,error=e))
save(name+'-checks',checks)
def pulses(b):
    # Make one uniform mode by moving weight outwards from the central pair.
    h=b//2
    layers=[]
    for k in range(h):
        A=np.zeros((b,b))
        if k==0:
            A[h,h-1]=np.pi/4
        else:
            angle=np.arccos(1/np.sqrt(h-k+1))
            A[h-1-k,h-k]=angle
            A[h+k,h+k-1]=angle
        layers.append(A-A.T)
    return [-1j*a for a in reversed(layers)]
control=[]
for b in (2,4,8,16,32):
    V=np.eye(b,dtype=complex)
    for H in pulses(b):
        def f(t):return 2*np.sin(t)**2*H/np.pi
        assert abs(f(np.pi/2)).max()<=1+1e-12
        W=integrate(f,b,np.pi)
        err=np.linalg.norm(W-expm(-1j*H))
        assert err<1e-8
        V=W@V
    out=V.sum(axis=1)/np.sqrt(b)
    leak=1-abs(out[b//2-1])**2
    assert abs(leak)<1e-8
    control.append(dict(sites=b,time=b*np.pi/2,aim=b//2-1,residual=leak))
# A star bypasses the spatial restriction. Each entry is small.
n=128
M=np.zeros((n,n))
M[0,1:]=1/np.sqrt(n-1)
M-=M.T.copy()
T=np.arccos(1/np.sqrt(n))
U=expm(M*T)
reach,p,cap=bounds(U,T)
assert p>1-1e-9 and p>cap
save(name+'-control',control)
save(name+'-broken',[dict(n=n,star_time=T,peak=p,local_cap=cap,rms=reach)])
eta=.6;mu=.25
def count(k):
    p=1/(1+mu)
    a=np.floor(k*mu)
    return eta*p*(nbinom.sf(a-1,k+1,p)-nbinom.sf(a,k,p))
def sign(k,B):
    if B==0 or k==1:return 0.
    r=min(1.,B/k)
    z=np.exp(-r)*(r/(1+mu)+mu/(1+mu)**2)
    w=eta*r*np.exp(-2*r)/(1+mu)**4
    m=np.arange(2,k+1)
    cut=np.floor((m+np.sqrt(m))/2).astype(int)+1
    F=m*(m-1)/2*(binom.pmf(cut-2,m-2,.5)-binom.pmf(cut-1,m-2,.5))
    return w/(k*z*z)*(binom.pmf(m,k,z)@F)
def row(n,b,B):
    T=np.pi*b/2
    k=n//b
    mass=k*b/n
    A=min(1,2*(1+2*np.pi*T)/n)
    near=mass*(1-1/b)*count(k)
    ref=mass*sign(k,B)/2
    upper=min(eta/(1+mu),eta*np.sqrt(A/(mu*(1+mu)))/2+eta*A*B/mu)
    assert max(near,ref)<upper+1e-9
    return dict(n=n,sites_per_group=b,groups=k,time=T,B=B,peak=b/n,max_peak=A,
                count_alarm=near,phase_alarm=ref,better=max(near,ref),cap=upper)
rows=[]
for n in (64,131,1024,8192):
    for j in range(1,int(np.log2(n))+1):
        k=n//2**j
        for B in [0.,1.,1+k*mu]:
            rows.append(row(n,2**j,B))
save(name+'-data',rows)
fig,(a,b)=figure(name,'How long did the signal paths have to mix?',(10.9,4.05))
for n,col in [(64,green),(1024,blue),(8192,orange)]:
    d=[r for r in rows if r['n']==n and r['B']==0.]
    a.loglog([r['time'] for r in d],[r['count_alarm'] for r in d],'o-',ms=4,color=col,label=f'{n:,} sites')
a.set(title='Coherent wave versus random site',ylabel='Achieved contrast with counts only')
a.legend(fontsize=8)
d=[r for r in rows if r['n']==8192 and r['B']>1 and r['groups']>=2]
b.loglog([r['time'] for r in d],[r['B'] for r in d],'o-',color=blue,label='Reference supply')
b.set(title='Pool neighboring sites first, 8,192 paths',ylabel='Mean reference photons')
c=b.twinx()
c.semilogx([r['time'] for r in d],[r['phase_alarm'] for r in d],'s--',ms=4,color=orange)
c.set(ylim=(0,.085),ylabel='Contrast from comparing signs')
c.yaxis.label.set_color(orange)
c.tick_params(axis='y',colors=orange)
for ax in (a,b):ax.set_xlabel('Maximum coupling × propagation time')
finish(fig,name)
print(row(64,8,0));print(row(8192,8,257))
