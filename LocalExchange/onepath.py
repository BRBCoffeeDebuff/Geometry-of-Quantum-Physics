"""Forward splitting of two rectangular spectra. No random outcomes."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import comb
from scipy.stats import binom

def spectra(tag,n):
    t=((np.arange(n)+.5)/n-.5)*.08
    base=np.pi/3*np.exp(t)
    other={'apart':2*base,'close':1.14*base,'alias':base+2*np.pi}[tag]
    w=np.array([base,other])
    jac=w.copy()
    if tag=='alias':jac[1]=base
    dw=jac*(.08/n)
    return w,dw

def grouped(tag,n,d,tau=1):
    w,dw=spectra(tag,n)
    log=dw/w
    p=np.cos(tau*w/2)**2
    k=np.arange(d+1)[:,None,None]
    h=binom.pmf(k,d,p)
    E=(h*dw).sum(axis=2)
    A=(h*log).sum(axis=2)
    B=((np.sqrt(h)*log).sum(axis=(1,2))**2).sum()
    overlap=np.sqrt(E[:,0]*E[:,1]).sum()/np.sqrt(dw.sum(axis=1).prod())
    return dict(case=tag,n=n,depth=d,tau=tau,energy=E.sum()/dw.sum(),
                action=A.sum()/log.sum(),other=B/log.sum()**2,overlap=overlap)

def direct(tag,n,d,tau=1):
    w,dw=spectra(tag,n)
    log=dw/w
    x=np.ones_like(w,dtype=complex)[None]
    for _ in range(d):
        arm=x/np.sqrt(2)
        delayed=arm*np.exp(-1j*tau*w)
        x=np.concatenate((arm+delayed,arm-delayed))/np.sqrt(2)
    E=(abs(x)**2*dw).sum(axis=2)
    A=(abs(x)**2*log).sum()/log.sum()
    B=((abs(x)*log).sum(axis=(1,2))**2).sum()/log.sum()**2
    ov=np.sqrt(E[:,0]*E[:,1]).sum()/np.sqrt(dw.sum(axis=1).prod())
    return np.array([E.sum()/dw.sum(),A,B,ov])

checks=[];steps=[];data=[]
for tag in ['apart','close','alias']:
    for tau in ([1,.25] if tag=='alias' else [1]):
        for d in (1,2,4,8):
            z=grouped(tag,128,d,tau)
            ref=[z[k] for k in ('energy','action','other','overlap')]
            err=np.max(abs(np.array(ref)-direct(tag,128,d,tau)))
            assert err<1.e-9
            checks.append(dict(**z,direct_error=err))
        prev=None
        for n in (8,32,128,512,2048,8192):
            z=grouped(tag,n,48,tau)
            v=np.array([z['overlap'],z['other']])
            ch=np.max(abs(v-prev)) if prev is not None else 0.
            steps.append(dict(**z,change=ch))
            prev=v
        assert ch<1.e-7,ch
        for d in list(range(0,13))+list(range(14,65,2)):
            z=grouped(tag,1024,d,tau)
            assert abs(z['energy']-1)+abs(z['action']-1)<1.e-9
            if tag=='alias' and tau==1:assert abs(z['overlap']-1)<1.e-9
            data.append(z)
save('onepath-direct',checks);save('onepath-steps',steps);save('onepath-data',data)
fig,(a,b)=figure('onepath','Let each output feed another copy of the same delay',size=(10.,3.9))
for tag,delay,label,color in [('apart',1,'Separated',blue),('close',1,'Close',orange),
        ('alias',1,'Aliased',gray),('alias',.25,'Aliased, shorter delay',green)]:
    z=[r for r in data if r['case']==tag and r['tau']==delay]
    a.plot([r['depth'] for r in z],[r['overlap'] for r in z],color=color,label=label)
    if tag=='apart':
        for key,name,col,ls in [('action','Action',blue,'-'),('other','Squared integral of magnitude',orange,'--')]:
            b.plot([r['depth'] for r in z],[r[key] for r in z],label=name,color=col,ls=ls)
        print(z[1],z[8],z[-1])
a.set(xlabel='Number of delays along each route',ylabel='Overlap of output energy patterns',ylim=(-.04,1.08))
a.legend(loc='center right',fontsize=8)
b.set(xlabel='Number of delays along each route',ylabel='Sum divided by incident cost',ylim=(.41,1.07))
b.legend(fontsize=8,loc='center right')
finish(fig,'onepath')
