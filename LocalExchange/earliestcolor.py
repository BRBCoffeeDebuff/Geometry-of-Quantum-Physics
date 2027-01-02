"""91H. Causal optical sorter, conditional two-ray optimization and finite gates."""
from common import np, save, figure, finish, blue, orange, green, gray
from scipy.linalg import block_diag
from scipy.optimize import minimize_scalar
from scipy.stats import binom
name='earliestcolor'
rng=np.random.default_rng(91008)


def inputs(n,case='turn'):
    k=np.arange(n)
    p=np.ones(n)/n
    phase=2*np.pi*k/n
    if case=='twice':
        phase*=2
    if case=='irregular':
        p=rng.random(n)
        p/=p.sum()
        phase=rng.normal(size=n)
    if case=='same':
        phase*=0
    return np.sqrt(p[:,None])*np.exp(1j*np.stack([0*k,phase],axis=1))


def optical(z):
    # Combine old memory and next bin. Align the two templates,
    # separate symmetric and antisymmetric modes, and balance their
    # amplitudes using a splitter with an empty port.
    u,v=z.T
    v=v*np.exp(-1j*np.angle(np.vdot(u,v)))
    s=(u+v)/np.linalg.norm(u+v)
    d=np.array([-s[1].conjugate(),s[0].conjugate()])
    d*=np.exp(1j*np.angle(np.vdot(d,u-v)))
    r=min(1.,np.linalg.norm(u-v)/np.linalg.norm(u+v))
    if 1-r<1e-13:
        r=1.
    t=np.sqrt(1-r*r)
    mixer=np.array([[t,0,-r],[r,1,t],[r,-1,t]])
    mixer[1:]/=np.sqrt(2)
    return mixer@block_diag(np.array([s,d]).conj(),1.)


def train(modes,sequence=None):
    mem=np.zeros((1,2),dtype=complex)
    records=[]
    ops=[]
    for k,wave in enumerate(modes):
        z=np.vstack([mem,wave])
        U=optical(z) if sequence is None else sequence[k]
        assert np.linalg.norm(U@U.conj().T-np.eye(3))<1e-9
        out=U@np.vstack((z,np.zeros((1,2))))
        mem=out[:1]
        records.append(np.abs(out)**2)
        ops.append(U)
    q=np.array(records)
    assert np.max(abs(q[:,0]+q[:,1:].sum(axis=1).cumsum(axis=0)-
                      np.cumsum(abs(modes)**2,axis=0)))<1e-9
    return q,ops


def independent(z):
    # Conclusive effects must be orthogonal to the opposite template.
    # In their 2D span search every ratio of the two positive weights.
    if len(z)==1 or np.linalg.matrix_rank(z)<2:
        return 0.
    R=np.linalg.qr(z,mode='r')
    rays=R/np.linalg.norm(R,axis=0)
    A,B=[np.eye(2)-np.outer(v,v.conj()) for v in rays.T[::-1]]
    def score(t):
        effect=t*A+(1-t)*B
        value=(t*np.vdot(R[:,0],A@R[:,0])+(1-t)*np.vdot(R[:,1],B@R[:,1]))/2
        return -float(value.real/np.linalg.eigvalsh(effect)[-1])
    return -minimize_scalar(score,bounds=(0,1),method='bounded',options={'xatol':1e-11}).fun


