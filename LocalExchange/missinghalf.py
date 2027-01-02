"""Read energy in one arm and total clock frequency in the other."""
from common import np,save,figure,finish,blue,orange,green,gray
from itertools import combinations_with_replacement
name='missinghalf'
K=np.diag([1.,2.,3.,4.])
ts=[0,.25,.5,.75,1.]
rng=np.random.default_rng(76009)


def basis(d):
    return [tuple(np.bincount(a,minlength=d)) for n in [0,1,2]
            for a in combinations_with_replacement(range(d),n)]


def lift(G,B):
    """Add the generator on occupied factors, directly in the occupation basis."""
    D=np.zeros((len(B),len(B)),complex)
    for j,b in enumerate(B):
        for l,r in zip(*np.nonzero(G)):
            if b[r]==0: continue
            c=list(b)
            c[r]-=1
            c[l]+=1
            D[B.index(tuple(c)),j]+=G[l,r]*np.sqrt(b[r]*c[l])
    return D


def send(psi,B,O,t):
    """Rotate creation operators, including two populated ports."""
    m=len(B[0])//2
    out=np.zeros(len(O),complex)
    for v,b in zip(psi,B):
        if v==0:continue
        a={(0,)*(2*m):v}
        for i,num in enumerate(b):
            x,y=(np.sqrt(t),np.sqrt(1-t)) if i<m else (np.sqrt(1-t),-np.sqrt(t))
            for n in range(1,num+1):
                z={}
                for lab,c in a.items():
                    for j,h in [(i%m,x),(i%m+m,y)]:
                        d=list(lab)
                        d[j]+=1
                        z[tuple(d)]=z.get(tuple(d),0)+h*c*np.sqrt(d[j]/n)
                a=z
        for lab,c in a.items():out[O.index(lab)]+=c
    assert abs(np.vdot(out,out)-1)<1.e-10
    return out


def sq(A,z):
    return np.linalg.norm(A@z)**2


Bi=basis(4)
Bo=basis(8)
KR=lift(np.kron(np.diag([0.,1.]),K),Bo)
KL=lift(np.kron(np.diag([1.,0.]),K),Bo)
KI=lift(K,Bi)
w=np.zeros(len(Bi),complex)
for b,c in [((1,0,1,0),1),((0,2,0,0),1j),((0,0,0,1),-1.)]:w[Bi.index(b)]=c/np.sqrt(3)
assert np.linalg.norm(KI@w-4*w)<1.e-12
H2=np.diag([2.,2.,2.,4.])
H3=K.astype(complex)
H3[0,2]=.5j
H3[2,0]=-.5j
rows=[]
rates=[]
for kind,H in [('exact',K),('scaled',1.3*K),('cancellation',H2),
               ('rotated',H3),('missing line',np.diag([1.,2.,3.,0.]))]:
    HL=lift(np.kron(np.diag([1.,0.]),H),Bo)
    A=H-K
    first=np.vdot(w,lift(A@A,Bi)@w).real
    total=sq(lift(A,Bi),w)
    for t in ts:
        q=send(w,[b+(0,)*4 for b in Bi],Bo,t)
        pred=4*np.eye(len(q))-KR
        out=sq(HL-pred,q)
        formula=t*(1-t)*first+t**2*total
        assert abs(out-formula)<1.e-10
        a=np.vdot(pred@q,HL@q).real/sq(pred,q) if t>0 else np.nan
        loss=sq(HL-a*pred,q) if t>0 else np.nan
        if kind in ['exact','scaled'] and t>0:assert loss<1.e-10
        rows.append(dict(law=kind,t=t,direct=out,prediction=formula,one_body=first,
                         total=total,fit=a,minimum=loss))
        if t==.5:
            # Joint probabilities by blocks of the clock observable on the right.
            for y in np.unique(np.diag(KR).real):
                ix=np.flatnonzero(np.diag(KR).real==y)
                val,V=np.linalg.eigh(HL[np.ix_(ix,ix)])
                for x in np.unique(val.round(10)):
                    p=np.linalg.norm((V.conj().T@q[ix])[abs(val-x)<1.e-8])**2
                    if p>1.e-11:rates.append(dict(law=kind,Kright=y,predicted=4-y,Hleft=x,prob=p))
        if kind=='cancellation':
            assert abs(out-2*t*(1-t)/3)<1.e-10
