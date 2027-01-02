"""Permutation-symmetric one-photon receiver. Train on a symmetric mixture, test on unpermuted columns."""
from common import np,save,figure,finish,blue,orange,green,gray
from phaseorder import adaptive,propagate
from scipy.optimize import minimize_scalar
name='unknownchoice'
def solve(v,w):
    n,D=v.shape;m=D-1
    # Columns in T are the center and uniform leaf. Rows in R point to individual labels.
    T=np.zeros((D,2));T[0,0]=1;T[1:,1]=1/np.sqrt(m)
    P=np.eye(D)-T@T.T;R=P[1:]*np.sqrt(m/(m-1))
    t=v@T;u=(v*R[w]).sum(1)
    A=t.T@t.conj()/n;b=t.T@u.conj()/n;c=np.mean(abs(u)**2)
    d=0 if m==2 else max(0.,(1-np.trace(A).real-c)/(m-2))
    lim=(m-1)/m;g=np.linalg.norm(b)
    e=lim if c>=d or m==2 else min(lim,(g/(d-c))**2/m)
    f=0 if m==2 else (lim-e)/(m-2)
    L=np.trace(A).real/m
    def objective(h):return L+2*g*np.sqrt(h/m)+h*c+(lim-h)*d
    independent=minimize_scalar(lambda h:-objective(h*h),bounds=(0,np.sqrt(lim)),method='bounded',
                                 options={'xatol':1.e-14})
    optimum=objective(e)
    gap=abs(optimum-max(-independent.fun,objective(lim),objective(0)))
    assert gap<1.e-8
    effects=[];states=[]
    for r in R:
        G=np.outer(r,r)
        H=np.outer(T@b,r)
        state=T@A@T.T+H+H.conj().T+c*G+d*(P-G)
        effect=T@T.T/m+e*G+f*(P-G)
        if g>1.e-15:effect=effect+np.sqrt(e/m)*(H+H.conj().T)/g
        effects.append(effect);states.append(state)
    E=np.array(effects);rho=np.array(states)
    # Full dual, independent of any parameterization of the competing measurement.
    dual=(rho@E).mean(0);Y=(dual+dual.conj().T)/2
    shift=max(0.,-np.linalg.eigvalsh(Y-rho/m).min())
    err=max(np.max(abs(sum(E)-np.eye(D))),-np.linalg.eigvalsh(E).min(),-np.linalg.eigvalsh(rho).min(),
            abs(Y.trace().real+D*shift-optimum),gap)
    assert err<1.e-8,(m,err,optimum)
    return E,dict(opt=optimum,L=L,c=c,d=d,g=g,e=e,f=f,dual=Y.trace().real+D*shift,check=err)
def basis(m,E):
    # Extract the invariant direction that interferes with the leaf differences.
    T=np.zeros((m+1,2));T[0,0]=1;T[1:,1]=1/np.sqrt(m)
    r=(np.eye(m+1)-T@T.T)[1:]
    a=T.T@E[0]@r[0];a=a/np.linalg.norm(a)
    plus=T@a;spare=T@np.array([-a[1].conjugate(),a[0].conjugate()])
    W=np.vstack([spare,plus[None,:]/np.sqrt(m)+r]).conj()
    assert np.max(abs(W@W.T.conj()-np.eye(m+1)))<1.e-10
    for i in range(m):
        assert np.max(abs(np.outer(W[i+1].conj(),W[i+1])+np.outer(W[0].conj(),W[0])/m-E[i]))<1.e-9
    return W
def controls():
    rows=[]
    for m in [2,3,8]:
        D=m+1
        for mode,z,goal in [('center',np.eye(D)[:1],1/m),('bright',np.eye(D)[1:2],1.)]:
            E,info=solve(z,np.zeros(1,int));assert abs(info['opt']-goal)<1.e-8
            rows.append(dict(m=m,case=mode,target=goal,**info))
        if m>2:
            v=np.zeros((1,D));v[0,2:4]=[1,-1];v/=np.sqrt(2)
            goal=(m-1)/(m*(m-2))
            E,info=solve(v,np.zeros(1,int));assert abs(info['opt']-goal)<1.e-8
            rows.append(dict(m=m,case='orthogonal',target=goal,**info))
    save(name+'-controls',rows)
