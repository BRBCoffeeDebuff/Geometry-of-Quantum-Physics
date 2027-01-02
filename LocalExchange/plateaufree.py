"""Exterior growth diagnostic and independent real-axis time evolution."""
from common import np,save,figure,finish,blue,orange,green,gray
from nonzero import setup,integrate
from scipy.integrate import solve_ivp
name='plateaufree'
def check():
    tests=[];power=[]
    for label,p,T,k,mode,target in [('two',[.7,.3],4,0,'sin',6),('three',[.6,.3,.1],8,1,'sin',6),
                    ('eight',[.125]*8,8,2,'sin',6),('flat',[.7,.3],4,0,'flat',2),
                    ('delay',[.7,.3],4,0,'delay',0)]:
        z=[]
        for L in 2**np.arange(4,11):
            if mode=='delay':log=np.array([L+np.log(.4)]*2)
            else:
                A=setup(p,T,k,1j*L/T,mode)
                log=L+np.log([abs(integrate(A,tol=r)[0]) for r in [1.e-10,1.e-12]])
            z.append(log)
            if len(z)>2:
                coarse,d=(z[-1]-3*z[-2]+2*z[-3])/np.log(2)
                power.append(dict(tag=label,end=L,target=target,estimate=d,error=abs(d-target),refine=abs(d-coarse)))
        assert abs(d-target)<.10 and abs(d-coarse)<.001,(label,d)
    save(name+'-trials',power)
    return power
def real(p,x,T):
    p=np.array(p);x=np.array(x);m=len(p)
    def evolve(t,u):
        h=np.diag(np.r_[-.2+1.4*t*t*(3-2*t),x/(p+x)])
        h[1:,0]=h[0,1:]=.4*np.sin(np.pi*t)**2/np.sqrt(m)
        return (-1j*T*h@u.reshape(m+1,m+1)).ravel()
    result=solve_ivp(evolve,(0.,1.),np.eye(m+1,dtype=complex).ravel(),method='RK45',
                     rtol=2.e-11,atol=1.e-13,t_eval=[1])
    assert result.success
    U=result.y[:,-1].reshape(m+1,m+1)
    D=np.diag(np.r_[1,-np.ones(m)])
    v=D[:,0];y=[]
    for j in range(12):
        mid=D@U@D@v
        y.append(sum(abs(mid[1:])**2-abs(v[1:])**2))
        v=U.conj().T@mid
    return abs(U[0,0])**2,np.array(y)
def physical(power):
    fig,(a,b)=figure(name,'A constant center would leave no logarithmic correction',(11.35,4.3))
    for lb,col,marker in [('two',blue,'o'),('three',orange,'^'),('eight',green,'+'),('flat',gray,'x'),('delay','black','.')]:
        r=[i for i in power if i['tag']==lb]
        a.plot([i['end'] for i in r],[i['estimate'] for i in r],label=lb.capitalize(),
                marker=marker,color=col,ls='--' if lb=='eight' else '-')
    a.set(xscale='log',xlabel='Largest imaginary parameter λ',ylabel='Inferred power',ylim=(-.6,7.4),
            title='Mathematical continuation')
    a.legend(ncol=3,fontsize=8,loc='center right')
    rows=[];rec=[];j=np.arange(12)
    for tag,p,X,Y,T in [('primary',[.7,.3],[.1,.9],[.7,.3],8),('short',[.7,.3],[.1,.9],[.7,.3],4),
              ('slow',[.7,.3],[.1,.9],[.7,.3],32),('third',[.6,.3,.1],[.1,.4,.5],[.6,.3,.1],8),
              ('near',[.7,.3],[.699,.301],[.7,.3],8)]:
        z=[]
        for sample,x in enumerate([X,Y]):
            center,y=real(p,x,T);theta=np.arcsin(np.sqrt(y[0]))
            pred=np.sin(theta)*np.sin((4*j+1)*theta)
            assert np.max(abs(pred-y))<1.e-7
            z.append(center)
            for n in j:
                rows.append(dict(tag=tag,sample=sample,T=T,x1=x[0],cycle=n+1,center1=center,
                           total=y[n],prediction=pred[n],error=abs(pred[n]-y[n])))
            if tag=='primary':
                b.plot(j+1,y,marker='o',lw=1.7,color=[blue,orange][sample],label=f'X = {x[0]}')
        rec.append(dict(tag=tag,centerA=z[0],centerB=z[1],difference=abs(z[0]-z[1]),
                   clears=int(abs(z[0]-z[1])>.002)))
    save(name+'-data',rows);save(name+'-pairs',rec)
    b.axhline(0,lw=.6,color=gray)
    b.set(xlabel='Cycle',ylabel='Total change / N',title='Real signals with gains 70/30 at T = 8',
          xticks=[1,3,6,9,12],ylim=(-1.45,1.2));b.legend(loc='lower center',ncol=2,fontsize=8)
    finish(fig,name)
if __name__=='__main__':physical(check())
