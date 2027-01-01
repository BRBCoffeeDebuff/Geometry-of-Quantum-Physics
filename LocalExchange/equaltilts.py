"""Compare normalized preparations and their projected tangents in a splitter tree."""
from common import np,save,figure,finish,blue,orange,green,gray
name='equaltilts'
rng=np.random.default_rng(73023)
eps=1e-9
def paths(d):
    n=2**d
    table=np.zeros((n,n-1))
    for leaf in range(n):
        i=0
        for k in range(d):
            bit=(leaf>>(d-k-1))&1
            table[leaf,i]=1-2*bit
            i=2*i+1+bit
    return table
def branches(s,angles,rate):
    return np.prod((1+rate*s*np.sin(2*angles))/np.where(s!=0,2,1),axis=1)
def model(d,label):
    s=paths(d)
    n,m=s.shape
    whole=label=='ordinary'
    amounts=[0,1] if whole else [.5,1.5]
    prior=[.25,.75] if whole else [.75,.25]
    t=np.repeat(amounts,n)
    changed=1.05 if label=='shifted' else 1
    def psi(params):
        u,v,b=params[:m],params[m:2*m],params[-1]
        base=branches(s,u,1)
        out=[]
        for a,p in zip(amounts,prior):
            if label=='local':
                law=branches(s,u,a)
            else:
                law=a*base+(1-a)/n
            assert min(law)>0 and abs(law.sum()-1)<eps
            out.append(np.sqrt(p*law)*np.exp(1j*a*(changed*s@v+b)))
        return np.concatenate(out)
    count=t[:,None]*np.tile(s,(2,1))
    zero=np.zeros(2*m+1)
    state=psi(zero)
    mat=state[:,None]*np.column_stack((count,1j*changed*count,1j*t))
    def project(a):
        r=a-state[:,None]*(state.conj()@a)
        return r.conj().T@r
    exact=project(mat)
    def fd(h):
        M=np.array([(psi(h*e)-psi(-h*e))/(2*h) for e in np.eye(2*m+1)]).T
        return project(M)
    def means(u):
        val=psi(np.r_[u,np.zeros(m+1)])
        return (abs(val)**2*t).reshape(2,n).sum(axis=0)
    def weighted(h):
        # Two levels only. All weights operate on the measured total at a single fork.
        values=[]
        for j in range(m):
            x=np.abs(count[:,j])
            if j==0:
                w=x-1
                ind=x>1
                w[ind]=np.minimum(1,2*(x[ind]-1))*(2-x[ind])**2/(4*x[ind])
            else:
                w=np.minimum(x-1,0)
            e=np.eye(2*m+1)[j]
            diff=(abs(psi(h*e))**2-abs(psi(-h*e))**2)/(4*h)
            slope=diff@(w*count[:,j])
            target=(abs(state)**2)@(w*x)
            score=(abs(state)**2)@(w*(count[:,j]**2-x))
            values.append((slope,target,score))
        return np.array(values)
    def recover(angle):
        param=zero.copy()
        param[m]=angle
        return abs(np.vdot(state,psi(param)))**2
    return exact,fd,means,weighted,recover
