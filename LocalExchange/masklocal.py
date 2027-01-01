"""One global flip and arbitrary local shapes. Optical amplitudes, power units and all label choices."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import hadamard,polar,null_space
from scipy.stats import binom
rng=np.random.default_rng(77025)
name='masklocal'
signs=hadamard(8)
H=signs/np.sqrt(8)
labels=np.tile(np.arange(8),2)
bits=np.vstack([signs,-signs])
def propagate(U,local):
    # local[j,0] and local[j,1] can be unrelated output vectors in path j.
    k=local.shape[2]
    inputs=local[np.arange(8)[None,:],(bits<0).astype(int)]
    outputs=(inputs.reshape(16,-1)@U.T).reshape(16,8,k)
    e=np.sum(abs(outputs)**2,axis=2)
    assert max(abs(np.sum(abs(inputs)**2,axis=(1,2))-e.sum(axis=1)))<1e-9
    b=e[np.arange(16),labels]
    d=e.sum(axis=1)-b
    return b,d,((b<=1.30+1e-12)&(d<=.08+1e-12)),((b<=1.18+1e-12)&(d<=.04+1e-12))
def same(x): return np.stack([x,-x],axis=1)[:,:,None]
def haar(n):
    q,t=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return q*(np.diag(t)/abs(np.diag(t)))
# Exact local, energy-preserving example. Physical path 1 carries two internal directions.
# Place those at the two logical inputs 0 and 1. Physical input zero is unoccupied.
local=np.zeros((8,2,2))
local[1]=np.array([[.5,.5],[.5,-.5]])
local[2:,:,0]=np.sqrt(.70/6)*np.array([1,-1])
route=[2,3,4,6,8,10,12,14]
perm=route+[i for i in range(16) if i not in route]
U=np.zeros((16,16))
U[::2,perm[:8]]=H
U[1::2,perm[8:]]=np.eye(8)
assert np.linalg.norm(U@U.T-np.eye(16))<1e-9
b,d,possible,exact=propagate(U,local)
assert sum(exact[:8])==8 and sum(possible[8:])==0
expected=(1+6*np.sqrt(.70/6))**2/8
assert max(abs(b[:8]-expected))<1e-9 and max(abs(b[8:]-(6*np.sqrt(.70/6))**2/8))<1e-9
save(name+'-data',[dict(label=labels[i],global_flip=int(i>=8),
      local_sign_at_path_one=bits[i,1],bright=b[i],rest=d[i],exact_pass=int(exact[i])) for i in range(16)])
# Independent construction saturating six labels per sign under the 77X calibration margins.
p=.48077
E=1.3797
f=np.sqrt([p]+[(E-p)/7]*7)
orth=polar((signs[:6]*f).T)[0]
mixer=np.vstack([orth.T,null_space(orth.T).T])
a,c,sat,sat_exact=propagate(mixer,same(f))
assert sum(sat)==12 and all(sat[:8]==sat[8:])
bad=np.zeros((8,2,1))
bad[1,0]=np.sqrt(.5)
# The switch transmits the full input on one sign and absorbs it on the other.
lost=propagate(H,bad)[3]
# Full loss also allows pass on both bits, even if the direct arm sees .50.
missing=propagate(H,np.zeros_like(bad))[3]
assert sum(lost)==8 and sum(missing)==16
ideal=np.ones(8)/np.sqrt(8)
ref=H@np.diag(np.sqrt(.99)+.1j*(-1)**np.arange(8))
ab,ad,_,_=propagate(ref,same(ideal))
assert max(abs(ab-.99))<1e-9 and max(abs(ad-.01))<1e-9
controls=[]
for k,case,funds in [('two shapes, exact meters',exact,.5),('six labels, allowed underread',sat,1.04*p),
    ('six label field, exact readings',sat_exact,1.04*p),('one setting absorbed',lost,.5),
    ('both absorbed',missing,.5),('ideal equal wave',propagate(H,same(ideal))[3],.125)]:
    controls.append(dict(case=k,direct_supply=funds,original=sum(case[:8]),reversed=sum(case[8:]),
            uniform_pass=case.mean(),balanced_game=.2*float(funds>=.5)+.8*case.mean()))
save(name+'-controls',controls)
# Structured variations near equality and independent changes of waveform on each arm.
checks=[]
for k in [1,2,4,8]:
    worst=0
    count=0
    for trial in range(96):
        if trial<48:
            S=np.kron(mixer,np.eye(k))
            a=rng.standard_normal((8,2,k))+1j*rng.standard_normal((8,2,k))
            a*=10**rng.uniform(-6,-1)
            a[:,0,0]+=1
            a[:,1,0]-=1
            a*=f[:,None,None]/np.linalg.norm(a,axis=2)[:,:,None]
        else:
            S=haar(8*k)
            a=rng.standard_normal((8,2,k))+1j*rng.standard_normal((8,2,k))
            a*=f[:,None,None]/np.linalg.norm(a,axis=2)[:,:,None]
        flags=propagate(S,a)[2]
        worst=max(worst,sum(flags))
        count+=sum(flags)
        assert flags.sum()<=12
        for bit in [1,-1]:
            idx=bits[:,0]==bit
            assert np.array_equal(np.sort(labels[idx]),np.arange(8))
            assert sum(flags[idx])<=6
    checks.append(dict(modes=k,devices=96,largest_joint_pass=worst,total_pass=count))
save(name+'-checks',checks)
curve=[]
for q in np.arange(101)/100:
    best=[]
    for j in range(8):
        val=0.
        for bit in [1,-1]:
            a=np.where(bits[:,j]==bit,np.repeat([1-q,q],8)/8,0.)
            val+=np.sort(a)[-6:].sum()
        best.append(val)
    assert abs(max(best)-(1-min(q,1-q)/2))<1e-9
    curve.append(dict(reverse_probability=q,bound_if_funded=max(best),unmasked_counterexample=1-q,
        sharp_six=.75,with_faults=min(1,.20+.8*max(best)+.03)))
save(name+'-bias',curve)
n=524288
direct=rng.random(n)<.2
label=rng.integers(0,8,n)
flip=rng.integers(0,2,n)
idx=label+8*flip
hit=rng.random(n)<.60
efficient=rng.random(n)<.79
survives=~hit|(rng.random(n)<ab[idx])
ref_score=np.where(direct,hit&efficient,survives)
samples=[]
for m in [4096,32768,n]:
    samples.append(dict(n=m,two_shapes=np.mean((direct|exact[idx])[:m]),two_shapes_target=.60,
       sharp=np.mean((direct|sat[idx])[:m]),sharp_target=.80,
       photon=ref_score[:m].mean(),photon_target=.89))
save(name+'-samples',samples)
N=5000
cut=int(binom.isf(.001,N,.83))+1
trials=[]
for case,t in [('conservative ceiling',.83),('conservative reference',.8648),('two shapes',.60),('unmasked two shapes',1.)]:
    sim=rng.binomial(N,t,100000)
    trials.append(dict(case=case,p=t,n=N,cut=cut,upper=binom.sf(cut-1,N,t),miss=binom.cdf(cut-1,N,t),
        sim_reject=(sim>=cut).mean()))
save(name+'-trials',trials)
fig,(ax,bx)=figure(name,'A shared sign hides the target from every individual switch',(11.8,4.4))
from matplotlib.colors import ListedColormap
grid=np.hstack((signs,-signs))
ax.imshow(grid,aspect='auto',cmap=ListedColormap((orange,blue)),vmin=-1,vmax=1)
for i in range(8):
    for j in range(16):
        ax.text(j,i,'+' if grid[i,j]>0 else '−',ha='center',va='center',color='white',fontsize=11)
ax.axvline(7.5,lw=3,c='white')
ax.set(xticks=np.arange(16),xticklabels=labels,yticks=np.arange(8),ylabel='Chosen output',
       xlabel='Path number within each group',title='Original signs                 Reversed signs')
bx.plot(100*np.arange(101)/100,[r['bound_if_funded']*100 for r in curve],color=blue,label='Upper bound when a mark can be paid')
bx.plot(np.arange(101),np.arange(100,-1,-1),color=orange,label='Two-shape example')
bx.axhline(75,color=gray,ls='--',label='Six-label construction')
bx.scatter([50,50],[75,50],color=[blue,orange])
bx.set(xlim=(0,100),ylim=(0,105),xlabel='Chance of reversing every sign (%)',
       ylabel='Interference checks passed (%)',title='The uniform choice gives the lowest ceiling')
bx.legend(loc='lower left',fontsize=8)
finish(fig,name)
