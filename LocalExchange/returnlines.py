"""Reversed power-wave transfers, phase cycling and products."""
from common import np,save,figure,finish,blue,green,gray,orange
name='returnlines'
rng=np.random.default_rng(8406)
N=2000
eps=.001+2*.025*np.sqrt(np.log(4*6/.01)/N)
# 1,-1 folded, 3<-1 and reverse, 3<-2, 1<-2, 2<-2
pairs=[(1,-1),(3,1),(3,2),(1,2),(2,2),(1,3)]
def filt(k,alpha,orientation):
    return np.abs(k)**alpha*np.exp(1j*np.sign(k)*orientation*alpha*np.pi/2)
def direct(p,q,a,c,B):
    out=[]
    for y,x in pairs:
        b=B.get(abs(y-x),0j)
        b=b if y>=x else b.conjugate()
        f=p[abs(x)-1]
        out.append(q[y-1]*(f if x>0 else f.conjugate())*b*filt(y,a,c)/filt(x,a,c))
    return np.array(out)
def phasecycle(p,q,a,c,B,n=128):
    t=2*np.pi*np.arange(n)/n
    gate=B[0]+sum(2*(v*np.exp(1j*j*t)).real for j,v in B.items() if j)
    freqs=np.fft.fftfreq(n,1/n)
    H=filt(freqs,a,c)
    H[0]=1
    table=np.empty((3,3,2),complex)
    for x in (1,2,3):
        for h,z in enumerate((1.,1j)):
            v=2*(z*p[x-1]*np.exp(1j*x*t)).real
            u=np.fft.ifft(np.fft.fft(v)/H).real
            field=np.fft.fft(gate*u)*H/n
            table[:,x-1,h]=q*field[1:4]
    return np.array([(table[y-1,abs(x)-1,0]-1j*np.sign(x)*table[y-1,abs(x)-1,1])/2 for y,x in pairs])

def product(r):
    return r[0]*r[1].conjugate()*r[2]*r[3]*r[4].conjugate()
def measure(r):
    v=product(r)
    amp=abs(r)
    if min(amp[:5])<=eps:
        angle=np.pi
    else:
        angle=np.arcsin(eps/amp[:5]).sum()
    def reject(t): return int(abs(np.angle(v*np.exp(-1j*t)))>angle)
    return dict(phase=np.angle(v),phase_error=angle,reject_raw=reject(0),reject_ret=reject(np.pi/2),
        reject_adv=reject(-np.pi/2),amplitude=amp[1]/amp[5] if amp[5]>0 else 0.,
        low=max(amp[1]-eps,0)/(amp[5]+eps),high=(amp[1]+eps)/(amp[5]-eps) if amp[5]>eps else 'inf')
def noise():
    return .025*np.exp(1j*rng.uniform(0,2*np.pi,size=(N,3,3,2)))
def estimate(r):
    z=noise()
    e=np.stack([(z[:,y-1,abs(x)-1,0]-1j*np.sign(x)*z[:,y-1,abs(x)-1,1])/2 for y,x in pairs],axis=1)
    return r+e.mean(axis=0)
