"""64R. Uniform balance defects and independent field check."""
from common import np,save,figure,finish,blue,orange,green,gray

rng=np.random.default_rng(64018)
delta=np.arccos(1/3)
h=np.array([[1,1],[1,-1]])/np.sqrt(2)
amp=.8


def direct(x,angle,k,order=1):
    z=np.array([1,np.exp(x-1j*angle)])/np.sqrt(1+np.exp(2*x))
    v=h@np.stack([z,0*z])
    v[1,1]*=np.exp(2j*angle)
    def read(u):
        a,b=abs(u)
        s=.5*(a*a+b*b)
        if a*b<1.e-13:
            return s
        return s+amp*a*b*np.cos(order*np.angle(u[1]*u[0].conjugate()))*np.cos(k*np.log(b/a))
    return sum(map(read,h@v))-sum(map(read,v))


index=np.arange(1,1000001)
kgrid=2*np.pi*index/np.log(3)
r=7/9
dgrid=amp*r*abs(np.sin(kgrid*np.log(r)/2))
first=np.flatnonzero(dgrid<.001)[0]
winners=np.flatnonzero(dgrid==np.minimum.accumulate(dgrid))
rows=[]
for i in winners:
    k=kgrid[i]
    # Choose log ratio so the two cosines differ maximally.
    x=(np.remainder(np.pi-.5*k*np.log(r),np.pi)-np.pi/2)/k
    a,b=abs(direct(x,delta,k)),abs(direct(x,2*delta-np.pi,k))
    ceiling=dgrid[i]
    third=abs(direct(0.,np.pi/3,k))
    lower=amp/(1+np.cosh(np.pi/k))
    assert abs(b-ceiling/np.cosh(x)) < 1.e-8 and a<1.e-8
    rows.append(dict(cycles=int(index[i]),k=k,ceiling=ceiling,computed=b,
        half_ratio=third,min_distance=lower,flip=np.exp(-np.pi/k)))
save("tinyripple-data",rows)
k=kgrid[first]
assert abs(direct(0.,np.pi/3,k))>.39
assert abs(rows[[int(t['cycles']) for t in rows].index(int(index[first]))]['computed']
           -dgrid[first]) < 1.e-8
trials=[]
for x in [0,-np.pi/k]:
    for phase in [0,np.pi]:
        p=.5*(1+amp*np.cos(phase)*np.cos(k*x)/np.cosh(x))
        yes=rng.binomial(5000,p)
        trials.append(dict(ratio=np.exp(x),phase=phase,yes=yes,n=5000,p=p,observed=yes/5000))
save('tinyripple-trials',trials)
sigma=.15
odd=1+2*index
ang=np.maximum(abs(np.cos(delta*odd)-1/3),
               abs(np.cos((2*delta-np.pi)*odd)-7/9))*.5*amp
j=np.flatnonzero(ang<.001)[0]
controls=[]
for order in [1,5,17,int(odd[j])]:
    values=[abs(direct(0,a,0,order)) for a in [delta,2*delta-np.pi]]
    controls.append(dict(order=order,one=values[0],two=values[1],
                         gaussian_factor=np.exp(-.5*sigma**2*order**2)))
save('tinyripple-blur',controls)

fig,(a,b)=figure('tinyripple','Nearly perfect optical balance can conceal a large response change')
a.loglog(index[winners],dgrid[winners],'o-',ms=4,color=blue)
a.axhline(.001,ls='--',color=gray)
a.scatter([index[first]],[dgrid[first]],s=48,color=orange,zorder=4)
a.set(xlabel="Cycles per factor of three",ylabel="Worst-case error ceiling")
x=np.linspace(-.008,.008,600)
for phase,col,label in [(0,orange,"Equal signs"),(np.pi,blue,"Opposite signs")]:
    b.plot(np.exp(x),.5*(1+amp*np.cos(phase)*np.cos(k*x)/np.cosh(x)),color=col,label=label)
b.scatter([t['ratio'] for t in trials],[t['observed'] for t in trials],s=29,
          color=green,zorder=5,label="Simulation")
b.set(xlabel="Amplitude ratio",ylabel="Positive probability",ylim=(-.03,1.18))
b.legend(ncols=2,fontsize=8,loc='upper center')
finish(fig,"tinyripple")