def study():
    rng=np.random.default_rng(8726);tr=4096;n=8192
    rows=[];data=[];ops=[];modes=[]
    for tag,m,T in [('primary',3,4),('binary',2,4),('eight',8,4),('short',3,1),('long',3,8)]:
        x=rng.dirichlet(np.ones(m),size=tr+n);p=np.ones_like(x)/m
        v=propagate(p,x,T,64*T);u=propagate(p[:64],x[:64],T,32*T)
        step=np.max(abs(v[:64]-u))
        check=max(max(abs(v[k]-adaptive(p[k],x[k],T,np.zeros(m)))) for k in [0,1,tr,tr+1])
        assert max(step,check)<1.e-7
        v/=np.linalg.norm(v,axis=1)[:,None];w=x.argmin(1)
        E,info=solve(v[:tr],w[:tr])
        assert info['f']==0 and info['g']>0
        optic=basis(m,E)
        for k in range(m+1):
            for l in range(m+1):
                modes.append(dict(tag=tag,output=k,input=l,real=optic[k,l].real,imag=optic[k,l].imag))
        W=w[tr:];V=v[tr:];q=abs(V)**2
        # Frozen receiver, original-port guess, optimum diagonal receiver fitted on training set.
        read=np.einsum('bi,kij,bj->bk',V.conj(),E,V).real
        assert np.min(read)>-1.e-10 and np.max(abs(read.sum(1)-1))<1.e-10
        photons=abs(V@optic.T)**2
        assert np.max(abs(photons[:,1:]+photons[:,:1]/m-read))<1.e-9
        direct=q[:,0]/m+q[np.arange(n),1+W]
        other=q[:,0]/m+(1-q[:,0]-q[np.arange(n),1+W])/(m-1)
        tp=abs(v[:tr])**2
        hit=np.mean(tp[np.arange(tr),1+w[:tr]])
        erased=direct if hit>=(1-np.mean(tp[:,0])-hit)/(m-1) else other
        good=read[np.arange(n),W]
        blind=rng.random(n);result=(blind[:,None]>np.cumsum(read,axis=1)[:,:-1]).sum(1)
        val=(W==result).mean()
        trainrad=np.sqrt((m+1)/m)*(1+np.sqrt(np.log(5/.05)))/np.sqrt(tr)
        vrad=np.sqrt(np.log(10/.05)/(2*n))
        rows.append(dict(tag=tag,m=m,T=T,**info,validate=good.mean(),direct=direct.mean(),erased=erased.mean(),
             sampled=val,train_radius=trainrad,val_radius=vrad,paired_se=np.std(good-direct,ddof=1)/np.sqrt(n),
             loss72=.72*good.mean()+.28/m,step=step,adaptive=check))
        for k in range(m):
            take=W==k
            data.append(dict(tag=tag,winner=k+1,held=int(sum(take)),correct=int(sum(result[take]==k)),
                probability=good[take].mean(),direct=direct[take].mean(),erased=erased[take].mean()))
            for i in range(m+1):
                for j in range(m+1):
                    ops.append(dict(tag=tag,answer=k+1,row=i,col=j,real=E[k,i,j].real,imag=E[k,i,j].imag))
    save(name+'-modes',modes);save(name+'-trials',rows);save(name+'-data',data);save(name+'-effects',ops)
    fig,(a,b)=figure(name,'One photon, one guess, an unknown launch',(11.5,4.5))
    for ax,ix,title,labels in [(a,[1,0,2],'More branches at duration 4',['2 leaves','3 leaves','8 leaves']),
                               (b,[3,0,4],'Longer sweeps with three branches',['T = 1','T = 4','T = 8'])]:
        for key,col,label,shift in [('direct',gray,'Direct',-1),('erased',orange,'Phase erased',0),
                                    ('validate',blue,'Coherent',1)]:
            ax.bar(np.arange(3)+.25*shift,[rows[i][key] for i in ix],color=col,width=.24,label=label)
        for j,i in enumerate(ix):ax.hlines(1/rows[i]['m'],j-.42,j+.42,colors='black',lw=1.15,linestyles='--')
        ax.set(xticks=range(3),xticklabels=labels,ylabel='Held-out success probability',title=title)
        ax.set_ylim(0,max(rows[i]['validate'] for i in ix)*1.27)
        ax.legend(ncol=3,fontsize=8,loc='upper center')
    finish(fig,name)
if __name__=='__main__':controls();study()
