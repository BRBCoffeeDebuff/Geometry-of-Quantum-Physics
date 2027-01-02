"""One four-mode signal, three live meter modes. Positive spectral factors via Fourier logs."""
from common import np,save,figure,finish,blue,green,orange,gray
from zzcopies import column,alpha
from zzpasses import second,taper
from zzsilent import sizes,rates
from zerotrace import effects
from phaseorder import adaptive
from scipy.special import roots_legendre
name='zzthin'

def target(t,j,r,c):
    a=(1-np.cos(t))/2
    y=a if j==1 else second(a,taper(2**j-1))
    y=np.clip(y,0,1)
    A,B=rates(y,r,c)
    return np.c_[A,B,np.maximum(0,1-A-B)]
def factor(y,d,floor):
    # Add a small, known three-way randomization before taking the logarithm.
    a=np.log(y*(1-3*floor)+floor)
    F=np.fft.fft(a,axis=0)/len(a);F[0]*=.5;F[len(a)//2:]=0.
    v=np.fft.fft(np.exp(np.fft.ifft(F,axis=0)*len(a)),axis=0)/len(a)
    return v[:d+1].real
def reduce(v):
    Q=[];res=0.
    for _ in range(len(v)-1):
        unit=v[0]/np.linalg.norm(v[0])
        z=v[-1]-unit*(unit@v[-1])
        if np.linalg.norm(z)<1.e-25:
            e=np.eye(3)[np.argmin(abs(unit))]
            z=e-unit*(unit@e)
        z/=np.linalg.norm(z);P=np.outer(z,z)
        res=max(res,np.linalg.norm(v[-1]@(np.eye(3)-P)),np.linalg.norm(v[0]@P))
        Q.append(z)
        v=v[:-1]+np.diff(v,axis=0)@P
    v=v[0]/np.linalg.norm(v[0])
    return v,np.array(Q[::-1]),res
def synthesis(L,N=131072,floor=1.e-10):
    out=[]
    for j,r,b,c in sizes(L):
        d=r*(1 if j==1 else 2**j-2)
        v=factor(target(2*np.pi*np.arange(N)/N,j,r,c),d,floor)
        x,Q,res=reduce(v)
        out.append((j,r,b,c,x,Q,res))
    return out
def runfilter(t,x,Q):
    a=np.tile(x+0j,(len(t),1));f=np.expm1(1j*t)
    for v in Q:a+=(f*(a@v))[:,None]*v
    return a
def tests():
    rows=[];settings=[];sets={}
    for L in [2,6]:
        sets[L]=synthesis(L)
        for j,r,b,c,x,Q,res in sets[L]:
            for h,v in enumerate(np.vstack([x,Q])):
                settings.append(dict(L=L,j=j,step=h,a=v[0],b=v[1],c=v[2]))
            for kind,n,shift in [('grid',4096,0.),('held',3001,.37)]:
                t=2*np.pi*(np.arange(n)+shift)/n
                raw=runfilter(t,x,Q);y=abs(raw)**2
                even=abs(abs(runfilter(-t,x,Q))**2-y).max()
                norm=abs(y.sum(1)-1).max()
                err=abs(y-target(t,j,r,c)).max()
                assert max(norm,even)<1.e-8 and err<1.e-6
                rows.append(dict(L=L,j=j,kind=kind,n=n,d=len(Q),degree_drop_residual=res,
                        norm=norm,even=even,target=err))
    save(name+'-checks',rows);save(name+'-settings',settings)
    return sets

def dilation(T):
    U=[]
    for e in effects(2,T*alpha):
        d,H=np.linalg.eigh(e)
        U.extend(np.sqrt(d[1:])[:,None]*H[:,1:].conj().T)
    V=np.array(U)
    assert abs(V.conj().T@V-np.eye(3)).max()<1.e-10
    return V
def killed(x,Q):
    # Independently flip the phase of the delayed path with probability 1/2 at each step.
    rho=np.outer(x,x)
    for v in Q:
        P=np.outer(v,v);A=np.eye(3)-P
        rho=P@rho@P+A@rho@A
    return rho.diagonal()
def explicit(p,T,x,stages):
    v=dilation(T)@adaptive(np.array([p,1-p]),np.array([x,1-x]),T,np.zeros(2))
    v=v/np.linalg.norm(v);signal=v.copy()
    W=(2*np.outer(v,v.conj())-np.eye(4))@np.diag([1,1,-1,-1])
    t=np.arccos(1-2*np.linalg.norm(v[2:])**2)
    weight=1.;rows=[]
    for j,r,b,c,y,Q,res in stages:
        # An arbitrary phase operation commuting with W, only for the preservation test.
        from scipy.linalg import expm
        twist=expm(1j*(j+.71)*(W-W.conj().T)/(2j))
        assert abs(twist.conj().T@twist-np.eye(4)).max()<1.e-9
        state=np.kron(y,twist@signal)
        for u in Q:
            K=np.eye(12)+np.kron(np.outer(u,u),W-np.eye(4))
            state=K@state
        state=state.reshape(3,4);z=np.sum(abs(state)**2,axis=1)
        pred=weight*target(np.array([t]),j,r,c)[0]
        assert max(abs(z-pred))<1.e-6 and abs(z.sum()-np.linalg.norm(signal)**2)<1.e-8
        rows.append(dict(p=p,T=T,x=x,j=j,live_in=np.linalg.norm(signal)**2,left=z[0],right=z[1],
                         remain=z[2],difference=max(abs(z-pred))))
        signal=state[2];weight=pred[2]
    return rows
def calc(p,T,stages,N,L):
    d,w=roots_legendre(N);d=(1+d)/2;w/=2
    x=np.r_[p-p*d,p+(1-p)*d];w=np.r_[p*w,(1-p)*w]
    v=column(p,x,T)@dilation(T).T
    t=np.arccos(np.clip(1-2*np.sum(abs(v[:,2:])**2,axis=1),-1,1))
    z=[]
    for j,r,b,c,y,Q,res in stages:
        synth=abs(runfilter(t,y,Q))**2
        z.append((b,2*len(Q)+int(j==1),target(t,j,r,c),synth,killed(y,Q)))
    R=[]
    for mode,h in [('tree',2),('thin',3),('erased',4)]:
        for loss in [0.,1/sum(a[0] for a in z)]:
            cap=0;reach=np.ones_like(w);wrong=cost=dead=done=0.
            for i,a in enumerate(z):
                b=a[int(h!=2)];cap+=b;y=a[h]
                A,B=w[:N]@reach[:N],w[N:]@reach[N:]
                survival=(1-loss)**b
                wrong+=min(A,B)*(1-survival)
                dead+=(A+B)*(1-survival)
                cost+=(A+B)*(b if loss==0 else (1-survival)/loss)
                left,right,rest=y.T
                # Treat any tiny residual continuation at the deadline as a fair guess.
                if i==L-1:left=left+rest/2;right=right+rest/2;rest=0
                wrong+=survival*(w@(reach*np.where(x>p,left,right)))
                done+=survival*(w@(reach*(left+right)))
                reach*=survival*rest
            assert abs(dead+done-1)<1.e-8
            R.append(dict(L=L,p=p,T=T,mode=mode,loss=loss,cap=cap,mean=cost,erasure=dead,error=wrong))
    return R

def study():
    sets=tests();rows=[];tr=[]
    for p,T in [(.7,4),(.5,4),(.25,2)]:
        for L,s in sets.items():
            A=calc(p,T,s,192,L);B=calc(p,T,s,384,L)
            for a,b in zip(A,B):
                b['refinement']=max(abs(a[k]-b[k]) for k in ['mean','error','erasure'])
                assert b['refinement']<1.e-6
            assert abs(B[0]['error']-B[2]['error'])<1.e-6
            rows.extend(B)
        for x in [.01,.4*p,p,p+.00001,(1+p)/2,.99]:tr.extend(explicit(p,T,x,sets[6]))
    save(name+'-data',rows);save(name+'-trials',tr)
    return sets[6]
def chart(S):
    fig,(a,b)=figure(name,'Three possible exits at each stage, twelve live modes in all',(11,4.25))
    j,r,_,c,y,Q,_=S[2]
    t=np.linspace(0,np.pi,501)
    z=abs(runfilter(t,y,Q))**2
    for k,col,l in [(0,blue,'exit 1'),(1,orange,'exit 2'),(2,green,'continue')]:
        a.plot(np.cos(t),z[:,k],color=col,label=l)
    a.legend(fontsize=8,ncol=3,loc='upper center')
    a.set(xlabel='Cosine of the rotation angle',ylabel='Probability',title='Third stage, 25 comparisons',ylim=(-.02,1.22))
    i=np.arange(1,len(S)+1)
    b.bar(i-.19,[s[2] for s in S],.38,color=gray,label='full tree')
    b.bar(i+.19,[2*len(s[5])+int(s[0]==1) for s in S],.38,color=blue,label='twelve modes')
    b.set(xlabel='Stage',ylabel='Visits if the stage is completed',title='New schedule for the same ideal exits')
    b.legend(fontsize=8)
    finish(fig,name)
if __name__=='__main__':chart(study())
