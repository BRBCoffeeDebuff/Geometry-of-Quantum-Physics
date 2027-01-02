"""Finite-sweep deposit inequality. Real phase-free links and normalized initial center."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import solve_ivp
from scipy.special import roots_legendre
from scipy.optimize import brentq
from fractions import Fraction as F
from math import isqrt
name='turnmeters'
pi=np.pi
def detune(x,p):
    return x/(p+x),(1-x)/(2-x-p)
def split(x,p,T,ratio,n):
    d1,d2=detune(x,p)
    v=np.array([1.,ratio]);norm=np.linalg.norm(v);u,w=v/norm
    a=np.ones(len(x),complex);b=a*0;c=a*0
    y=1/(2-2**(1/3))
    P={k:(np.exp(-.5j*T*k/n*d1),np.exp(-.5j*T*k/n*d2)) for k in (y,1-2*y)}
    for i in range(n):
        t=i/n
        for k in (y,1-2*y,y):
            s=t+.5*k/n
            z=-.2+1.4*s*s*(3-2*s)
            dt=T*k/n
            alpha=np.exp(-.5j*dt*z)
            beta,gamma=P[k]
            a*=alpha;b*=beta;c*=gamma
            h=dt*.4*norm/np.sqrt(2)*np.sin(pi*s)**2
            C=np.cos(h);S=-1j*np.sin(h)
            bright=u*b+w*c
            change=(C-1)*bright+S*a
            a=C*a+S*bright
            b+=u*change;c+=w*change
            a*=alpha;b*=beta;c*=gamma
            t+=k/n
    q=abs(np.array([a,b,c]))**2
    assert max(abs(q.sum(axis=0)-1))<1.e-10
    return q

def ode(x,p,T,ratio):
    d1,d2=detune(x,p)
    def fun(t,q):
        g=.4*np.sin(pi*t)**2/np.sqrt(2)
        H=np.array([[-.2+1.4*t*t*(3-2*t),g,g*ratio],[g,d1,0],[g*ratio,0,d2]])
        return -1j*T*(H@q)
    r=solve_ivp(fun,(0,1),[1+0j,0j,0j],method='DOP853',atol=1.e-13,rtol=1.e-12)
    assert r.success
    return abs(r.y[:,-1])**2

def speed(p,n=2048):
    # Return an upper bound on spectral width per radian divided by pi, using pi>3.14159.
    p=F(str(p));u=F(1)-p
    r=F()
    for i in range(n):
        a=F(i,n);b=F(i+1,n)
        D=p/(a+p)**2+u/(1-b+u)**2
        h=b*(1-a)
        sq=h.numerator*10**20//h.denominator
        r=max(r,2*F(isqrt(sq)+1,10**10)*D)
    return float(r*10**5/F(314159))

def floor(K,m):
    if m<=0 or m>=1:return 0.
    ht=pi/4
    v,w=roots_legendre(36)
    def rates(c):
        L,H=np.clip(np.array([-c,1-c])/K,-ht,ht)
        s=L+(v+1)*(H-L)/2
        g=np.cos(2*s)*w*(H-L)/2
        z=pi*(K*s+c)
        return (g@np.sin(z/2)**2+.5*(1-np.sin(2*H)),g@np.sin(z)**2/4)
    return rates(brentq(lambda b: rates(b)[0]-m,-K*ht,1+K*ht))[1]
def metrics(q):
    c,a,b=q
    return np.array([a.mean(),(a*b).mean(),(a*c).mean(),c.mean()])
def run():
    rows=[];checks=[];trials=[]
    cases=[(.7,T,1.) for T in (1,8,16,32,128)]+[(.3,32,1.),(.7,32,.6),(.7,32,0.)]
    for p,T,r in cases:
        n=24+6*T
        x=(np.arange(600)+.5)/600
        y=np.unique([.00015625,.3,.7,p,.99984375])
        ref=np.stack([ode(w,p,T,r) for w in y],axis=1)
        coarse=split(np.r_[x,y],p,T,r,n)
        fine=split(np.r_[x,y],p,T,r,n*2)
        pop=max(abs(fine[:,600:]-ref).ravel())
        assert pop<1.e-6,pop
        for k,j in enumerate(y):
            for i in range(3):
                checks.append(dict(p=p,T=T,ratio=r,X=j,port=i,ode=ref[i,k],split=fine[i,600+k],
                                   error=abs(fine[i,600+k]-ref[i,k])))
        q=fine[:,:600]
        m,prod,sub,center=metrics(q)
        K=T*speed(p)
        f=floor(K,m)
        assert prod+sub>=f-1.e-7
        if r==0:assert prod==0
        if p==.7 and T==32 and r==1:
            old=q
        if p==.3:assert np.max(abs(q-old[[0,2,1],::-1]))<1.e-10
        other=floor(K,q[2].mean())-(q[2]*q[0]).mean()
        mix=(q[1]+q[0]/2).mean()
        both=floor(K,mix)-(q[0]*(2-q[0])).mean()/4
        both=max(0,f-sub,other,both)
        assert prod>=both-1.e-7
        rows.append(dict(p=p,T=T,ratio=r,sensitivity=K,mean=m,center=center,
                    mixed=prod+sub,lower=f,center_product=sub,port_product=prod,
                    port_lower=max(0,f-sub),best_lower=both,step_product=0.))
        trials.append(dict(p=p,T=T,ratio=r,steps=2*n,ode_max=pop,
                      time_mesh=np.max(abs(metrics(coarse[:,:600])-metrics(q))),
                      share_mesh=np.max(abs(metrics(q[:,1::3])-metrics(q))),
                      reflected_floor=floor(K,1-m)))
    save(name+'-data',rows);save(name+'-trials',trials);save(name+'-ode',checks)
    fig,(a,b)=figure(name,'One mean and two products expose incomplete transfer',(10.85,3.95))
    d=rows[:5];xx=np.arange(len(d))
    for lab,col,bt,txt in [('port_product',blue,np.zeros(len(d)),'Both ports'),('center_product',orange,
                    np.array([v['port_product'] for v in d]),'Port one and center')]:
        a.bar(xx,[v[lab] for v in d],bottom=bt,color=col,label=txt,width=.62)
    a.scatter(xx,[v['lower'] for v in d],marker='_',color=green,s=500,lw=3,zorder=5,label='Required sum')
    a.set(xticks=xx,xticklabels=[r['T'] for r in d],xlabel='Sweep duration',ylabel='Mean product',title='Where the missing share went',ylim=(0,.317))
    a.legend(fontsize=8,loc='upper center',ncol=2)
    for j,col in [(0,gray),(1,blue),(2,orange)]:
        b.plot(x,old[j],color=col,label=['Center','Port one','Port two'][j])
    b.set(title='At duration 32, many runs share',xlabel='Initial share X',ylabel='Normalized deposit or remainder',ylim=(-.03,1.15))
    b.legend(fontsize=8,loc='upper center',ncol=3)
    finish(fig,name)
if __name__=='__main__':run()
