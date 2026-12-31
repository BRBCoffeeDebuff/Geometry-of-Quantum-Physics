"""Matched potentials, explicit bits, and an independent one-line solver."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.sparse.linalg import expm_multiply
rng=np.random.default_rng(621234)
X=np.array([[0.,1.],[1.,0.]])
B=np.diag([0.,1.])
I=np.eye(2)
n=32
P=np.diag(np.r_[0.,np.ones(n-1)])
C=np.zeros((n,n));C[0,1]=C[1,0]=1.
F=np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)-C
gaps=[.25,1.25]
def H(d,f):
    return np.kron(F+(.5-d)*P,I)+np.kron(np.eye(n),d*B)+f*np.kron(C,X)
def controls(d,settings):
    sector=np.arange(n)*2+np.minimum(1,np.arange(n))
    state=np.eye(2*n,dtype=complex)[:,0]
    line=np.eye(n,dtype=complex)[:,0]
    largest=0.
    for t,f,theta in settings:
        state=expm(-1j*t*H(d,f))@state
        state[1::2]*=np.exp(1j*theta)
        line=expm_multiply(-1j*t*(F+f*C+.5*P),line)
        line[1:]*=np.exp(1j*theta)
        largest=max(largest,np.linalg.norm(state-np.eye(2*n)[:,sector]@line))
    hist=[]
    for b in (0,1):
        u=state.copy()
        u[1-b::2]=0.
        u=expm(-1j*(1+b)*H(d,1.-b/2))@u
        hist.extend([np.linalg.norm(u[::2])**2,np.linalg.norm(u[1::2])**2])
    return state,np.array(hist),largest
tests=[]
for trial in range(50):
    steps=[(rng.uniform(.1,2.),f,rng.uniform(-np.pi,np.pi)) for f in [1.,0.,rng.uniform(-1,1)]]
    (a,h,e),(b,g,r)=[controls(d,steps) for d in gaps]
    assert max(e,r,np.linalg.norm(a-b),np.linalg.norm(h-g),abs(sum(g)-1))<1.e-9
    tests.append(dict(trial=trial,wave=np.linalg.norm(a-b),joint=np.linalg.norm(h-g),scalar=max(e,r)))
save('offset-tests',tests)
def probe(d,alpha,t):
    # Pin the wave on site zero. Read on an independently fixed equatorial axis.
    psi=np.kron(np.eye(n)[0],[np.cos(alpha),np.sin(alpha)])
    v=expm_multiply(-1j*t*H(d,0),psi).reshape(n,2)
    return .5*np.linalg.norm(v[:,0]+np.exp(1j*.25*np.pi)*v[:,1])**2
rows=[]
for t in np.linspace(0,2*np.pi,101):
    for d in gaps:
        p=probe(d,np.pi/4,t)
        expect=(1+np.cos(d*t-.25*np.pi))/2
        assert abs(p-expect)<1.e-9
        # Control condition keeps a complex superposition on both sides of the cut.
        u=controls(d,[(1.,1.,t),(1.,1.,0.)])[0]
        rows.append(dict(gap=d,angle=t,fixed_phase_return=abs(u[0])**2,ramsey=p,theory=expect))
save("offset-data",rows)
faults=[]
for alpha in [.0001,.001,.01,.1,.3,np.pi/4]:
    diff=abs(probe(.25,alpha,np.pi)-probe(1.25,alpha,np.pi))
    bound=min(1.,np.pi*np.sin(alpha))
    assert diff<bound+1.e-9
    faults.append(dict(angle=alpha,outside=np.sin(alpha)**2,difference=diff,upper=bound))
save('offset-leak',faults)
fig,(a,b)=figure("offset","Two ways to change the phase of the same bit",size=(10.,3.8))
for d,col,ls in zip(gaps,[blue,orange],['-','--']):
    rr=[r for r in rows if r['gap']==d]
    x=np.array([r['angle'] for r in rr])/np.pi
    a.plot(x,[r['fixed_phase_return'] for r in rr],ls,color=col,label=f'Gap {d:g}')
    b.plot(x,[r['ramsey'] for r in rr],ls,color=col,label=f'Gap {d:g}')
for ax in [a,b]:ax.set(ylim=(-.03,1.04))
a.legend(fontsize=8,loc="upper left")
b.legend(fontsize=8,loc="lower left")
a.set(title="The same imposed phase",xlabel="Phase in half turns",ylabel="Source return probability")
b.set(title="The same wait after rotating the bit",xlabel="Wait in units of πℏ/J",ylabel="Reference projection probability")
finish(fig,"offset")
print(rows[100:102],rows[-1])
