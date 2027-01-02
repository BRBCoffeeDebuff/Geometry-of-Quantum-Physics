"""A halfway fringe and the full rate budget in each bosonic number sector."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
name='fringecost'
pi=np.pi
def lab(n,mode):
    j=np.arange(n)
    E=np.diag(np.sqrt((n-j)*(j+1)),-1)
    M=(E+E.T)/n
    P=np.diag(np.arange(n+1)/n)
    v=np.eye(n+1)[0]
    if mode=='passive':H=1j*(E-E.T)
    elif mode=='slow':H=1j*(E-E.T)/n
    else:
        w=np.eye(n+1)[-1]
        if mode=='bestpair':w=(np.sqrt(3)*np.eye(3)[1]+w)/2
        H=1j*(np.outer(w,v)-np.outer(v,w))
    if mode=='tag':
        H=np.zeros((4,4),complex);v=np.eye(4)[0]
        H[3,0]=1j;H[0,3]=-1j
        M=np.kron(M,np.eye(2));P=np.kron(P,np.eye(2))
    return H,M,P,v
def run():
    rows=[];tests=[];mix=[]
    top=3*np.sqrt(6)/8
    fig,(a,b)=figure(name,'Same arrival fraction, different interference halfway',(10.7,4.1))
    for n in [1,2,3,8,27]:
        for mode in ['collective','passive','slow']+(['bestpair'] if n==2 else ['tag'] if n==1 else []):
            H,M,P,v=lab(n,mode)
            spread=np.linalg.eigvalsh(H)
            width=(spread[-1]-spread[0])/2
            t=np.linspace(0,pi/2,81)
            z=solve_ivp(lambda s,x:-1j*H@x,(0,pi/2),v.astype(complex),t_eval=t,
                        method='DOP853',atol=1.e-14,rtol=5.e-13)
            assert z.success
            y=z.y
            read=lambda M:np.sum(y.conj()*(M@y),axis=0).real
            q=read(P);V=read(M)
            err=max(np.max(abs(expm(-1j*h*H)@v-x)) for h,x in zip(t[::10],y.T[::10]))
            assert err<1.e-8
            if mode in ['passive','collective','tag']:assert max(abs(q-np.sin(t)**2))<1.e-8
            if mode=='passive':assert max(abs(V-np.sin(2*t)))<1.e-8
            if n>1 and width<=1+1.e-10:assert abs(V[40])<=top+1.e-8
            rows.append(dict(n=n,mode=mode,halfwidth=width,fringe=V[40],pad_middle=q[40],pad_final=q[-1],err=err))
            if (n,mode) in [(1,'collective'),(2,'collective'),(2,'bestpair'),(2,'passive')]:
                col,labname,lin={(1,'collective'):(blue,'Single','-'),(2,'collective'):(orange,'Pair flip','--'),
                                (2,'bestpair'):(green,'Best pair fringe','-'),(2,'passive'):(gray,'Pair, double width',':')}[n,mode]
                for ax,z in [(a,q),(b,V)]:
                    ax.plot(t/pi,z,color=col,label=labname,ls=lin,lw=2)
    save(name+'-data',rows)
    # Optimize over the full number-space state, independent of evolution and two-body proof.
    for n in [1,2,3,4,8,27,64]:
        _,C,_,x=lab(n,'collective')
        f=lambda s:np.linalg.eigvalsh(C+s*np.outer(x,x))[-1]-s/2
        sol=minimize_scalar(f,bounds=(0,4),method='bounded',options={'xatol':1.e-12})
        assert sol.success
        if n==2:assert abs(sol.fun-top)<1.e-8
        if n>1:assert sol.fun<=top+1.e-8
        tests.append(dict(n=n,penalty=sol.x,dual=sol.fun))
    save(name+'-trials',tests)
    for m in [2,3,8,1000000]:
        for w in [0.,.8,1.]:
            probbig=(1-w)/m
            mix.append(dict(large_n=m,single_prob=w,large_prob=probbig,vacuum_prob=1-w-probbig,
                    mean=w+m*probbig,mid_fringe=w,final_mean_pad=w+m*probbig,second_moment=w+m*m*probbig))
    save(name+'-mix',mix)
    a.set(xlabel='Time × reference half bandwidth / π',ylabel='Mean fraction in pad',title='Three curves coincide')
    b.set(xlabel='Time × reference half bandwidth / π',ylabel='Balanced power difference / input',title='Only two curves coincide')
    for ax in (a,b):
        ax.axvline(.25,color=gray,lw=.7,alpha=.6)
        ax.set_ylim(-.05,1.29);ax.legend(fontsize=8,ncol=2,loc='upper center')
    finish(fig,name)
if __name__=='__main__':run()
