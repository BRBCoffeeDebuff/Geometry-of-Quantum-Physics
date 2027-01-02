"""A time-domain witness and the corresponding signed spectral projection."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
from scipy.optimize import brentq

def pair(d):
    L=(1+d)/2
    # Direct convolution on the two half-lines after integrating at fixed t+s.
    val=quad(lambda x:x**3*np.exp(-x)/(1+(d+L*x)**2),0,np.inf,
             epsabs=1.e-14,epsrel=1.e-13)[0]
    return 2*L*val/(3*np.pi)

def integrand(w,d):
    L=(1+d)/2
    f=2*np.sqrt(L)/(1+1j*w*L)**2
    h=np.exp(-w*(1+1j*d))
    return np.real(h*f*f)/np.pi

def window(a,b,d):
    L=(1+d)/2
    def mass(x):return 2/np.pi*(np.arctan(x)+x/(1+x*x))
    eta=1-(mass(b*L)-mass(a*L))
    score=quad(integrand,a,b,args=(d,),limit=1000,epsabs=1.e-12,epsrel=1.e-12)[0]
    return eta,score

def truncate(d):return np.arctan2(1.,d)/np.pi

rows=[];steps=[];series=[]
for d in (0.,1.,4.,16.,64.):
    _,full=window(0,np.inf,d)
    assert abs(full-pair(d))<1.e-8
    tail=quad(lambda x:1/(np.pi*(1+(x+d)**2)),0,np.inf,epsabs=1.e-13)[0]
    assert abs(tail-truncate(d))<1.e-8
    for a,b in ((.001,12.),(1.,2.125)):
        eta,val=window(a,b,d)
        L=(1+d)/2
        for n in (32,128,512,2048,8192,32768,131072,524288):
            # Log frequency midpoint integration on both real field halves.
            dl=np.log(b/a)/n
            w=a*np.exp((np.arange(n)+.5)*dl)
            m=dl*np.sum(4*L/np.pi*w/(1+(L*w)**2)**2)
            z=dl*np.sum(w*integrand(w,d))
            err=max(abs(m-1+eta),abs(z-val))
            steps.append(dict(D=d,lower=a,upper=b,n=n,score=z,mass=m,error=err))
        assert err<1.e-8
        rows.append(dict(D=d,L=L,lower=a,upper=b,full_time=pair(d),full_freq=full,
                    upper_error=tail,score=val,omitted=eta,margin=abs(val)-eta,
                    bound=max(0,(abs(val)-eta)/(1-eta))))
for d in np.geomspace(.01,100,201):
    eta,val=window(.001,12.,d)
    series.append(dict(D=d,all_lower=pair(d),all_upper=truncate(d),finite=max(0,(abs(val)-eta)/(1-eta))))
root=brentq(lambda d:pair(d)-.01,1,32)
suff=1/np.tan(.01*np.pi)
print('necessary by this test',root,'sufficient',suff)

# Rational lower sum using 10^28 fixed point units. For h=1/2048,
# exp(-h) >= 1-h+h^2/2-h^3/6. Integrate x^3 exactly on each cell.
def certified(d100):
    # D = d100/100 and L = (100+d100)/200
    N=2048
    unit=10**28
    q=unit*(6*N**3-6*N**2+3*N-1)//(6*N**3)
    scale=(200*N)**2
    weight=unit
    total=0
    for j in range(1,20*N+1):
        weight=weight*q//unit
        den=scale+(2*d100*N+(100+d100)*j)**2
        total+=weight*scale*(j**4-(j-1)**4)//den
    # pi < 355/113
    return (total*(100+d100)*113)//(100*3*355*4*N**4)

certificate=[]
for d100 in (100,900,947):
    low=certified(d100)
    assert low>10**26
    certificate.append(dict(delay_hundredths=d100,lower_times_10_to_28=low))
save('waitslice-certified',certificate)
save('waitslice-data',rows);save('waitslice-steps',steps);save('waitslice-series',series)
fig,(a,b)=figure('waitslice','Waiting helps, but a finite delay leaves a measurable error',size=(10.6,4))
t=np.linspace(-5,7,1201)
a.fill_between(t,0,1/(np.pi*(1+(t-1)**2)),where=t<0,color=orange,alpha=.26,label='Part a causal device must omit')
a.plot(t,1/(np.pi*(1+(t-1)**2)),color=blue,label='Target response to an impulse')
a.axvline(0,color=gray,ls=':')
a.set(xlabel='Time relative to impulse, in depth units',ylabel='Response in inverse depth units',ylim=(-.01,.43))
a.legend(fontsize=8,loc='upper right')
for key,lab,col,ls in [('all_upper','Constructed causal error',orange,'-'),
                      ('all_lower','Minimum required by probe',blue,'-'),
                      ('finite','Finite-band lower bound',green,'--')]:
    b.plot([r['D'] for r in series],[r[key] if r[key]>0 else np.nan for r in series],label=lab,color=col,ls=ls)
b.axhline(.01,color=gray,ls=':',lw=1)
b.scatter([root,suff],[.01,.01],color=[blue,orange],s=16)
b.set(xscale='log',yscale='log',xlabel='Allowed delay divided by depth',ylabel='Worst amplitude error',ylim=(.0006,1))
b.legend(loc='lower left',fontsize=8)
finish(fig,'waitslice')
