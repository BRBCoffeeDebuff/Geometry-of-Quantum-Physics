"""65E. Energy-conserving absorption into a continuum meter and a finite ladder."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm

rng=np.random.default_rng(65005)


def upper(d,a,b):
    t=1-1/d
    assert min(a,b,t-a,t-b)>-1.e-10
    return np.sqrt(max(0,(t-a)*b))+np.sqrt(max(0,(t-b)*a))


def run(d,x,y,phase=0.,tau=0.,mixed=False,random=False):
    # Input (incident band, initial clock), output (meter band, clock, sign).
    # Each sign is a degenerate pointer. Same matrix at every within-band offset.
    mat=np.zeros((2,d,2,2,d),complex)
    for s in range(d+1):
        valid=[i for i in [0,1] if 0<=s-i<d]
        if random:
            z=rng.normal(size=(2*len(valid),len(valid)))+1j*rng.normal(size=(2*len(valid),len(valid)))
            cols=np.linalg.qr(z)[0].reshape(len(valid),2,len(valid))
        else:
            cols=np.zeros((len(valid),2,len(valid)),complex)
            for k,j in enumerate(valid):
                angle=np.arcsin(np.sqrt([x,y][j])) if len(valid)==2 else 0.
                # Actual rotations on the two receipt directions.
                rot=expm(np.array([[0,-1],[1,0]])*angle)
                for i,b in enumerate(valid):
                    amp=rot[0 if b==j else 1,0]
                    cols[i,:,k]=amp*np.array([1,(-1)**j])/np.sqrt(2)
        for i,b in enumerate(valid):
            for k,j in enumerate(valid):
                mat[b,s-b,:,j,s-j]=cols[i,:,k]
    u=mat.reshape(4*d,2*d)
    assert abs(u.conj().T@u-np.eye(2*d)).max()<1.e-10
    energies=(1+np.arange(2)[:,None]+np.arange(d)).ravel()
    assert abs(np.repeat(energies,2)[:,None]*u-u*energies).max()<1.e-10
    ref=np.eye(d)/np.sqrt(d) if mixed else np.exp(1j*phase*np.arange(d))[:,None]/np.sqrt(d)
    pair=np.tensordot(mat,ref,axes=(4,0))
    a=(abs(pair[1,:,:,0])**2).sum()
    b=(abs(pair[0,:,:,1])**2).sum()
    trials=[]
    for inp in [1,-1]:
        v=(pair[:,:,:,0]+inp*np.exp(1j*tau)*pair[:,:,:,1])/np.sqrt(2)
        prob=np.sum(abs(v)**2,axis=-1)
        assert abs(prob.sum()-1)<1.e-10
        assert abs((prob*energies.reshape(2,d,1)).sum()-(1.5+(d-1)/2))<1.e-10
        trials.append(prob)
    joint=np.stack(trials)/2
    contrast=sum(inp*(p[:,:,0].sum()-p[:,:,1].sum())/2 for inp,p in zip([1,-1],trials))
    return a,b,contrast,joint


rows=[]
for d in (1,2,3,4,8,30):
    for x,y in [(0,0),(.15,.15),(.08,.4),(.9,.6),(.5,.5),(1,1),(1,0)]:
        a,b,v,law=run(d,x,y)
        eligible=1-1/d
        assert abs(a-eligible*x)+abs(b-eligible*y)<1.e-10
        limit=upper(d,eligible*x,eligible*y)
        assert abs(v-limit)<1.e-9
        rows.append(dict(levels=d,x=x,y=y,alpha=a,beta=b,beat=v,bound=limit,
                         product=(1-1/d)*(np.sqrt((1-a)*b)+np.sqrt((1-b)*a)),
                         clock_mean=(law*np.arange(d)[None,None,:,None]).sum()))
save('tworeceipts-data',rows)
checks=[]
for d in [2,3,4,8]:
    for k in range(30):
        a,b,v,_=run(d,0,0,random=True)
        limit=upper(d,a,b)
        assert abs(v)<=limit+1.e-10
        checks.append(dict(levels=d,case=k,alpha=a,beta=b,contrast=v,bound=limit))
save('tworeceipts-check',checks)
mesh=[]
for count in (8,32,128,512):
    offset=(np.arange(count)+.5)*.1/count
    for delay in (0.,.41,2.7,np.pi):
        # Common phase factors cancel bin by bin. Use the whole incident phase.
        ph=np.exp(1j*delay*(1+offset))
        high=np.exp(1j*delay*(2+offset))
        s=0.
        for sign in (1,-1):
            for report in (1,-1):
                low_out=np.sqrt(.85)*ph+report*sign*np.sqrt(.15)*high
                high_out=np.sqrt(.15)*ph+report*sign*np.sqrt(.85)*high
                s+=sign*report*2/3*np.mean(abs(low_out)**2+abs(high_out)**2)/8
        _,_,pred,_=run(3,.15,.15,tau=delay)
        assert abs(s-pred)<1.e-9
        mesh.append(dict(cells=count,delay=delay,contrast=s,matrix=pred,error=abs(s-pred)))
save('tworeceipts-mesh',mesh)

a0=.10
t=2/3
v0=upper(3,a0,a0)
g=(t-2*a0)/v0
intercept=v0-2*g*a0
tests=[]
out=[]
for name,d,phase,mixed in [('closed',3,0,False),('dephased',3,0,True),
                           ('offset',3,np.pi/2,False),('extra',30,0,False)]:
    a,b,v,joint=run(d,a0/(1-1/d),a0/(1-1/d),phase=phase,mixed=mixed)
    for i,q,k,r in np.ndindex(joint.shape):
        out.append(dict(case=name,sign=1-2*i,receipt=q,ladder=k,report=1-2*r,
                        probability=joint[i,q,k,r]))
    m=100000
    ac,bc=rng.binomial(m,[a,b])/m
    trial=rng.multinomial(m,joint.ravel()).reshape(joint.shape)/m
    vc=(trial*np.array([1,-1])[:,None,None,None]*np.array([1,-1])).sum()
    excess=vc-g*(ac+bc)-intercept
    tests.append(dict(case=name,prediction=v,alpha=ac,beta=bc,observed=vc,
                      slope=g,intercept=intercept,excess=excess,reject=int(excess>.06)))
assert [r['reject'] for r in tests]==[0,0,0,1]
save('tworeceipts-trials',tests)
save('tworeceipts-joint',out)

fig,(a,b)=figure('tworeceipts','Which energy can the receiver keep while still reading phase?')
z=np.linspace(0,t,301)
color=2*np.sqrt(z*(1-z))
a.plot(z,np.minimum(t,color),color=gray,ls=':',label='Separate limits')
a.plot(z,t*color,color=orange,ls='--',label='Product guess')
a.plot(z,2*np.sqrt(z*(t-z)),color=blue,label='Sharp, three levels')
a.scatter([a0],[v0],color=blue,s=20)
a.set(xlabel='Probability of the other receipt on either band',ylabel='Opposite-sign contrast',ylim=(-.015,.8))
a.legend(fontsize=8,loc='lower center')
k=np.arange(4)
for j,q in enumerate(['prediction','observed']):
    b.bar(k+.33*(j-.5),[x[q] for x in tests],.33,color=[blue,green][j],label=['Mean','Draws'][j])
b.axhline(v0,color=gray,ls='--',lw=1.2)
b.set(xticks=k,xticklabels=['Closed','Mixed','Shifted','Extra levels'],ylabel='Contrast at 10% exchange',ylim=(-.04,.72))
b.legend(fontsize=8,loc='upper left',ncol=2)
finish(fig,'tworeceipts')