data,angles,tilts,finite,weighted,trials,phase=[],[],[],[],[],[],[]
labels=['ordinary','fraction','local','shifted']
for d in range(1,6):
    n=2**d
    m=n-1
    # The theoretical diagonal depends only on depth, independent of the path table.
    g=.75/2**np.floor(np.log2(np.arange(1,n)))
    ref=np.zeros((2*m+1,2*m+1),complex)
    ref[:m,:m]=np.diag(g)
    ref[m:2*m,m:2*m]=np.diag(g)
    ref[:m,m:2*m]=1j*np.diag(g)
    ref[m:2*m,:m]=-1j*np.diag(g)
    ref[-1,-1]=3/16
    u=rng.uniform(-.028,.028,m)
    single=np.zeros(m)
    single[-1]=.127
    for label in labels:
        mat,fd,means,check,ret=model(d,label)
        err=np.max(abs(mat-ref))
        assert (err>1e-3) if label=='shifted' else err<eps
        for step in (.001,.0001,.00001):
            diff=np.max(abs(fd(step)-mat))
            finite.append(dict(depth=d,model=label,step=step,worst=diff))
            if step<=.0001:
                assert diff<1e-6
        avg=np.max(abs(means(u)-.75*branches(paths(d),u,1)))
        mono=np.max(abs(means(single)-.75*branches(paths(d),single,1)))
        assert mono<eps
        if label!='local' or d==1:
            assert avg<eps
        else:
            assert avg>eps
        data.append(dict(depth=d,model=label,coordinates=2*m+1,complex_entries=(2*m+1)**2,
                         max_tensor_error=err,one_angle=mono,many_angles=avg,finite_return=ret(np.pi/2)))
        if d==2:
            val=check(.00001)
            assert max(abs(val[:,0]-val[:,1]-val[:,2]))<eps
            for j,(a,b,c) in enumerate(val):
                weighted.append(dict(model=label,fork=j,half_slope=a,calibration=b,
                                     difference=a-b,direct=c))
            if label in ('ordinary','local'):
                dest=1/16 if label=='ordinary' else 1/8
                assert abs(ret(np.pi/2)-dest)<eps
                for v in np.linspace(0,2*np.pi,401):
                    theory=(.25+.75*np.cos(v))**2 if label=='ordinary' else (.75*np.cos(.5*v)+.25*np.cos(1.5*v))**2
                    assert abs(ret(v)-theory)<eps
                    phase.append(dict(model=label,angle=v,return_probability=ret(v),theory=theory))
                for v in np.linspace(-.16,.16,201):
                    obs=means(np.array([v,v,0]))[0]
                    theory=.75*((1+np.sin(2*v))/2)**2
                    delta=0 if label=='ordinary' else 3/64*np.sin(2*v)**2
                    assert abs(obs-theory-delta)<eps
                    tilts.append(dict(model=label,u=v,mean_leftmost=obs,ordinary=theory,
                                      difference=obs-theory))
                for ntrial in (512,8192):
                    # Direct draws of the binary inverse-preparation measurement.
                    freq=np.mean(rng.random(ntrial)<ret(np.pi/2))
                    critical=1/16+.004+np.sqrt(np.log(1000)/(2*ntrial))
                    assert abs(freq-dest)<5*np.sqrt(dest*(1-dest)/ntrial)+.0001
                    trials.append(dict(model=label,n=ntrial,true_return=dest,observed=freq,critical=critical,
                                       reject=int(freq>critical),power_guarantee=int(2*(critical-1/16)<1/16)))
        if d==3 and label in ('ordinary','fraction'):
            for j in range(len(mat)):
                for k in range(len(mat)):
                    angles.append(dict(model=label,column=k,row=j,real=mat[j,k].real,imag=mat[j,k].imag))
for tag,rows in zip(('data','entries','angles','refine','weighted','trials','phase'),
                    (data,angles,tilts,finite,weighted,trials,phase)):
    save(name+'-'+tag,rows)
fig,(ax,bx)=figure(name,'The same small turns can hide different amounts',(10.6,4.15))
for key,title,color in [('ordinary','Vacuum or one',blue),('local','Half or one and a half',orange)]:
    f=[r for r in phase if r['model']==key and r['angle']<=np.pi+1e-8]
    ax.plot([r['angle']/np.pi for r in f],[r['return_probability'] for r in f],color=color,lw=2,label=title)
    ax.scatter(.5,1/16 if key=='ordinary' else 1/8,color=color,zorder=3,s=25)
    f=[r for r in tilts if r['model']==key]
    bx.plot([r['u'] for r in f],[1000*r['difference'] for r in f],color=color,lw=2,label=title)
ax.set(xlabel='Opposite phase on each half, in units of π',ylabel='Probability of returning to the input',title='A finite phase scan')
ax.legend(fontsize=9)
bx.set(xlabel='Common tilt of two successive forks (radians)',ylabel='Excess in the first meter (thousandths)',title='Local routing at two tilted forks')
finish(fig,name)
