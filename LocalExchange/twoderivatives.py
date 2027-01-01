"""Reciprocity of a phase probe and a change in input share. Norm equals sqrt(action)."""
from common import np,save,figure,finish,blue,orange,green,gray

name='twoderivatives'
rng=np.random.default_rng(77001)
pi=np.pi
def norm2(v):
    return np.sum(abs(v)**2,axis=-1)
def inner(a,b):
    return np.sum(a.conj()*b,axis=-1)
def mix(v,angle):
    t=np.asarray(angle)[...,None]
    return np.cos(t)*v-1j*np.sin(t)*v[...,::-1]
def powerphase(v,k):
    a,b=np.moveaxis(v,-1,0)
    return v*np.exp(-2j*k*(a.conj()*b).real)[...,None]
def twist(v,k):
    w=v.copy()
    w[...,0]*=np.exp(-1j*k*abs(v[...,0])**2)
    return w
def run(v,case):
    n=norm2(v)
    if case=='shear':
        return twist(mix(v,.43),1.2)
    t=pi*(.5+n-1.5)
    k=0 if case=='omitted' else pi
    z=mix(powerphase(v,k),t)
    if case=='extra common':
        z*=np.exp(.9j*n*n)[...,None]
    return z
def backward(w,case):
    n=norm2(w)
    if case=='shear':
        return mix(twist(w,-1.2),-.43)
    v=mix(w,-pi*(n-1))
    if case=='extra common':
        v*=np.exp(-.9j*n*n)[...,None]
    if case!='omitted':
        v=powerphase(v,-pi)
    return v
def shift(v,d):
    return v*np.array([1,np.exp(1j*d)])
def eta(v,case,h):
    lo=shift(v,-h/2)
    hi=shift(v,h/2)
    return np.angle(inner(run(lo,case),run(hi,case))*inner(hi,lo))/h
def share(v):
    return abs(v[...,1])**2/norm2(v)
def inverse_derivative(v,case,h):
    w=run(v,case)
    return (share(backward(w*np.exp(h/4),case))-share(backward(w*np.exp(-h/4),case)))/h
def forward_derivative(v,case,h):
    return (share(run(v*np.exp(h/4),case))-share(run(v*np.exp(-h/4),case)))/h

n=2048
total=rng.uniform(.3,2.2,n)
frac=rng.random(n)
phi=rng.uniform(0,2*pi,n)
u=np.stack([np.sqrt(total*(1-frac)),np.sqrt(total*frac)*np.exp(1j*phi)],-1)
phase=rng.uniform(0,2*pi,n)
ref=2*total*pi*np.sqrt(frac*(1-frac))*np.sin(phi)
rows,checks=[],[]
for case in ['canonical','extra common','shear','omitted']:
    y=run(u,case)
    assert np.max(abs(norm2(y)-total))<1e-9
    assert np.max(abs(backward(y,case)-u))<1e-9
    for h in [.2,.05,.01,.002,.0004,.00008,.000016]:
        p=eta(u,case,h)
        w=inverse_derivative(u,case,h)
        f=forward_derivative(u,case,h)
        contrast=max(abs(p-w))
        checks.append(dict(case=case,h=h,max_reciprocity_error=contrast,
                           max_forward_difference=max(abs(p-f)),max_phase_rate=max(abs(p))))
    assert max(abs(p-eta(u*np.exp(1j*phase[:,None]),case,h)))<1e-7
    if case in ('canonical','extra common'):
        assert max(abs(p-ref))<1e-7
    if case=='omitted':
        assert contrast>5 and max(abs(p))<1e-7
    else:
        assert contrast<1e-7
    if case=='shear':
        assert max(abs(f))<1e-7 and max(abs(w))>.1
    for j in range(48):
        rows.append(dict(case=case,N=total[j],initial_second=frac[j],phi=phi[j],
                         overlap=p[j],inverse=w[j],forward=f[j]))
save(name+'-data',rows)
save(name+'-checks',checks)
assert np.max(abs(abs(run(u,'canonical'))-abs(run(u,'omitted'))))<1e-9
# Independent finite difference of the full real canonical matrix
def form_error(a,case):
    def back(x):
        return x[:2]+1j*x[2:]
    def forward(v):
        return np.r_[v.real,v.imag]
    t=1e-5
    d=np.array([(forward(run(a+t*back(x),case))-forward(run(a-t*back(x),case)))/(2*t)
                for x in np.eye(4)]).T
    J=np.block([[np.zeros((2,2)),np.eye(2)],[-np.eye(2),np.zeros((2,2))]])
    return np.linalg.norm(d.T@J@d-J)
forms=[]
for case in ['canonical','extra common','shear','omitted']:
    err=max(form_error(a,case) for a in u[:32])
    forms.append(dict(case=case,max_matrix_defect=err))
    assert (err<1e-5)==(case!='omitted')
save(name+'-forms',forms)
# Held-out finite comparison from actual recombined intensities
v=np.sqrt(.75)*np.array([1,1j])
def quadrature(v,h,case):
    lo=run(shift(v,-h/2),case)
    hi=run(shift(v,h/2),case)*np.exp(-1j*h/2)
    left=norm2(lo-1j*hi)
    right=norm2(lo+1j*hi)
    return (left-right)/(left+right)
q=quadrature(v,.10,'canonical')
expected=np.cos(.05)*np.sin(3*pi*np.sin(.05))
assert abs(q-expected)<1e-9
shots=1000
cut=.02+np.sqrt(2*np.log(1000)/shots)
trials=[]
for tag,bias in [('omitted',.02),('canonical',-.02)]:
    Q=quadrature(v,.10,tag)
    m=Q+bias
    sims=2*rng.binomial(shots,(1+m)/2,20000)/shots-1
    trials.append(dict(case=tag,mean=Q,bias=bias,cut=cut,shots=shots,
                       opposite_tail_bound=np.exp(-shots*(m-cut)**2/2),
                       reject=np.mean(sims>cut)))
assert trials[1]['opposite_tail_bound']<.05
save(name+'-trials',trials)
fig,(a,b)=figure(name,'A phase comparison predicts a change in the required input',(10.8,4.15))
for case,c in [('canonical',blue),('shear',green),('omitted',orange)]:
    r=[d for d in rows if d['case']==case]
    a.scatter([d['inverse'] for d in r],[d['overlap'] for d in r],s=14,color=c,label=case)
a.set(xlabel='Input share change per log action at fixed output',
      ylabel='Measured phase slope',title='The inverse experiment')
a.legend(fontsize=9,loc='upper left')
h=np.linspace(0,1.5,301)
for case,c in [('canonical',blue),('omitted',orange)]:
    b.plot(h,[quadrature(v,d,case) for d in h],label=case,c=c)
b.scatter([.10],[q],s=48,c=green,zorder=3,label='Reserved setting')
b.set(xlabel='Separation of the launch phases (radians)',ylabel='Signed output contrast',
      title='Same intensities, different interference',ylim=(-1.03,1.37))
b.legend(ncol=3,fontsize=8,loc='upper center')
finish(fig,name)