data,mesh,trials=[],[],[]
B={0:.5,1:.12*np.exp(.63j),2:.10*np.exp(1.1j)}
L=np.array([.83,.81,.72])*np.exp(1j*np.array([.5,1.8,-1.1]))
H=filt(np.arange(1,4),.5,1)/3**.25
for tag,a,c in [('raw',0,1),('retarded',.5,1),('advanced',.5,-1),
                ('extra',.5,1),('missing',.5,1),('late',.5,1),('mimic',0,1),
                ('reference',.5,1),('drift',.5,1)]:
    p=L.copy()
    q=L.copy()
    b=B.copy()
    if tag=='extra': b.update({3:.013j,4:-.01,6:.005})
    if tag=='missing': b[1]=0.
    if tag=='late':
        p=L*np.exp(1j*2.3*np.arange(1,4))
        q=p.copy()
        b={k:v*np.exp(.71j*k) for k,v in B.items()}
    if tag in ('mimic','reference'):
        p=q=.7*np.exp(1j*np.angle(L))
        if tag=='mimic':
            p=p/H
            q=q*H
            assert max(abs(p))<=1 and max(abs(q))<=1
    r=direct(p,q,a,c,b)
    if tag=='mimic': fake=r.copy()
    if tag=='reference': assert max(abs(fake-r))<1e-10
    if tag=='drift':
        # The second harmonic phase changes when exciting mode 1 compared
        # with mode 2. A clock jump changes both harmonics consistently.
        r[:2]*=np.exp(.8j)
        r[2]*=np.exp(.6j)
        r[3]*=np.exp(-.6j)
        r[5]*=np.exp(-.1j)
    for n in (8,16,32,128):
        check=phasecycle(p,q,a,c,b,n)
        err=max(abs(check-direct(p,q,a,c,b)))
        if n>=32: assert err<1e-10
        mesh.append(dict(test=tag,n=n,max_error=err))
    if tag=='drift':
        # Simultaneous pump shifts per tone cancel. An additional phase
        # slip between the two receiver channels or phase settings does not.
        r[2]*=np.exp(-1j*np.pi/2)
    obs=estimate(r)
    assert max(abs(obs-r))<eps
    trials.append(dict(case=tag,cycles=N,radius=eps,**measure(obs)))
    for j,(y,x) in enumerate(pairs):
        data.append(dict(case=tag,x=x,y=y,real=r[j].real,imag=r[j].imag,
                         abs_error=abs(obs[j]-r[j]),magnitude=abs(r[j])))
save(name+'-data',data)
save(name+'-trials',trials)
save(name+'-mesh',mesh)
fig,(a,b)=figure(name,'A return trip removes unknown reciprocal line phases',(10.4,4.2))
stress=[]
for tag,alpha,c,col in [('Raw',0,1,blue),('Retarded',.5,1,orange),('Advanced',.5,-1,green)]:
    for j in range(100):
        g=rng.uniform(.60,.97,3)*np.exp(1j*rng.uniform(-np.pi,np.pi,3))
        pars={0:.5,1:.12*np.exp(1j*rng.random()*2*np.pi),2:.10*np.exp(1j*rng.random()*2*np.pi)}
        r=phasecycle(g,g,alpha,c,pars)
        theta=np.angle(product(r))
        ratio=abs(r[1]/r[5])
        assert abs(theta-c*alpha*np.pi)<1e-10 and abs(ratio-3**(2*alpha))<1e-10
        out=measure(estimate(r))
        stress.append(dict(test=tag,trial=j,first=np.angle(r[0]*r[1].conjugate()),truth=theta,
                           ratio=ratio,**out))
    sub=stress[-100:]
    a.scatter([q['first'] for q in sub],[q['phase'] for q in sub],s=8,alpha=.7,color=col,label=tag)
a.set(xlabel='Before the phase cancellation (rad)',ylabel='Product phase (rad)',title='100 reciprocal lines per model',ylim=(-2,2))
a.legend(fontsize=8,ncol=3,loc='upper center',bbox_to_anchor=(.5,.41))
for j,key in enumerate(('raw','retarded','advanced','mimic')):
    row=next(z for z in trials if z['case']==key)
    b.errorbar(row['amplitude'],j,xerr=[[row['amplitude']-row['low']],[row['high']-row['amplitude']]],
               color=[blue,orange,green,gray][j],fmt='o',capsize=4)
b.set(yticks=[0,1,2,3],yticklabels=['Raw','Retarded','Advanced','Unequal lines'],ylim=(-.6,3.6),
      xlabel='Up / down amplitude ratio',title='The unequal lines imitate the result')
b.axvline(1,ls=':',color=blue)
b.axvline(3,ls=':',color=orange)
save(name+'-lines',stress)
finish(fig,name)
print(trials[:2])
