"""Repeated star sweeps. Canonical row dynamics, independent propagators and signed records."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
from scipy.interpolate import BarycentricInterpolator
name='sweepagain'
def h(s,p,x,scale=1.):
    H=np.zeros(np.broadcast_arrays(p,x,s)[0].shape+(3,3))
    H[...,0,0]=-.2+1.4*s*s*(3-2*s)
    H[...,1,1]=x/(x+p);H[...,2,2]=(1-x)/(2-x-p)
    H[...,0,1:]=H[...,1:,0]=np.expand_dims(.4*scale*np.sin(np.pi*s)**2/np.sqrt(2),-1)
    return H
def op(p,x,T,scale=1.,rtol=3.e-12):
    initial=np.broadcast_to(np.eye(3,dtype=complex),np.shape(x)+(3,3)).copy()
    def diff(s,f):return (-1j*T*(h(s,p,x,scale)@f.reshape(initial.shape))).ravel()
    sol=solve_ivp(diff,(0,1),initial.ravel(),rtol=rtol,atol=.01*rtol,method='DOP853',t_eval=[1])
    assert sol.success
    return sol.y[:,-1].reshape(initial.shape)
def slices(p,x,T,n,scale):
    # Fourth-order symmetric composition of implicit-time midpoint propagators.
    u=1/(2-2**(1/3));c=np.array([u,1-2*u,u])
    t=(np.arange(n)[:,None]+(np.cumsum(c)-c/2))/n
    w,B=np.linalg.eigh(h(t,p,x,scale))
    R=((B*np.exp(-1j*T/n*c[None,:,None]*w)[...,None,:])@B.swapaxes(-1,-2)).reshape(-1,3,3)
    A=np.eye(3,dtype=complex)
    for r in R:A=r@A
    return A
def canonical(p,x,T,d,scale=1.,initial=0,undo=False,cycles=12):
    # Real and imaginary equations via complex derivative. No propagator or population update used.
    gains=np.array([p,1-p])
    z=np.sqrt([x,1-x])*np.exp(1j*np.array([.14,-.42]))
    wave=np.zeros((2,3),complex);wave[:,initial]=z
    y=np.r_[wave.ravel(),np.zeros(3)];data=[]
    def leg(y,back):
        shifts=np.asarray(d) if not back or undo else np.zeros(2)
        def diff(t,y):
            s=1-t if back else t
            c=y[:6].reshape(2,3)
            n=(abs(c)**2).sum(1);a=n/n.sum()
            diag=a/(gains+a)
            v=.4*np.sin(np.pi*s)**2/np.sqrt(2)*scale*np.exp(1j*shifts)
            H=np.diag(np.r_[-.2+1.4*(3*s*s-2*s**3),diag]).astype(complex)
            H[1:,0]=v;H[0,1:]=v.conj()
            derivative=gains/(gains+a)**2*(abs(c[:,1:])**2).sum(0)/n.sum()
            out=H@c.T+c.T*(derivative-derivative@a)
            torque=2*np.imag((c[:,1:].conj()*v*c[:,:1]).sum(0))
            if back and not undo:torque[:]=0.
            return ((-1 if back else 1)*T)*np.r_[(-1j*out.T).ravel(),-sum(torque),torque]
        sol=solve_ivp(diff,(0,1),y,method='DOP853',rtol=1.e-11,atol=1.e-13,t_eval=[1])
        assert sol.success
        return sol.y[:,-1]
    def pop(y):return (abs(y[:6].reshape(2,3))**2).sum(0)
    for j in range(cycles):
        mid=leg(y,False);end=leg(mid,True)
        impulse=(mid[6:]-y[6:]).real;net=(end[6:]-y[6:]).real
        err=np.max(abs(impulse-(pop(mid)-pop(y))))
        err=max(err,np.max(abs((abs(end[:6].reshape(2,3))**2).sum(1)-abs(z)**2)),abs(sum(net)),
                np.max(abs(net if undo else net-impulse)))
        assert err<1.e-7
        if undo:assert np.max(abs(end-y))<1.e-7
        data.append(np.r_[pop(y),pop(mid),pop(end),net,err])
        y=end
    return np.array(data)
def sequence(U,d,v,n,undo=False):
    rows=[]
    for j in range(n):
        D=np.exp(1j*d[j])
        w=D*np.einsum('...ab,...b->...a',U,v*D.conj())
        delta=abs(w)**2-abs(v)**2
        if undo:
            nxt=D*np.einsum('...ab,...a->...b',U.conj(),w*D.conj())
        else:nxt=np.einsum('...ab,...a->...b',U.conj(),w)
        rows.append(np.concatenate((abs(v)**2,abs(w)**2,abs(nxt)**2,np.zeros_like(delta) if undo else delta),axis=-1))
        v=nxt
    return np.stack(rows,axis=-2)
def witness(y):
    a=[y[...,i:i+4,:]-y[...,i+4:i+8,:][...,::-1,:] for i in range(2)]
    H=np.concatenate(a,axis=-1).swapaxes(-1,-2)
    return np.linalg.svd(H,compute_uv=False)[...,-1]
def examples():
    logs=[];control=[]
    for tag,p,x,T,d,initial,scale,undo in [
        ('primary',.7,.70,8,[.35,2.61],0,1,False),('away',.7,.21,8,[.35,2.61],0,1,False),
        ('near',.7,.697,32,[.35,2.61],0,1,False),('balanced',.5,.64,8,[1.1,2.75],0,1,False),
        ('leaf',.7,.21,8,[.35,2.61],2,1,False),('equal',.7,.70,8,[1.4,1.4],0,1,False),
        ('zero',.7,.54,8,[0,0],0,1,False),('off',.7,.7,8,[.35,2.61],0,0,False),
        ('inverse',.7,.70,8,[.35,2.61],0,1,True)]:
        y=canonical(p,x,T,d,scale,initial,undo)
        shifts=np.tile(np.r_[0,d],(12,1))
        v=np.eye(3,dtype=complex)[initial]
        out=[]
        for step in [None,8,16]:
            U=op(p,x,T,scale) if step is None else slices(p,x,T,int(step*T),scale)
            rec=sequence(U,shifts,v,12,undo)
            out.append(np.max(abs(y[:,:12]-rec)))
        sv=witness(y[:9,10:12])
        assert out[0]<1.e-7 and out[-1]<1.e-5 and sv<1.e-7,(tag,out,sv)
        control.append(dict(tag=tag,x=x,p=p,T=T,canonical=np.max(y[:,-1]),ode=out[0],coarse=out[1],
               refined=out[2],singular=sv,least_leaf=np.min(y[:,10:12]),least_total=np.min(-y[:,9])))
        for j,r in enumerate(y):
            logs.append(dict(case=tag,cycle=j+1,**dict(zip('before0 before1 before2 turn0 turn1 turn2 after0 after1 after2 source port1 port2 error'.split(),r))))
    save(name+'-data',logs);save(name+'-checks',control)
    return logs
def lookup(x,n):
    k=np.arange(n);z=(1+np.cos(np.pi*k/(n-1)))/2
    w=(-1.)**k;w[[0,-1]]*=.5
    # Explicit weights keep interpolation reproducible.
    return BarycentricInterpolator(z,op(.7,z,8),wi=w)(x)
def uniform(rng,n):
    v=rng.normal(size=(n,3))+1j*rng.normal(size=(n,3))
    return v/np.linalg.norm(v,axis=1)[:,None]
def ensemble(logs):
    rng=np.random.default_rng(8713);n=2000
    x=rng.random((n,9));A=lookup(x.ravel(),81).reshape(n,9,3,3)
    change=np.max(abs(A.reshape(-1,3,3)-lookup(x.ravel(),41)))
    direct=np.max(abs(op(.7,x[:115,0],8)-A[:115,0]))
    assert change<1.e-8 and direct<1.e-8
    initial=uniform(rng,n);center=np.zeros_like(initial);center[:,0]=1
    d=np.broadcast_to([0,.35,2.61],(9,n,3))
    varying=np.concatenate([np.zeros((9,n,1)),rng.uniform(0,2*np.pi,(9,n,2))],2)
    tests=[];values=[];scores=[]
    for tag in ['uniform','central','redraw','switch','mixed']:
        if tag=='redraw':q=abs(A[:,:,1:,0])**2
        else:
            y=sequence(A[:,0],varying if tag=='switch' else d,center if tag=='central' else initial,9)
            q=y[:,:,10:12]
            if tag=='mixed':q=(q+np.roll(q,1,axis=0))/2
        s=witness(q)
        if tag in ['uniform','central']:assert max(s)<1.e-7
        scores.append(s)
        tests.append(dict(model=tag,N=n,mean_port1=q[:,:,0].mean(),mean_port2=q[:,:,1].mean(),
                   negative=np.mean(q.min(2)<-1.e-8),median=np.median(s),maximum=max(s),over=int(sum(s>.008)),
                   over_double=int(sum(s>.016)),interp=change,external=direct))
        values.extend(dict(model=tag,run=i,smallest=t) for i,t in enumerate(s))
    save(name+'-trials',tests);save(name+'-scores',values)
    fig,(a,b)=figure(name,'The second sweep can take action back',(11.45,4.3))
    one=logs[:12];j=np.arange(1,13)
    a.axhline(0,color=gray,lw=.8)
    for col,key,label in [(blue,'port1','Port 1'),(orange,'port2','Port 2')]:
        a.plot(j,[r[key] for r in one],color=col,marker='o',label=label)
    a.plot(j,[r['turn2'] for r in one],ls='--',color=gray,label='Port 2 at turn')
    a.set(xlabel='Cycle with the same wave',ylabel='Change / initial wave action',xticks=[1,3,6,9,12],
          title='Signed changes at the 70/30 tie, T = 8');a.set_ylim(-1.,.88);a.legend(fontsize=8,ncol=3,loc='lower center')
    for col,s,label in zip([blue,orange,green,gray],(scores[0],scores[2],scores[3],scores[4]),
                            ['Same wave','Fresh starts','Vary angles','Mix records']):
        b.plot(np.sort(np.maximum(s,1.e-6)),np.arange(1,n+1)/n,color=col,lw=2,label=label)
    b.axvline(.008,color='black',ls='--',lw=1)
    b.set(xscale='log',xlim=(7.e-7,2),ylim=(0,1.04),xlabel='Smallest singular value, floor at 10⁻⁶',
          ylabel='Cumulative fraction',title='Nine pairs of readings per test')
    b.legend(loc='upper left',fontsize=8)
    finish(fig,name)
if __name__=='__main__':ensemble(examples())
