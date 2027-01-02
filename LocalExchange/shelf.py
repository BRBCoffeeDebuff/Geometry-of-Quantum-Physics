"""Moving to an unoccupied direction. No imports from either ideal solver."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm,schur,eigh
from scipy.integrate import solve_ivp
rng=np.random.default_rng(630601)
E=np.eye(4,dtype=complex)
P=np.diag([0.,0.,0.,1.])
X=np.zeros((4,4));X[2,3]=X[3,2]=1.
def inv(G):
    R=np.hypot(G,.25)
    t=np.arccos(-(.25/G)**2)/(2*R)
    return t,np.pi/R-t
def gate(src,dst):
    # polar extension of the isometry between two 3-dimensional frames
    u,_,vh=np.linalg.svd(dst@src.conj().T)
    U=u@vh
    assert np.linalg.norm(U@src-dst)<1.e-9
    a,V=schur(U,output='complex')
    return (V*(-np.angle(np.diag(a))))@V.conj().T
def frame(a,c,phase):
    b=(c-a*phase)/(1-a)
    vectors=np.array([[1,b],[0,np.sqrt(max(0.,1-abs(b)**2))],[0,0]],complex)*np.sqrt(1-a)
    vectors[2]=np.sqrt(a)*np.array([1,phase])
    return vectors
def compile_steps(a,n,G,M,skip=False):
    r=np.sqrt(1-2*a)
    first=np.arccos(-a/(1-a))
    step=2*np.arcsin(r/(2*n*a))
    t,u=inv(G);tau=t+u
    assert tau<=min(step,first)
    ops=[];src=np.eye(3,dtype=complex)[:,[0,0]]
    c=1.+0j
    for j,h in enumerate([first]+n*[step]):
        phase=1 if j==0 else 1j*np.exp(1j*(np.angle(c)-h/2))
        dst=frame(a,c,phase)
        A=np.zeros((4,4),complex);A[:3,:3]=gate(src,dst)
        pulse=[('on',t,G*X),('reverse',u,-G*X)]
        ops += [('route',np.pi/M,A*M/np.pi)]+pulse+[('wait',h if skip else h-tau,0*X)]+pulse
        src=dst.copy()
        src[2]*=-np.exp(1j*np.array([-.5,.5])*h)
        c=np.vdot(src[:,0],src[:,1])
    assert abs(c)<1.e-8
    A=np.zeros((4,4),complex);A[:3,:3]=gate(src,np.eye(3,dtype=complex)[:,:2])
    ops.append(('read',np.pi/M,A*M/np.pi))
    return ops,first+n*step
def run(ops,d,N=8,bias=0.,scale=1.,ode=False):
    H0=d*np.eye(4)+(.75+bias-d)*P
    U=E.copy();test=E[0].copy()
    area=0.;t=0.;rows=[];work=0.;peak=0.;current=0.;error=0.
    for name,width,V in ops:
        if name in ('on','reverse'):V=scale*V
        H=H0+V
        current=max(current,np.linalg.norm(V@H0-H0@V,2))
        z=U[:,0]
        ev,F=eigh(H)
        y=F.conj().T@z
        delta=(ev[:,None]-ev[None,:])*width/2
        area+=width*np.vdot(y,(F.conj().T@P@F*np.exp(1j*delta)*np.sinc(delta/np.pi))@y).real
        times=np.linspace(0,width,N+1)
        w=F@(y[:,None]*np.exp(-1j*ev[:,None]*times))
        ps=abs(w[3])**2
        peak=max(peak,max(ps))
        rows.extend([dict(t=t+x,segment=name,down=p,energy_shift=(.75+bias-d)*p) for x,p in zip(times,ps)])
        U=expm(-1j*H*width)@U
        work+=(np.vdot(z,V@z)-np.vdot(U[:,0],V@U[:,0])).real
        if ode:
            sol=solve_ivp(lambda s,z:-1j*H@z,[0,width],test,rtol=1.e-12,atol=1.e-14,method='DOP853')
            assert sol.success
            test=sol.y[:,-1];error=max(error,np.linalg.norm(U[:,0]-test))
        t+=width
    assert abs(work-(.75+bias-d)*abs(U[3,0])**2)<1.e-8 and error<1.e-8
    return dict(t=t,positive=abs(U[0,0])**2,down=abs(U[3,0])**2,peak=peak,area=area,
                mean=area/t,comm_end=np.linalg.norm(U@H0-H0@U,2),comm_during=current,work=work,ode=error),rows
def swaps():
    for j in range(32):
        G=.25+100*rng.random()
        a,b=inv(G)
        for d in [-.5,.5]:
            U=expm(-1j*(d*P-G*X)*b)@expm(-1j*(d*P+G*X)*a)
            error=np.linalg.norm((U@U+np.exp(-1j*d*(a+b))*E)[2:,2:])
            assert max(abs(U[2,2]),error)<1.e-8
            yield dict(i=j,g=G,d=d,miss=abs(U[2,2]),repeat_error=error)
save('shelf-swaps',list(swaps()))
data=[];checks=[];paths=[]
for a,n,G in [(.25,8,16),(.1,8,16),(.375,8,32),(.25,16,32),(.25,32,128),(.25,64,512),(.25,128,2048)]:
    M=2*G
    primary=(a,n,G)==(.25,8,16)
    for case,bias,scale in [('correct',0,1),('omit phase',0,1),('energy error',.05,1),('drive error',0,1.01)]:
        if not primary and case!='correct':continue
        ops,ideal=compile_steps(a,n,G,M,case=='omit phase')
        for d in [.25,1.25]:
            r,trace=run(ops,d,48 if primary else 4,bias,scale,primary)
            if case=='correct':
                assert max(abs(r['positive']-int(d==.25)),r['down'],abs(r['peak']-a),
                           abs(r['area']-ideal*a),abs(r['comm_end']),abs(r['work']),
                           abs(r['t']-ideal-(n+1)*sum(inv(G))-(n+2)*np.pi/M))<1.e-8
            data.append(dict(case=case,cap=a,n=n,G=G,M=M,d=d,ideal_time=ideal,**r))
            if primary:
                if case=='correct' and d==.25:paths=trace
                for m in [8,32,128]:
                    q,_=run(ops,d,m,bias,scale)
                    checks.append(dict(case=case,d=d,N=m,peak=q['peak']))
save('shelf-data',data);save('shelf-series',paths);save('shelf-checks',checks)
fig,(a,b)=figure('shelf','An extra marked state keeps the probe below the cap',size=(10.2,3.9))
a.plot([p['t'] for p in paths],[p['down'] for p in paths],color=blue)
a.axhline(.25,color=orange,ls='--',label='Cap')
a.set(xlabel='Time, including all rotations',ylabel='Missing probability',ylim=(-.01,.33))
a.legend(fontsize=8)
rows=[r for r in data if r['case']=='correct' and r['d']==.25 and r['cap']==.25]
ix=np.arange(len(rows))
b.bar(ix,[r['t'] for r in rows],color=orange,label='Control overhead')
b.bar(ix,[r['ideal_time'] for r in rows],color=blue,label='Time in ideal model')
b.set_xticks(ix,[str(r['G']) for r in rows])
b.set(xlabel='Exchange strength (steps also increase)',ylabel='Elapsed time',ylim=(0,10.5))
b.legend(fontsize=8)
finish(fig,'shelf')
print(data[0])
