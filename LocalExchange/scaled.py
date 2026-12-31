"""Relative bin probabilities versus observer independent wave totals."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.special import expit
def grid(a,b,frame,n):
    x=(np.arange(n)+.5)/n
    omega=a*(np.array([[1],[2]])+.125*x)
    intensity=omega/a
    dw=.125*a/n
    action=intensity/omega
    factor=np.exp(-b*omega/(a if frame else 1))
    weights=(action*factor).sum(axis=1)
    energy=intensity.sum(axis=1)
    return dict(a=a,b=b,rest=int(frame),energy=energy.sum()*dw,action=action.sum()*dw,
                low_energy=energy[0]/energy.sum(),low=weights[0]/weights.sum(),
                tilted_total=weights.sum()*dw)
def exact(a,b,rest):
    k=b if rest else a*b
    return .25 if k==0 else (np.exp(-k)+np.exp(-2*k))*(-np.expm1(-.125*k))/k
data=[];steps=[]
for a in (.5,1.,2.,3.):
    for b in (0.,np.log(2),-np.log(2),12.):
        for rest in (False,True):
            for n in (4,16,64,256,1024,4096,16384):
                r=grid(a,b,rest,n)
                z=exact(a,b,rest)
                err=abs(r['tilted_total']/z-1)
                steps.append(dict(a=a,b=b,rest=int(rest),n=n,relative_error=err))
            assert max(abs(r['low']-expit(b if rest else a*b)),abs(r['action']-.25),
                       abs(r['energy']-a*.390625),abs(r['low_energy']-.34),err)<1.e-8
            data.append(r)
save("scaled-data",data)
save("scaled-steps",steps)
x=np.linspace(-9,9,451)
curve=[dict(b=b,baseline=expit(b),changed=expit(2*b),difference=expit(2*b)-expit(b)) for b in x]
save('scaled-series',curve)
fig,(A,B)=figure('scaled','Changing the frequency scale tests one assumption at a time',size=(10.7,3.85))
a=np.linspace(.4,3,161)
A.plot(a,expit(a*np.log(2)),color=orange,label='Fixed meter, tilted law')
A.axhline(2/3,color=green,ls=':',lw=2,label='Change coordinates with meter')
A.axhline(.5,color=blue,label='Action weights')
A.axhline(.34,color=gray,ls='--',label='Energy weights')
A.set(xlabel='Frequency multiplier',ylabel='Lower-band probability',ylim=(.15,1.))
A.legend(fontsize=8,ncol=2,loc='lower center')
B.axhline(0,color=gray,ls=':')
B.plot(x,expit(2*x)-expit(x),color=blue)
B.scatter([np.log(2)],[.8-2/3],color=orange)
B.set(xlabel='Bias × original band separation',ylabel='Change after doubling frequencies')
finish(fig,'scaled')
print(data[10:12],max(v["relative_error"] for v in steps if v["n"]==16384))