rows=[]
timing=[]
for case,ns in [('turn',[2,3,4,8,16,32,64,128,256,512]),('same',[16]),
                ('twice',[9,16]),('irregular',[13,31])]:
    for n in ns:
        x=inputs(n,case)
        p=np.cumsum(abs(x[:,0])**2)
        g=np.cumsum(x[:,0].conj()*x[:,1])
        target=p-abs(g)
        q,_=train(x)
        right=(q[:,1,0]+q[:,2,1]).cumsum()/2
        wrong=(q[:,2,0]+q[:,1,1]).cumsum()/2
        assert max(abs(right-target))<1e-8 and wrong[-1]<1e-8
        for k in range(n if n<=32 else 0):
            opt=independent(x[:k+1])
            assert abs(opt-target[k])<1e-8
            rows.append(dict(case=case,n=n,k=k+1,input_mass=p[k],overlap=abs(g[k]),
                             theory=target[k],measurement=right[k],optimized=opt,
                             wrong=wrong[k],memory=q[k,0].mean()))
        if case=='turn':
            tm=(1-right[:-1].sum()/n)
            exact=(n+1)/(2*n)+1/(n*n*np.tan(np.pi/(2*n))*np.sin(np.pi/n))
            assert abs(tm-exact)<1.e-8
            timing.append(dict(n=n,mean=tm,exact=exact,limit=.5+2/np.pi**2,
                               half=right[n//2-1],delay=tm-(n+1)/(2*n),
                               peak=q[:,0].mean(axis=1).max()))
save(name+'-data',rows)
save(name+'-time',timing)

# Deliberately disturb the templates after the circuit has been set.
x=inputs(16)
q,ops=train(x)
control=[]
for angle in [0,.05,.1,.25,.5,1.0]:
    y=x.copy()
    y[1::2,1]*=np.exp(1j*angle)
    m,_=train(y,ops)
    c=(m[:8,1,0]+m[:8,2,1]).sum()/2
    w=(m[:8,2,0]+m[:8,1,1]).sum()/2
    exact=.5-abs(np.vdot(y[:8,0],y[:8,1]))
    assert (np.sqrt(c)-np.sqrt(w))**2<=exact+1e-8
    control.append(dict(phase_error=angle,correct=c,wrong=w,nominal=q[:8,1,0].sum(),
                        actual_limit=exact,contrast=(np.sqrt(c)-np.sqrt(w))**2))
save(name+'-control',control)

N=20000
margin=.005+np.sqrt(np.log(400)/(2*N))
limit=.5-1/(16*np.sin(np.pi/16))
def reject(c,w):
    return np.maximum(0,np.sqrt(np.maximum(c-margin,0))-np.sqrt(w+margin))**2>limit+.005

forecast=[]
for law in ['arrival_guess','whole_sort','one_mode','side_label','side_loss','side_dark']:
    c,w={'arrival_guess':(.25,.25),'whole_sort':(0,0),'one_mode':(limit,0),
         'side_label':(.5,0),'side_loss':(.4,0),'side_dark':(.4,.01)}[law]
    a=rng.multinomial(N,[c,w,1-c-w],size=20000)
    hit=reject(a[:,0]/N,a[:,1]/N)
    v=np.arange(N+1)
    calc=np.sum(binom.pmf(v,N,c)*reject(v/N,0)) if w==0 else ''
    forecast.append(dict(law=law,correct=c,wrong=w,margin=margin,limit=limit,
                         nominal=np.mean(hit),mc_se=hit.std()/np.sqrt(len(hit)),exact=calc))
save(name+'-power',forecast)

# Realistic number contamination, arbitrary handling of unwanted gates.
# Accept ideal one-photon behavior only for a clean collected photon.
counts=[]
for eta in [.7,.85,.95,1]:
    p0,p1,p2=.015,.98,.005
    d=.0001
    no_dark=(1-d)**32
    clear=p1*eta*no_dark
    for law,v in [('one_mode',limit),('side_label',.5)]:
        c=clear*v
        w=1-clear
        a=rng.multinomial(N,[c,w,1-c-w],size=10000)
        hit=reject(a[:,0]/N,a[:,1]/N)
        counts.append(dict(law=law,eta=eta,clean=clear,adverse_correct=c,adverse_wrong=w,
                           power=hit.mean(),mc_se=hit.std()/np.sqrt(len(hit))))
save(name+'-loss',counts)
fig,(ax,bx)=figure(name,'One photon, two possible phase patterns',(10.6,4))
v=np.linspace(0,1,501)
ax.plot(v,v,ls='--',color=gray,label='Energy fraction admitted')
ax.plot(v,v-np.sin(np.pi*v)/np.pi,color=blue,label='Earliest reliable label')
ax.scatter(np.arange(1,17)/16,q[:,1,0].cumsum(),color=blue,s=14,label='16-bin receiver')
ax.plot(v,np.sin(np.pi*v)/np.pi,color=orange,label='Held for later')
ax.set(xlabel='Fraction of the train elapsed',ylabel='Probability or excitation fraction')
ax.legend(fontsize=8)
c=np.cumsum(x[:,0].conj()*x[:,1])
bx.plot(np.r_[0,c.real],np.r_[0,c.imag],marker='o',ms=4,color=green)
bx.plot([0,c[7].real],[0,c[7].imag],color=orange,lw=2)
bx.annotate('Halfway',xy=(c[7].real,c[7].imag),xytext=(-.125,.35),
            arrowprops={'arrowstyle':'->','color':gray},fontsize=9)
bx.annotate('Start and finish',xy=(0,0),xytext=(-.13,-.052),
            arrowprops={'arrowstyle':'->','color':gray},fontsize=9)
bx.set(xlabel='Real part of accumulated overlap',ylabel='Imaginary part',aspect='equal',
       xlim=(-.2,.26),ylim=(-.08,.39))
finish(fig,name)
