"""Signed two-output interference. Batched unitary columns and separate full differential equation."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
name='phaseorder'
def propagate(p,x,T,n):
    d=x/(p+x);m=d.shape[-1]
    V=np.zeros((len(x),m+1),complex);V[:,0]=1
    def change(t,v):
        dy=np.empty_like(v)
        g=.4*np.sin(np.pi*t)**2/np.sqrt(m)
        dy[:,0]=(-.2+1.4*(3*t*t-2*t**3))*v[:,0]+g*v[:,1:].sum(1)
        dy[:,1:]=d*v[:,1:]+g*v[:,:1]
        return (-1j*T/n)*dy
    for i in range(n):
        a=change(i/n,V);b=change((i+.5)/n,V+.5*a)
        c=change((i+.5)/n,V+.5*b);e=change((i+1)/n,V+c)
        V+=(a+2*b+2*c+e)/6
    return V
def adaptive(p,x,T,d):
    m=len(p);v=np.zeros(m+1,complex);v[0]=1
    def diff(t,v):
        H=np.diag(np.r_[-.2+1.4*t*t*(3-2*t),x/(x+p)]).astype(complex)
        H[1:,0]=.4*np.sin(np.pi*t)**2*np.exp(1j*d)/np.sqrt(m);H[0,1:]=H[1:,0].conj()
        return -1j*T*(H@v)
    sol=solve_ivp(diff,(0.,1.),v,rtol=1.e-12,atol=1.e-14,method='DOP853',t_eval=[1])
    assert sol.success
    return sol.y[:,-1]
def read(z):
    i,j=np.triu_indices(z.shape[-1],1)
    A=z[...,i];B=z[...,j]
    y=(abs(A+1j*B)**2-abs(A-1j*B)**2)/2
    assert np.max(abs(y-2*(A*B.conj()).imag))<1.e-12
    return y
def cases():
    rows=[];angles=np.array([1.2,-1.3,.4])
    for tag,x in [('first',.3526330209155),('swap',.3526330209155),('tie',.2),
                  ('left',.35263301),('right',.35263304),('near',.200001)]:
        X=np.array([.2,x,.8-x]);p=np.array([.3,.3,.4])
        if tag=='swap':X=X[[1,0,2]]
        for T in [.5,1.,2.,4.,8.,16.,32.]:
            W=adaptive(p,X,T,angles)[1:];V=W*np.exp(-1j*angles)
            d=read(V)
            rows.append(dict(tag=tag,T=T,Q1=abs(V[0])**2,Q2=abs(V[1])**2,Q3=abs(V[2])**2,
                     signal=d[0],second=d[1],third=d[2],uncorrected=read(W)[0],
                     plus=abs(V[0]+1j*V[1])**2/2,minus=abs(V[0]-1j*V[1])**2/2))
    save(name+'-data',rows)
    return rows
def study(n=256):
    rng=np.random.default_rng(8722);trials=[];failed=[]
    for m in [2,3,8,16]:
        i,j=np.triu_indices(m,1)
        for T in [.5,1,2,4,8,16,32]:
            p=rng.dirichlet(np.ones(m),n);x=rng.dirichlet(np.ones(m),n)
            p[0]=np.r_[1.e-7,np.full(m-1,(1-1.e-7)/(m-1))]
            ang=rng.uniform(-np.pi,np.pi,(n,m));d=x/(x+p)
            w=propagate(p,x,T,max(64,64*T));v=w[:,1:]
            coarse=propagate(p,x,T,max(32,32*T))
            check=max(np.max(abs(w[k]*np.exp(1j*np.r_[0,ang[k]])-adaptive(p[k],x[k],T,ang[k]))) for k in [0,1,2])
            step=np.max(abs(w-coarse))
            assert max(step,check)<1.e-7,(m,T,step,check)
            gap=d[:,j]-d[:,i];signal=read(v);err=signal*np.sign(gap)
            if T<=4:
                assert np.all(err>0),(m,T,err.min())
                phi=np.angle(v[:,i]*v[:,j].conj())/(T*gap)
                assert phi.min()>.249 and phi.max()<.751
                assert np.min(abs(v))>.73*.2*T/np.sqrt(m)
            blind=read(v*np.exp(1j*ang))
            bad=np.nonzero(err<=0)
            if len(bad[0]):
                k,b=bad[0][0],bad[1][0]
                a=adaptive(p[k],x[k],T,ang[k])[1:]*np.exp(-1j*ang[k])
                failed.append(dict(m=m,T=T,row=k,i=i[b]+1,j=j[b]+1,gap=gap[k,b],signal=signal[k,b],adaptive=read(a)[b],
                       p=' '.join(map(str,p[k])),x=' '.join(map(str,x[k]))))
            win=d.argmin(1)[:,None]
            main=(win==i)|(win==j)
            trials.append(dict(m=m,T=T,n=n,pairs=err.size,misordered=sum(np.any(err<=0,axis=1)),
                    wrong_winner=sum(np.any((err<=0)&main,axis=1)),blind=sum(np.any(blind*gap<=0,axis=1)),
                    small=sum(np.any(abs(signal)<=.001,axis=1)),small_winner=sum(np.any((abs(signal)<=.001)&main,axis=1)),
                    least_margin=err.min(),refine=step,adaptive=check))
    save(name+'-trials',trials);save(name+'-failures',failed)
    return trials
def plot(rows,trials):
    fig,(a,b)=figure(name,'A quarter-turn comparison reveals the order hidden by equal powers',(11.55,4.4))
    r=[t for t in rows if t['T']==4 and t['tag'] in ['first','swap']]
    lab=['Original shares','Swapped shares']
    for k,t in enumerate(r):
        a.bar(np.arange(4)+.17*(2*k-1),[t[y] for y in ['Q1','Q2','plus','minus']],width=.34,
                color=[blue,orange][k],label=lab[k])
    a.set(xticks=range(4),xticklabels=['Port 1','Port 2','Mixer +','Mixer −'],ylabel='Power / N',ylim=(0,.28),
          title='Same port powers, opposite mixer imbalance')
    a.legend(fontsize=8,ncol=2)
    for m,col in zip([2,3,8,16],[blue,orange,green,gray]):
        t=[k for k in trials if k['m']==m]
        b.plot(np.arange(len(t)),[k['misordered']/k['n'] for k in t],marker='o',color=col,label=f'{m} leaves')
    b.axvspan(-.10,3,color=green,alpha=.09)
    b.set(xlabel='Sweep duration',ylabel='Fraction with a reversed pair',title='The order can wrap in a longer sweep',
          xticks=range(7),xticklabels=['0.5','1','2','4','8','16','32'],ylim=(-.07,1.1))
    b.legend(fontsize=8,loc='upper left')
    finish(fig,name)
if __name__=='__main__':plot(cases(),study())
