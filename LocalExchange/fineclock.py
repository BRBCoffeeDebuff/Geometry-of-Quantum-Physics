"""Integer phase harmonics, sparse calibration and a finite-sample mixture lower bound."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
name='fineclock'
def wrap(x):return (x+.5)%1-.5
def find(shifts,Q):
    # Try each positive order directly, by distance to zero of all relative shifts.
    for k in range(1,Q**(len(shifts)-1)+1):
        z=wrap(k*(shifts-shifts[0]))
        if np.max(abs(z))<1/Q:return k,z
    raise AssertionError("recurrence failed")
def firstmoment(freq,k):
    # Fourier coefficient of original shift Z in turns, after a digit restriction.
    n=64**k
    if freq==0:return 1.
    h=freq/(5*n)
    return np.sinc(h/64)*np.cos(63*np.pi*h/64)*np.sin(np.pi*h*n)/(n*np.sin(np.pi*h))
def run():
    rng=np.random.default_rng(8619)
    irrational=np.array([-.10,np.sqrt(2)/50,np.pi/40,-np.sqrt(3)/32])
    data=[];samples=[];trials=[];bins=[]
    for l in [2,3,4]:
        for Q in [12,42,80]:
            shift=irrational[:l]
            k,z=find(shift,Q)
            for h in [.05,0.]:
                d=abs(z)
                v=np.mean(np.maximum(0,d-h/2))
                if h and Q>40:assert v<1.e-10
                if h==0.:assert v>0
                data.append(dict(shifts=l,Q=Q,order=k,loss=h,max_dist=max(d),double=v))
    save(name+'-data',data)
    for j in [0,1,2,3]:
        for f in [1,2,3,4]:
            val=firstmoment(f,j)
            n=64**j
            # Mean cosine by explicit sum over accepted subintervals.
            a=np.arange(n)/n
            def sine(y):return np.sin(2*np.pi*f*(y-.5)/5)
            direct=32*5/(2*np.pi*f)*np.sum(sine(a+1/(64*n))-sine(a)+sine(a+1/n)-sine(a+63/(64*n)))
            assert abs(val-direct)<1.e-9
            bins.append(dict(block=j+1,harmonic=5*n,frequency=f,reference=np.sinc(f/5),
                        coefficient=val,absolute_error=abs(val-np.sinc(f/5)),exact_digit_test=1.,null_digit_test=1/32))
    save(name+'-moments',bins)
    N=150000
    for j in [0,1,2]:
        n=64**j;m=5*n
        # Direct draws from the continuous comb of allowed subintervals.
        y=(rng.integers(n,size=N)+(rng.choice([0,63],N)+rng.random(N))/64)/n
        z=(y-.5)/5
        assert np.all(abs(wrap(m*(z+.1)))<=1/64+1.e-9)
        for model,a,b,c in [('ideal',.475,.475,0.),('unequal',.665,.285,0.),
             ('pair_dark',.4753018500625,.4753018500625,.0005462101245249),('perfect',.5,.5,1/128)]:
            u=rng.random(N)
            A=abs(wrap(m*u))<a/2
            B=abs(wrap(m*(u+z+.1)-.5))<b/2
            if model=='pair_dark':
                B=np.where(rng.random(N)<c/(a*b),rng.random(N)<b,B)
            counts=np.bincount(A.astype(int)+2*B,minlength=4)
            target=np.array([1-a-b+c,a-c,b-c,c])
            err=np.max(abs(counts/N-target))
            assert err<np.sqrt(np.log(96/.01)/(2*N))
            if c==0:assert counts[3]==0
            samples.append(dict(block=j+1,order=m,model=model,N=N,neither=counts[0],Aonly=counts[1],
                              Bonly=counts[2],both=counts[3],target_double=c,error=err))
    save(name+'-gates',samples)
    for n in [1,2,3,6,10]:
        for width in [1,10,100,10000,1000000]:
            p=32.**(-n)
            # TV by likelihood crossing of binomial vs one shifted trial.
            s=int(np.floor(width*p))
            tv=binom.cdf(s,width,p)-binom.cdf(s-1,width-1,p)
            lim=np.sqrt((1/p-1)/(4*width))
            assert tv<=lim+1.e-10
            if width<=100:
                r=np.arange(width+1)
                L=r/(width*p)
                P=binom.pmf(r,width,p)
                assert abs(.5*(P@abs(L-1))-tv)<1.e-9
                assert abs(P@((L-1)**2)/(4*lim**2)-1)<1.e-9
            trials.append(dict(trials=n,blocks=width,total_variation=tv,upper=min(1.,lim),single_known=p))
    save(name+'-trials',trials)
    fig,(l,r)=figure(name,'What a finite phase calibration can miss',(10.4,4.1))
    z=np.linspace(-.1,.1,4001)
    for j,col in [(1,orange),(2,blue)]:
        y=5*(z+.1)
        f=(np.floor(y*64**j)+np.clip((y*64**j)%1*32,0,.5)+np.clip(((y*64**j)%1-63/64)*32,0,.5))/64**j
        l.plot(z,1.e3*(f-y),color=col,label=f'Block {j+1}')
    l.set(title='Cumulative probability error',xlabel='Measured shift (turns)',ylabel='Error in parts per thousand')
    l.legend(fontsize=9,loc='upper center',ncol=2)
    for n,c in [(1,green),(2,orange),(3,blue)]:
        w=np.unique(np.geomspace(1,1.e7,300).astype(int));p=32.**(-n);s=(w*p).astype(int)
        tv=binom.cdf(s,w,p)-binom.cdf(s-1,w-1,p)
        r.semilogx(w,tv,label=f'{n} sample'+('s' if n>1 else ''),color=c)
    r.set(title='If the hidden block is unknown',xlabel='Possible block positions',ylabel='Total variation of mixture',ylim=(-.04,1.06))
    r.legend(fontsize=9)
    finish(fig,name)
if __name__=='__main__':run()
