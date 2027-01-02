"""Predictions from near equality in the direct-link clock test."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.integrate import solve_ivp
name='earlytrace'
pi=np.pi
def ideal(s,d):
    return d*np.sin(s)+(1-d*d)*np.sin(s/2)**2
def limit(t,d,h,eps):
    m=1-np.cos(t); b=np.sin(t)-d*m
    R=m*(1+d*d)/2; a=1-R
    c=np.sin(t)*(a*t**3/12+b*b*t/6)
    l=(1-np.cos(h))/m
    k=((np.sin(h)-l*np.sin(t))**2*2*d/b+
       ((abs(h)**3+l*t**3)/6)**2*2*R/c)
    return l*eps+np.sqrt(k*eps)
def triangle(d):
    k=np.sqrt(.5*(1-d*d))
    return 1j*np.array([[0,-k,-d],[k,0,-k],[d,k,0.]])
def run():
    rows=[];checks=[]
    rng=np.random.default_rng(8608)
    for t,d in [(pi/2,.35),(1.314,.287),(1.0,1.),(1.2,0.)]:
        for n in [3,9]:
            H=np.zeros((n,n),complex);H[:3,:3]=triangle(d)
            H[3:,3:]=np.diag(np.linspace(-.95,.95,n-3))
            Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
            Z=Z+Z.conj().T;Z[2,0]=Z[0,2]=0
            Z/=np.linalg.norm(Z,2)
            for label,e in [('exact',0.),('bias',.001),('bias',.07),('bias',.3),
                            ('phase',.05),('phase',.3),('rate',.003),('rate',.1)]:
                k=H.copy()
                if label=='bias':k+=Z*e
                if label=='phase':
                    k[2,0]*=np.exp(1j*e);k[0,2]=k[2,0].conj()
                if label=='rate':k*=1-e
                k/=max(1.,np.linalg.norm(k,2))
                assert abs(k[2,0])<=d+1.e-12
                x,U=np.linalg.eigh(k)
                amp=lambda s:U[2]@(np.exp(-1j*x*s)*U[0].conj())
                q=amp(t)
                eps=ideal(t,d)-abs(q)
                assert eps>=-1.e-10
                eps=max(0.,eps)
                times=np.linspace(-2*t,2*t,161)
                err=abs(np.array([amp(s) for s in times])*np.exp(-1j*np.angle(q))-ideal(times,d))
                cert=limit(t,d,times,eps)
                assert max(err-cert)<1.e-8
                if not e:assert max(err)<1.e-8
                back=abs(expm(-1j*t*k)[0,2])**2
                v=np.eye(n,dtype=complex)[0]
                z=solve_ivp(lambda s,u:-1j*k@u,(0,-t),v,method='DOP853',rtol=1.e-12,atol=1.e-14)
                assert z.success and abs(z.y[2,-1]-amp(-t))<1.e-8
                assert abs(abs(amp(-t))**2-back)<1.e-8
                rows.append(dict(time=t,cap=d,n=n,test=label,perturb=e,forward=abs(q)**2,
                   shortfall=eps,back=back,back_bound=min(1,(abs(ideal(-t,d))+limit(t,d,-t,eps))**2),
                   largest_error=max(err),largest_excess=max(err-cert),ode_error=abs(z.y[2,-1]-amp(-t))))
    save(name+'-data',rows)
    t,d=pi/2,.35
    for n in [10,100,1000,10000]:
        h=2*pi*n
        H=triangle(d)*(1-3/(4*n))
        long=abs(expm(-1j*h*H)[2,0])**2
        eps=ideal(t,d)-abs(expm(-1j*t*H)[2,0])
        assert abs(long-ideal(t,d)**2)<1.e-8
        checks.append(dict(cycles=n,shortfall=eps,late_time=h,prediction=ideal(h,d)**2,
                           actual=long,amplitude_allowance=limit(t,d,h,eps)))
    save(name+'-trials',checks)
    fig,(a,b)=figure(name,'One nearly optimal arrival constrains a whole time interval',(10.5,4))
    h=np.linspace(-pi,pi,501);amp=abs(ideal(h,d))
    w=limit(t,d,h,ideal(t,d)-np.sqrt(.62))
    a.fill_between(h/pi,np.maximum(0,amp-w)**2,np.minimum(1,amp+w)**2,color=blue,alpha=.2,label='At least 62% forward')
    a.plot(h/pi,amp**2,color=blue,label='Exact optimum')
    a.scatter([-.5,.5],ideal(np.array([-t,t]),d)**2,color=orange,zorder=5)
    a.set(xlabel='Signed time × half bandwidth / π',ylabel='Arrival fraction',title='Negative time means swapping ports',ylim=(-.03,1.29))
    a.legend(loc='upper center',fontsize=8,ncol=2)
    best=ideal(t,d)**2
    f=best-np.geomspace(1.e-9,best-.59,250)
    y=(abs(ideal(-t,d))+limit(t,d,-t,ideal(t,d)-np.sqrt(f)))**2
    b.plot(f,y,color=blue,label='Near-equality bound')
    b.plot(f,2*.390161-f,color=gray,ls='--',label='Average bound')
    b.scatter([best],[ideal(-t,d)**2],color=orange,zorder=6,label='At equality')
    b.set(xlabel='Forward lower limit',ylabel='Reverse upper limit',title='Which bound is more informative?')
    b.legend(fontsize=8)
    finish(fig,name)
if __name__=='__main__':run()
