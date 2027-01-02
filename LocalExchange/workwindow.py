"""Real waveform work and two-carrier checks of dark-port collection."""
from common import np,save,figure,finish,blue,orange,gray,green
from scipy.stats import binom
name='workwindow'
lo,hi,target,K=8.25,8.75,40.25,8
def gate(n,m,beta):
    t=(np.arange(n)+.5)*(2*np.pi/n)
    z=beta*np.cos(m*t)
    if beta==0: return np.array([np.ones(n)*.5,np.ones(n)*.5,np.ones(n)/np.sqrt(2.)])
    if beta<0: s=np.cos(m*t); u=np.sin(m*t)
    elif beta>=1000: s=np.sign(z); u=0*z
    else: s=np.tanh(z); u=1/np.cosh(z)
    return np.array([.5*(1+s),.5*(1-s),u/np.sqrt(2.)])

def calc(n,m,beta):
    a=gate(n,m,beta)
    assert max(abs((a*a).sum(axis=0)-1))<1e-11
    k=abs(np.fft.fftfreq(n,1/n))
    s=abs(np.fft.fft(a)/n)**2
    g=s.sum(axis=0)
    def work(nu): return g@np.maximum(k-nu,0)
    low=work(lo)
    high=work(hi)
    r=2*a[0]-1
    tail=g[k>K].sum()
    p=abs(np.fft.fft(r)/n)**2
    D=p@((abs(target+k-target)<=K).astype(float)+(abs(abs(target-k)-target)<=K).astype(float))/20
    mass=r@r/n
    assert abs((low-high)*2-tail)<1e-10
    assert D>=.1*(mass-4*tail)-1e-10
    return dict(beta=beta,rate=m,n=n,mass=mass,work_lo=low,work_hi=high,
                slope=tail,budget_bound=max(0,mass-4*low/.75)/10,
                slope_bound=max(0,mass-4*tail)/10,D=D,carrier_work=work(target),
                work_design=int(mass>=.90 and low<=.015),
                slope_design=int(mass>=.90 and low-high<=.01))
def launch(n,m,beta,nu):
    a=np.tile(gate(n,m,beta),4)
    t=(np.arange(n*4)+.5)*2*np.pi/n
    q=np.sqrt(2)*np.cos(t*nu)
    k=abs(np.fft.fftfreq(len(q),1/n))
    def powers(u): return abs(np.fft.fft(u)/len(q))**2
    out=powers(a*q)
    v=np.sqrt(2*nu)*np.cos(nu*t+np.pi/4)
    raw=powers(a*v)
    D=powers((2*a[0]-1)*q/np.sqrt(10))[abs(k-nu)<=K].sum()
    return (out@k).sum()-nu,D,out.sum(),raw.sum()-nu,out[0]@k-nu
data=[calc(32768,m,b) for m in (1,2,4,8,9,12,16,32) for b in (0,2,4,6,7,8,10,12,16,24)]
save(name+'-data',data)
mesh=[]
for n in 2**np.arange(8,16):
    for m,b in [(1,1000),(12,1000),(12,16),(1,7),(12,-1)]:
        row=calc(n,m,b)
        w,_,q,raw,one=launch(n,m,b,lo)
        v,D,u,_,_=launch(n,m,b,target)
        row.update(work_direct=w,action_error=abs(q-1),work_error=abs(w-row['work_lo']),
                   direct_D=D,raw_work=raw,one_arm_work=one,
                   target_error=abs(v-row['carrier_work']))
        if n==32768 and b<1000:
            assert max(abs(D-row['D']),abs(q-1),abs(raw),row['target_error'],row['work_error'])<1e-9
            if b==-1: assert abs(w-(m-lo)*.5)<1e-10
        mesh.append(row)
save(name+'-mesh',mesh)
# The control changes at the high probe. Work readings at the low probe
# are identical to a constant-pass gate but have no bearing on the new column.
controls=[]
for m,b in [(1,7),(12,16),(1,1000),(12,-1),(32,24)]:
    w,_,_,raw,missing=launch(32768,m,b,lo)
    _,D,_,_,_=launch(32768,m,b,target)
    controls.append(dict(m=m,beta=b,excess=w,one_arm=missing,raw_excess=raw,
                         measured_D=D,changing_gate_calibration=0.))
save(name+'-controls',controls)
rng=np.random.default_rng(8404)
trials=[]
n=2000
cut=.082-.002-.1*np.sqrt(np.log(100)/(2*n))
for tag,mean in [('boundary',.080),('gray',.002),('small',.070),('unit',.10)]:
    # Stress surrogate at the endpoints of the bounded range
    k=rng.binomial(n,mean/.1)
    trials.append(dict(case=tag,n=n,score_mean=mean,simulated=.1*k/n,cut=cut,
                  reject=int(.1*k/n<cut),prob_reject=binom.cdf(np.ceil(10*n*cut)-1,n,mean/.1)))
save(name+'-trials',trials)
fig,(a,b)=figure(name,'The drive sees sidebands that the receiver misses',(10.4,4.05))
for m,c in [(1,blue),(4,orange),(12,green)]:
    freqs=np.arange(.25,41,.25)
    v=gate(32768,m,8)
    spectrum=(abs(np.fft.fft(v)/32768)**2).sum(axis=0)
    k=abs(np.fft.fftfreq(32768,1/32768))
    a.plot(freqs,[spectrum@np.maximum(0,k-f) for f in freqs],label=f'{m} cycles',color=c,lw=2)
a.axvspan(lo,hi,color=gray,alpha=.2)
a.set(title='Excess energy at fixed action',xlabel='Carrier / gate frequency',ylabel='Work in reference units')
a.legend(fontsize=9)
pts=[r for r in data if r['beta']==8]
for key,c,label,style in [('D',blue,'Collected','o-'),('slope_bound',orange,'Bound from work change','s--')]:
    b.plot([r['rate'] for r in pts],[r[key] for r in pts],style,color=c,label=label)
b.axvline(8,color=gray,ls=':')
b.set(title='At the high carrier',xlabel='Gate cycles per period',ylabel='Dark-port action fraction',ylim=(-.006,.125))
b.legend(fontsize=9)
finish(fig,name)
print([r for r in data if r['work_design'] or r['slope_design']][:4])
