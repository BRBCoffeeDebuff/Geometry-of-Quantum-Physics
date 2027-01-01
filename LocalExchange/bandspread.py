"""Compare energies of pulses via cumulative measurements on two spectral mixtures."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.linalg import expm
name='bandspread'
rng=np.random.default_rng(76006)
n=1024
N=8192
rep=20000
s=1/np.sqrt(n)
w=np.array([1.,1.,2.,2.])
K=np.diag(w)
r=np.ones(4)/4
pure=np.array([.5,0.,.5,0.])
base=np.diag(w)
swap=np.diag(3-w)
jitter=np.diag([.5,1.5,1.5,2.5])
hidden=np.diag([1.,.5,2.,1.])
a=np.zeros((4,4))
a[1,2]=a[2,1]=1.
U=expm(1j*.92*a)
changed_probability=.5+np.sqrt(2.75*2.5)/1.5-5/3
badmix=np.kron([1/3,2/3],[1-changed_probability,changed_probability])
specs=[('common',base,r,None),('rescale',1.3*base,r,None),('swapped',swap,r,None),
       ('noise',jitter,r,None),('complex',U@base@U.conj().T,r,None),
       ('missing',hidden,pure,None),
       ('changed',hidden,pure,np.array([0.,1/3,0.,2/3])),
       ('false match',jitter,r,badmix),
       ('both histograms',np.diag([1.,2.,1.,2.]),r,np.kron([1/3,2/3],[1/3,2/3])),
       ('negative',jitter,r,np.array([0.,1/3,0.,2/3])),
       ('zero',0*base,r,None)]
rows=[]
laws={}
for label,H,p,bad in specs:
    omega=p@w
    sq=p@(w*w)
    p2=p*w/omega if bad is None else bad
    E,V=np.linalg.eigh(H)
    # The energy distributions can overlap strongly between clock lines.
    law=abs(V)**2
    P=p@law
    S=p2@law
    mu=P@E
    tilt=S@E
    fit=omega*tilt/sq
    second=P@(E**2)
    gap=second-fit**2*sq
    true=np.linalg.norm((H-fit*K)@np.diag(np.sqrt(p)))**2
    if bad is None:
        assert abs(gap-true)<1.e-9
    else:
        assert abs(gap-true)>.01
    rows.append(dict(case=label,mean=mu,tilted=tilt,second=second,fit=fit,
                     inferred=gap,actual_at_fit=true,commutator=np.linalg.norm(H@K-K@H),
                     full_error=np.linalg.norm(H-fit*K,2)))
    laws[label]=(E,P,S)
for P1,P2 in zip(laws['common'],laws['both histograms']):
    if P1 is laws['common'][0]:
        assert np.allclose(P1,P2)
    else:
        assert np.allclose(P1.reshape(2,2).sum(axis=1),P2.reshape(2,2).sum(axis=1))
save(name+'-data',rows)
def paircos(E,P):
    return abs(P@np.exp(1j*s*E))**(2*n)


def ordinary(E,P):
    return (rng.multinomial(n*N,P,size=rep)@E)/(n*N)


err=np.sqrt(np.log(3000)/(2*N))
# Fixed one-sided bounds. Transfer uncertainty added even in exact passthrough controls.
em=3*err/np.sqrt(n)+1/n+.002
ec=2*err+.002
def lower(m,t,c):
    sd=np.maximum(0,np.sqrt(np.maximum(0,1-c-ec))/(s*np.sqrt(n))-1/np.sqrt(n))
    return np.maximum(m-em,0)**2+sd**2-1.5**2/2.5*(t+em)**2


tests=[]
mesh=[]
for label in ['common','rescale','swapped','noise','complex','changed','false match','both histograms','negative',
              'missing','zero','correlated','external']:
    key={'correlated':'noise','external':'common'}.get(label,label)
    E,P,S=laws[key]
    m,t=ordinary(E,P),ordinary(E,S)
    C=paircos(E,P)
    if label=='correlated':
        # Force equal counts of each line and each hidden energy in the base train.
        m=np.full(rep,P@E)
        C=1.
    if label=='external':
        # Each launch independently takes or releases .5 from a fresh external supply.
        C*=np.cos(.5*s)**(2*n)
        m+=(rng.binomial(n*N,.5,size=rep)/(n*N)-.5)
    c=2*rng.binomial(N,min(C,1.)/2+.5,size=rep)/N-1
    for a in [0.,.002 if label in ('common','rescale') else -.002]:
        gap=lower(m+a,t-a,c-a)
        tests.append(dict(case=label,shift=a,n=n,batch=N,repeats=rep,ideal_cos=C,
                     median_lower=np.median(gap),reject=sum(gap>0),em=em,ec=ec))
    if label in ('common','noise','swapped'):
        # Separately build a small train histogram by convolution and test its cosine.
        for k in [4,16,64,256,1024]:
            h=np.zeros(7)
            np.add.at(h,np.rint(2*E).astype(int),P)
            z=np.array([1.])
            for _ in range(k):
                z=np.convolve(z,h)
            direct=abs(z@np.exp(1j*s*np.arange(len(z))/2))**2
            err0=abs(direct-abs(P@np.exp(1j*s*E))**(2*k))
            assert err0<1.e-8
            mesh.append(dict(case=label,n=k,cosine=direct,error=err0))
save(name+'-trials',tests)
save(name+'-check',mesh)
fig,(l,r)=figure(name,'Two mixtures separate the spread of colors from the spread of energy',(11.8,4.3))
for j,(key,c,lab) in enumerate([('common',blue,'Proportional'),('swapped',orange,'Swapped'),
                               ('noise',green,'Same means with noise')]):
    E,P,S=laws[key]
    h=np.zeros(5)
    np.add.at(h,np.rint(2*E).astype(int)-1,P)
    l.bar(np.arange(5)+.24*(j-1),h,width=.23,color=c,label=lab)
l.set(xticks=np.arange(5),xticklabels=['0.5','1','1.5','2','2.5'],xlabel='Incident energy',
      ylabel='Probability',ylim=(0,.85),title='The first mixture misses a reversal')
l.legend(fontsize=8,loc='upper left')
ids=['common','swapped','noise','complex']
low=[next(z['median_lower'] for z in tests if z['case']==key and z['shift']==0) for key in ids]
actual=[next(z['inferred'] for z in rows if z['case']==key) for key in ids]
r.bar(np.arange(4)-.17,actual,width=.34,color=blue,label='True minimum')
r.bar(np.arange(4)+.17,low,width=.34,color=orange,label='Median lower limit')
r.axhline(0,color=gray,lw=1)
r.set(xticks=range(4),xticklabels=['Proportional','Swapped','Noise','Complex mix'],
      ylabel='Error (energy squared)',title='A positive limit rules out every slope',ylim=(-.2,1.15))
r.tick_params(axis='x',labelsize=9)
r.legend(fontsize=8,ncol=2,loc='upper center')
finish(fig,name)
