"""Identical full threshold patterns, unbounded absorbed weight on one event."""
from fractions import Fraction as F
from itertools import product
from scipy.stats import binom
from common import np,save,figure,finish,blue,orange,green,gray
name='equalclick'
rng=np.random.default_rng(73018)
tau=F(1,100000)
base=[F(i,1000) for i in [291,3,3,3]]
nodes=[F(1,5),F(9,17),F(57,85),F(1)]
V=np.array([[z**i for i in range(4)] for z in nodes])
def cardinal(z):
    c=np.array([F(1)])
    for y in nodes:
        if y!=z:
            c=np.convolve(c,np.array([-y,F(1)]))/(z-y)
    return c
T=np.array([cardinal(z) for z in nodes]).T
assert np.array_equal(V@T,np.eye(4))
margin=np.array(base)-tau*abs(T).sum(1)
assert min(margin)>0
def adjusted(n):
    # Rational up to 4096. At larger n the small powers round to zero.
    if n<=4096:
        w=np.array(base)-tau*(T@np.array([z**n for z in nodes]))
        assert np.array_equal(V@w+tau*np.array([z**n for z in nodes]),V@np.array(base))
        assert min(w)>0
        return np.array(w,float)
    return np.array(base,float)-float(tau)*(np.array(T,float)@np.array(nodes,float)**n)
def amplitudes(index):
    a=np.eye(3)
    if index:
        k=np.sqrt([0.,.7,.3][index])
        a[[0,index]]=np.array([[1,k],[-k,1]])@a[[0,index]]/np.sqrt(1+k*k)
    return a
def patterns(v,n,eta):
    # Sequential photon updates on the three-bit fired mask (including loss).
    # Repeated squaring for large powers, no inversion of no-click functions.
    p=eta*abs(v)**2
    M=np.eye(8)*(1-eta)
    for mask in range(8):
        for j,z in enumerate(p):
            M[mask,mask|(4>>j)]+=z
        M[mask,mask]=1-sum(M[mask,i] for i in range(8) if i!=mask)
    return np.linalg.matrix_power(M,n)[0]
def apparatus(eta=.8):
    out=[]
    for i in range(3):
        a=amplitudes(i)
        out.append((a@np.sqrt([.5,.35,.15]),a[:,1]))
    def pair(n,w):
        return np.array([.7*patterns(v,1,eta)+sum(z*patterns(f,j,eta) for j,z in enumerate(w))+
                  (float(tau)*patterns(f,n,eta) if n else 0.) for v,f in out])
    return pair
measure=apparatus()
change=apparatus(.65)
p0=measure(0,np.array(base,float))
single=p0[0,2]
assert abs(p0.sum()-3)<1e-10
mask=np.array([i.bit_count() for i in range(8)])
L=p0[0,mask>=2].sum()+p0[1,(np.arange(8)&2)>0].sum()+p0[2,(np.arange(8)&1)>0].sum()
guarantee=(1-p0[0,0]-L/.285116)/.8
data,detail,trials,alarms=[],[],[],[]
for n in [0,4,5,16,256,4096,10**4,10**5,10**6,10**7,10**8,10**9]:
    w=adjusted(n) if n else np.array(base,float)
    out=measure(n,w)
    err=abs(out-p0).max()
    assert err<1e-9 and abs(w.sum()+float(tau)*(n>0)-.30)<1e-10
    raw=np.array(base,float)
    if n:
        raw[0]-=float(tau)
    altered=abs(measure(n,raw)-p0).max()
    changed=abs(change(n,w)-change(0,np.array(base,float))).max()
    if n:
        assert altered>1e-6
    extra=w@np.arange(4)+float(tau)*n
    data.append(dict(N=n,weight0=w[0],weight1=w[1],weight2=w[2],weight3=w[3],
                     tail=float(tau)*(n>0),input_mean=.7+extra,sole=single,
                     conditional=.8*(.7*.35+extra)/single,
                     guarantee=guarantee,max_error=err,uncompensated=altered,eta65=changed))
    if n in (0,5,256,4096):
        for s,row in enumerate(out):
            for i,r in enumerate(row):
                detail.append(dict(N=n,setting=s,pattern=format(i,'03b'),probability=r,original=p0[s,i]))
assert min(np.array([row['eta65'] for row in data[1:]]))>1e-14
save(name+'-rational',[dict(weight=i,base=str(base[i]),margin=str(margin[i]),
     **{'z'+str(j):str(t) for j,t in enumerate(row)}) for i,row in enumerate(T)])
# Calorimeter on direct trials. The false flag is tied to a sole first-signal
# registration. Its unconditional probability cannot exceed the stated budget.
delta=2e-7
sensitivity=.90
actual=float(tau)*binom.sf(3,256,.8)
for n in [100000,2000000]:
    alarms.append(dict(n=n,threshold=5,max_false=binom.sf(4,n,delta),
                       min_power=binom.sf(4,n,actual*sensitivity)))
    for N in (0,256):
        w=np.array(base,float) if not N else adjusted(N)
        z=rng.choice([-1,0,1,2,3,N if N else 256],n,p=np.r_[.7,w,float(tau)*(N>0)])
        shared=(z==-1)
        z[shared]=(rng.random(np.sum(shared))<.35).astype(int)
        K=rng.binomial(z,.8)
        full=K>=4
        seen=(K>0)&(rng.random(n)<np.where(full,sensitivity,delta))
        prop=actual*(N>0)
        p=prop*sensitivity+(single-prop)*delta
        for v,u in [(seen.sum(),p),((K>0).sum(),single),(full.sum(),prop)]:
            assert abs(v-n*u)<5*np.sqrt(n*u*(1-u))+1
        trials.append(dict(n=n,N=N,sole=np.sum(K>0),measured_mean=K.sum()/np.sum(K>0),
                           true4=full.sum(),flags=seen.sum(),expected=n*p,reject=int(seen.sum()>=5)))
for key,tab in zip(('data','patterns','trials','alarm'),(data,detail,trials,alarms)):
    save(name+'-'+key,tab)
fig,(ax,bx)=figure(name,'Identical threshold records can conceal a large deposit',(10.6,4.1))
for i,r in enumerate(p0):
    for j,(cat,c) in enumerate(zip([mask==0,mask==1,mask>=2],[gray,blue,orange])):
        ax.bar(i+.245*(j-1),r[cat].sum(),color=c,width=.22,
               label=['No click','Sole click','Coincidence'][j] if i==0 else '')
ax.set_xticks(range(3),['Direct','Mix first','Mix second'])
ax.set(ylabel='Probability for every source',ylim=(0,.72))
ax.legend(ncols=3,fontsize=8,loc='upper center')
bx.loglog([r['N'] for r in data[1:]],[r['conditional'] for r in data[1:]],'o-',color=orange)
bx.axhline(data[0]['conditional'],color=blue,ls='--',label='Original mean')
bx.set(xlabel='Size of rare pulse in photons',ylabel='Mean absorbed on a sole first signal')
bx.legend(loc='upper left')
finish(fig,name)
