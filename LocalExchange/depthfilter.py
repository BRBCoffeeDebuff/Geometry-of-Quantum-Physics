"""Spectral action after passive filtering. Angular frequencies in fixed units."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.integrate import quad
from scipy.special import xlogy

def phi(w,y,B):
    g=lambda t:xlogy(t,abs(t))
    return y/np.pi*(g(B-w)-g(B+w)+2*g(w))

def cauchy(w,y,B):
    return y/np.pi*quad(lambda x:B-abs(x),-B,B,weight="cauchy",wvar=w,
        epsrel=1.e-12,epsabs=1.e-12,limit=200)[0]

def transfer(w,y,B):
    scale=y*B if y<0 else 0.
    return np.exp(scale-y*np.minimum(abs(w),B)+1j*phi(w,y,B))

def exact(y,B):
    low=.5 if y==0 else .5*np.exp(2*(min(y*B,0)-y))*np.expm1(-.25*y)/(-.25*y)
    return np.array([low,low*(1+np.exp(-2*y)),1/(1+np.exp(-2*y))])

data=[];steps=[];curves=[]
ys=np.log(2)/2
probes=np.array([.5,1.5,2.5])
for B in [3,4,8]:
    for y in [ys,0.,-ys]:
        p=phi(probes,y,B)
        ref=np.array([cauchy(w,y,B) for w in probes])
        err=max(abs(ref-p))
        assert err<1.e-8
        for n in [4,16,64,256,1024,4096]:
            w=np.array([[1],[2]])+.125*(np.arange(n)+.5)/n
            z=transfer(w,y,B)
            a=(abs(z)**2).mean(axis=1)/2
            assert abs(z).max()<=1+1.e-12
            res=max(abs(np.array([a[0],a.sum(),a[0]/a.sum()])-exact(y,B)))
            steps.append(dict(B=B,y=y,n=n,err=res))
        assert res<1.e-8
        data.append(dict(B=B,y=y,low=a[0],survive=a.sum(),miss=1-a.sum(),
            low_if_pass=a[0]/a.sum(),phase0=p[0],phase1=p[1],phase2=p[2],
            curvature=np.diff(p,n=2)[0],phase_error=err))
    for w in np.linspace(0,5,501):
        h=transfer(w,ys,B)
        curves.append(dict(B=B,w=w,transmission=abs(h)**2,phase=np.angle(h)))
save('depthfilter-data',data);save('depthfilter-steps',steps);save('depthfilter-series',curves)
fig,(a,b)=figure('depthfilter','The same spectral preference can come with different phases',size=(10.1,3.8))
w=np.linspace(0,5,501)
a.plot(w,np.exp(-2*ys*w),color=gray,label='Harmonic continuation',lw=3)
for B,color in [(3,orange),(4,blue),(8,green)]:
    a.plot(w,abs(transfer(w,ys,B))**2,color=color,label=f'Cap at {B}',ls='--')
    x=np.linspace(.5,2.5,101)
    p=phi(x,ys,B)
    b.plot(x,p-np.linspace(p[0],p[-1],len(x)),color=color,label=f'Cap at {B}')
    b.scatter([x[50]],[p[50]-(p[0]+p[-1])/2],s=18,color=color)
a.set(xlabel='Angular frequency',ylabel='Fraction of action transmitted')
b.axhline(0,color=gray,lw=1.5,label='Common delay')
b.set(xlabel='Angular frequency',ylabel='Phase minus straight line (rad)')
a.legend(fontsize=8)
b.legend(fontsize=8,loc='lower right')
finish(fig,'depthfilter')
print(data[0])
