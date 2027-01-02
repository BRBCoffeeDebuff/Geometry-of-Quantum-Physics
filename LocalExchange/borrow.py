"""An unknown bit energy, a strict common probe, and an endpoint-conserving cycle."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import solve_ivp
rng=np.random.default_rng(630201)
B=np.diag([0.,1.])
X=np.array([[0.,1.],[1.,0.]])
eye=np.eye
kron=np.kron
D=(.25,1.25)
T=2*np.pi
G=np.sqrt(3)/4
def norm(a):return np.linalg.norm(a,2)
def comm(a,b):return norm(a@b-b@a)
def strict():
    n=6
    P=np.diag([0.]+[1.]*(n-1))
    C=np.zeros((n,n));C[0,1]=C[1,0]=1.
    F=np.diag(np.ones(n-1),1);F=F+F.T-C
    H=kron(F+.5*P,eye(2))+kron(C,X)
    Q=kron(eye(n),B)-kron(P,eye(2))
    fixed=kron(H,eye(2))
    R=eye(2*n)-Q@Q
    V=.31*kron(R@H@R,X)
    bad=.31*kron(kron(eye(n),X),X)
    out=[]
    for name,op in [('strict',V),('unrestricted',.31*kron(H,X)),('broken',bad)]:
        for t in [.5,2.,np.pi,6.]:
            states=[];ratios=[];defects=[]
            for d in D:
                bare=fixed+d*kron(Q,eye(2))
                defects.append(comm(bare,op))
                u=expm(-1j*t*(bare+op))[:,0]
                states.append(u)
                ratios.append(norm(u[1::2])**2)
            if name=='strict': assert max(defects+[norm(states[1]-states[0])])<1.e-9
            out.append(dict(control=name,t=t,comm_lo=defects[0],comm_hi=defects[1],
                            vector_difference=norm(states[1]-states[0]),read_lo=ratios[0],read_hi=ratios[1]))
    return out
save('borrow-live',strict())
# order |0,r>, |0,b>, |0,e>, |1,r>, |1,b>, |1,e>
def run(d,t,v=G,h=.75,on=1,ref=.5,check=False):
    bare=kron(d*B,eye(3))+kron(eye(2),np.diag([0.,0.,h]))
    V=np.zeros((6,6));V[2,4]=V[4,2]=v
    H=bare+V
    u0=np.kron(eye(2)[on],np.sqrt([ref,1-ref,0.])).astype(complex)
    U=expm(-1j*t*H)
    u=U@u0
    A=kron(eye(2),np.outer([1,1j,0],[1,-1j,0])/2)
    dn=norm(u[:3])**2
    yes=np.vdot(u,A@u).real
    energy=np.vdot(u,bare@u).real
    ev=np.vdot(u,V@u).real
    delta=h-d
    w=np.hypot(v,delta/2)
    bright=np.exp(-1j*t*delta/2)*(np.cos(w*t)+1j*delta/(2*w)*np.sin(w*t)) if on else 1.
    expected=abs(np.sqrt(ref)-1j*np.sqrt(1-ref)*bright)**2/2
    err=max(abs(energy+ev-on*d),abs(dn-(1-on+on*(1-ref)*(v/w*np.sin(w*t))**2)),abs(yes-expected))
    if check:
        ode=solve_ivp(lambda s,z:-1j*H@z,(0,t),u0,method='DOP853',rtol=2.e-12,atol=2.e-14)
        assert ode.success
        err=max(err,norm(u-ode.y[:,-1]))
    assert err<1.e-9
    return dict(d=d,t=t,g=v,h=h,on=on,reference=ref,down=dn,yes=yes,energy=energy,
                interaction=ev,comm_V=comm(V,bare),comm_U=comm(U,bare),err=err)
data=[]
for d in D:
    for case,kwargs in [('cycle',{}),('empty',dict(on=0)),('no reference',dict(ref=0)),
                        ('wrong gap',dict(h=.9)),('halfway',dict(t=T/2)),('early',dict(t=.95*T))]:
        r=run(d,check=True,**dict({'t':T},**kwargs))
        if case=='cycle':assert max(r['comm_U'],r['down'],abs(r['yes']-int(d==D[0])))<1.e-9
        data.append(dict(case=case,**r))
save('borrow-data',data)
save('borrow-tests',[run(rng.uniform(.1,2),rng.uniform(.1,12),rng.uniform(.01,1),
                         rng.uniform(.1,1.5),1,rng.random(),True) for j in range(40)])
rows=[]
fig,(a,b)=figure('borrow','The mark returns after two distinguishable cycles',size=(10.,3.76))
for d,col in zip(D,[blue,orange]):
    xs=np.linspace(0,T,301)
    rr=[run(d,t) for t in xs]
    rows.extend(rr)
    a.plot(xs,[r['yes'] for r in rr],color=col,label='Gap '+str(d))
    b.plot(xs,[r['energy']-d for r in rr],color=col,label='Energy change, gap '+str(d))
b.plot(xs,[r['down'] for r in rr],color=green,label='Mark absent, either gap',ls='--')
a.set(xlabel='Contact duration',ylabel='Probability of a positive reading',ylim=(-.02,1.04))
b.set(xlabel='Time during contact',ylabel='Bare energy change or probability')
b.set_ylim(-.22,.58)
for ax in (a,b):
    ax.legend(fontsize=8,loc='upper left' if ax is a else 'upper center',bbox_to_anchor=(.02,1) if ax is a else (.5,1.02),ncol=1)
    ax.set_xticks([0,np.pi,T],['0','π','2π'])
finish(fig,'borrow')
save('borrow-series',rows)
print(data[0])