save(name+'-data',rows)
save(name+'-joint',rates)
controls=[]
# Two inputs at the same frequency 2. They bunch at the balanced splitter.
# Test the residual at unit slope with a wrong common energy 3.
b=(0,1,0,0)*2
q=send([1.],[b],Bo,.5)
assert sq(KL@KR,q)<1.e-10
controls.append(dict(law='two inputs bunch',clock_rms=0,observed=sq(.5*KL,q),
                     component=2.,total=4.,vacuum_formula=1.5))
# Send a symmetric entangled
# pair of different modes through opposite inputs and cancel their errors.
a=(1,0,0,0)
b=(0,0,1,0)
q=send([1/np.sqrt(2),1/np.sqrt(2)],[a+b,b+a],Bo,.5)
HL=lift(np.kron(np.diag([1.,0.]),H2),Bo)
obs=sq(HL+KR-4*np.eye(len(q)),q)
assert obs<1.e-10
controls.append(dict(law='two inputs cancel',clock_rms=0,observed=obs,
                     component=2.,total=0.,vacuum_formula=.5))
# Clock spread due to two additional single-frequency terms.
for eta in [0.,.01,.05,.1,.3,.6]:
    v=w*np.sqrt(1-eta)
    for j in [0,2]:
        b=tuple(np.eye(4,dtype=int)[j])
        v[Bi.index(b)]=np.sqrt(eta/2)
    q=send(v,[b+(0,)*4 for b in Bi],Bo,.5)
    rms=np.linalg.norm(KI@v-4*v)
    for tag,G in [('sharp law',KL),('perturbed',HL)]:
        obs=sq(G+KR-4*np.eye(len(q)),q)
        true=sq(G-KL,q)
        assert abs(np.sqrt(true)-np.sqrt(obs))<=rms+1.e-10
        if tag=='sharp law':assert abs(obs-rms**2)<1.e-10
        controls.append(dict(law=tag,clock_rms=rms,observed=obs,component=np.nan,
                             total=np.nan,vacuum_formula=true))
save(name+'-controls',controls)
# Simulate actual port totals from two independent random routes.
N,n=10000,40
trial=[]
routes=(rng.random((N,n,2))<.5).astype(float)
eps=rng.uniform(-.05,.05,(N,n))
for tag,energy,path in [('correct',[1.,3.],routes),('scaled',[1.3,3.9],routes),
                         ('pair errors',[2.,2.],routes),
                         ('divide both',[2.,2.],np.full_like(routes,.5)),
                         ('switch both',[2.,2.],np.repeat(routes[:,:,:1],2,axis=2))]:
    R=path@energy+eps
    f=4-(1.-path)@[1.,3.]
    low=np.where(f>0,(R-.05)/np.maximum(f,1.),0).max(1)
    high=np.where(f>0,(R+.05)/np.maximum(f,1.),np.inf).min(1)
    fail=(low>high+1.e-10)|(high<=0)|np.any((f==0)&(abs(R)>.05),axis=1)
    if tag!='pair errors':assert not fail.any()
    trial.append(dict(law=tag,attempts=n,repeats=N,rejected=fail.sum(),
                      error=np.mean((R-f)**2)))
save(name+'-trials',trial)
fig,(l,r)=figure(name,'Read the energy on one side and the clock on the other',(11.35,4.24))
for tag,col,marker in [('exact',blue,'o'),('cancellation',orange,'x')]:
    sub=[x for x in rates if x['law']==tag]
    l.scatter([x['predicted'] for x in sub],[x['Hleft'] for x in sub],s=85,c=col,
              label=tag,marker=marker,zorder=3)
l.plot([0,4],[0,4],color=gray,ls=':',lw=1.6)
l.set(xlabel='Total frequency minus right reading',ylabel='Left energy',
      title='Two opposite errors agree at the ends',xticks=range(5),yticks=range(5))
l.legend(fontsize=9,loc='upper left')
t=np.linspace(0,1,101)
r.plot(t,2*t*(1-t)/3,lw=2.2,color=orange,label='Random division')
r.scatter(ts,[a['direct'] for a in rows if a['law']=='cancellation'],color=orange,s=33,
          marker='o',label='Quantum calculation')
r.plot(t,np.zeros_like(t),lw=2,color=green,label='Continuous division')
r.legend(fontsize=8,loc='upper right')
r.set(ylim=(-.01,.265),xlabel='Fraction directed to the left',ylabel='Mean squared residual',
      title='A partly open splitter reveals the errors')
finish(fig,name)
