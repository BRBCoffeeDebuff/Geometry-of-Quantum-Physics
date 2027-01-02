"""Matched shift-optimized waveforms. Compare timing and invariant decisions."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.optimize import brentq,minimize_scalar
from scipy.integrate import quad
from scipy.signal import fftconvolve
pi=np.pi
def sinc(t):return np.sinc(t/pi)
def closest(r):
    # The high-band reversal. Find stationary point in the first hump.
    v=brentq(lambda x:.5*r/np.tan(.5*r*x)+.5/np.tan(x/2)-1/x,.01,pi/r)
    M=sinc(v/2)*np.sin(.5*r*v)
    return v,M,2*np.arccos(M)
def blocks(r,alpha):
    centers=(np.arange(4)+.5)/4
    return np.r_[centers,r+centers],np.array([np.ones(8),np.repeat([1,-1],4),
              np.tile([1,np.exp(1j*alpha),np.exp(1j*alpha),1],2)])
def waves(r,alpha,t):
    u,p=blocks(r,alpha)
    return (p@np.exp(1j*u[:,None]*t))*sinc(t/8)/8
def imax(r,alpha):
    t=np.linspace(-9,9,9001)
    vals=abs(waves(r,alpha,t))
    out=[]
    for i in [1,2]:
        j=vals[i].argmax()
        z=minimize_scalar(lambda x:-abs(waves(r,alpha,np.array([x]))[i,0]),
                          method='bounded',bounds=(t[j]-.003,t[j]+.003))
        out.append(-z.fun)
    return out
def tv(r,alpha,index):
    # Convolve two piecewise-constant cross spectra using triangular basis functions.
    c,A=blocks(r,alpha)
    centers=(c[:,None]+c).ravel()
    ph=np.outer(A[index],A[index]).ravel()
    knots=np.unique(np.r_[centers-.25,centers,centers+.25])
    def cost(x):
        v=np.maximum(0,.25-abs(x-centers))/4
        z=ph@v
        # On any constant-phase slice the value is exactly zero.
        if np.ptp(ph[v>0].real)==0 and np.ptp(ph[v>0].imag)==0:return 0.
        return np.sqrt(max(0.,(sum(v)-abs(z))*(sum(v)+abs(z))))
    return sum(quad(cost,a,b,epsabs=5.e-12)[0] for a,b in zip(knots,knots[1:])
               if min(abs((a+b)/2-centers))<.25)
def lattice(r,alpha,m):
    _,A=blocks(r,alpha)
    a=np.zeros((3,round(m*r)+m),complex)
    a[:,:m]=np.repeat(A[:,:4],m//4,axis=1)
    a[:,-m:]=np.repeat(A[:,4:],m//4,axis=1)
    p=np.convolve(a[0].real,a[0].real)/(2*m)**2
    return [np.sqrt(np.maximum(p*p-abs(fftconvolve(s,s)/(2*m)**2)**2,0)).sum() for s in a[1:]]
def counts(r,alpha,span,dt,shift):
    t=np.arange(-span,span,dt)+dt/2
    power=abs(waves(r,alpha,t))**2*dt/pi
    return abs(power@np.exp(.25j*(t+shift)))**2,1-power.sum(axis=1)
names=['reference','whole','inside']
table=[]
refine=[]
profiles=[]
for r in [2.,2.5,3.]:
    v,M,alpha=closest(r)
    peak=imax(r,alpha)
    assert 0<alpha<pi/2 and max(abs(np.asarray(peak)-M))<1.e-8
    expected=[.75**2,.75**2,(M*M-.25)**2]
    full=[0.,tv(r,alpha,1),tv(r,alpha,2)]
    assert full[1]==0. and (expected[0]-expected[2])/2<=full[2]<np.sqrt(1-M**4)
    for j,s in enumerate(names):
        table.append(dict(r=r,case=s,alpha=alpha if j==2 else 0.,delay=v if j==1 else 0.,
                         match=M if j else 1.,numerical=peak[j-1] if j else 1.,
                         score=expected[j],TV=full[j],optimal=.5+.5*full[j],
                         bound=np.sqrt(1-M**4) if j else 0.,
                         aligned_overlap=abs(waves(r,alpha,np.array([0.]))[j,0])))
    for m in (16,64,256,1024,4096):
        L=2*m
        val,loss=counts(r,alpha,L,.25,0.)
        other,_=counts(r,alpha,L,.125,11.2)
        a,b=lattice(r,alpha,m)
        refine.append(dict(r=r,tones=m,span=L,missing=max(loss),timing_error=max(abs(val-expected)),
                           shift_step=max(abs(val-other)),whole=a,inside=b,tv_error=abs(b-full[2])))
    assert max(a,abs(b-full[2]),max(loss),max(abs(val-expected)),max(abs(val-other)))<1.e-3
    if r==2:
        t=np.linspace(-4,4,801)
        _,a,b=abs(waves(r,alpha,t))
        profiles=[dict(shift=x,whole=y,inside=z) for x,y,z in zip(t,a,b)]
save('closest-data',table)
save('closest-steps',refine)
save('closest-series',profiles)
fig,(A,B)=figure("closest","The same shortest distance gives two different answers",size=(10.2,3.8))
for name,col,style,label in [('whole',blue,'-','Reverse one band'),('inside',orange,'--','Turn both centers')]:
    A.plot(t,[x[name] for x in profiles],color=col,ls=style,label=label)
A.axhline(table[1]['match'],color=gray,ls=':',lw=1)
A.set(xlabel='Relative time shift in inverse band widths',ylabel='Waveform overlap magnitude',ylim=(0,1.05))
A.legend(loc='lower center',bbox_to_anchor=(.5,1.),fontsize=8,ncol=2)
rates=[z['optimal'] for z in table[1:3]]
B.scatter([0,1],rates,s=80,color=[blue,orange],zorder=5)
B.set_xlim(-.5,1.5)
for i,val in enumerate(rates):B.text(i,val+.012,f'{val:.2%}',ha='center')
B.axhline(.5,color=gray,ls='--')
B.set(xticks=[0,1],xticklabels=['Reverse one band','Turn both centers'],ylim=(.45,.85),
      ylabel='Best decision with two pulses')
finish(fig,'closest')
print(table[1:3])
