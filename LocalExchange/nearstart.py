"""One-step near-pair calibration and independent unrestricted word collision measurements."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import pi,acos,sin,cos,sqrt,log,exp
from scipy.integrate import quad
name='nearstart'
a=1/256;h=acos(1-2*a);N=200000
def sphere(rng,n):
    x=rng.normal(size=(n,3))
    return x/np.linalg.norm(x,axis=1)[:,None]
def close(rng,n):
    x=sphere(rng,n);v=rng.normal(size=(n,3))
    v-=np.sum(x*v,axis=1)[:,None]*x;v/=np.linalg.norm(v,axis=1)[:,None]
    z=1-2*a*rng.random((n,1))
    return x,z*x+np.sqrt(1-z*z)*v
def turn(x,c,s):
    return np.column_stack([x[:,0]*c+x[:,2]*s,x[:,1],x[:,2]*c-x[:,0]*s])
def anglelaw(theta,n):
    # Exact sign cells on the projection plane. Refine at every zero.
    cuts=np.unique(np.round([((theta*t+b*pi)%(2*pi)) for t in range(n) for b in [0,1]],13))
    cuts=np.r_[cuts,cuts[0]+2*pi];mid=(cuts[1:]+cuts[:-1])/2
    w=(np.sin(mid[:,None]-theta*np.arange(n))>0)@(1<<np.arange(n))
    p=np.bincount(w,weights=np.diff(cuts)/(2*pi))
    return p@p
def run():
    rng=np.random.default_rng(8712)
    b=(sin(h)-h*cos(h))/(pi*(1-cos(h)))
    assert abs(b-quad(lambda t:t*sin(t)/(2*pi*a),0,h)[0])<1.e-9
    n=7000;t=(1-2**(-12)/a)/12;crit=t-.005-sqrt(log(100)/(2*n))
    xp,yp=close(rng,n)
    cnt=np.sum((xp[:,2]>0)!=(yp[:,2]>0))
    save(name+'-risk',[dict(pairs=n,neighbor_deg=h*180/pi,minimum=t,threshold=crit,rotation=b,
          power_lower=1-exp(-2*n*max(0,crit-.005-b)**2),hits=cnt,rate=cnt/n)])
    cases=['quarter','irrational','independent','shared','baker']
    rows=[];trials=[];series={}
    radius=sqrt(log(2*len(cases)*17/.01)/(2*N))
    for mode in cases:
        theta=pi/2 if mode=='quarter' else pi/sqrt(2)
        if mode=='baker':
            x=rng.integers(0,1<<20,N);y=rng.integers(0,1<<20,N)
            # Conditional same 4 bits per coordinate. Next unseen bits alone decide continued agreement.
            pairs=rng.random((N,2));partners=(np.floor(16*pairs)+rng.random((N,2)))/16
            def step(z):
                u,v=z.T;b=np.floor(2*u)
                return np.column_stack([2*u-b,(v+b)/2])
            fault=np.any(np.floor(16*step(pairs))!=np.floor(16*step(partners)),axis=1)
            x=x/(1<<20);y=y/(1<<20)
        else:
            u,v=close(rng,N)
            lab=(u[:,2]>0)!=(v[:,2]>0)
            if mode in ('quarter','irrational'):
                u=turn(u,cos(theta),sin(theta));v=turn(v,cos(theta),sin(theta))
            else:
                m=2*rng.integers(2,size=N)-1
                l=m if mode=='shared' else 2*rng.integers(2,size=N)-1
                u=turn(u,m,0);v=turn(v,l,0)
            fault=lab|(np.sum(u*v,axis=1)<1-2*a-1.e-12)
            x=sphere(rng,N);y=sphere(rng,N)
        f=fault.mean()
        expected=b if mode in ('quarter','irrational','shared') else (.5 if mode=='baker' else None)
        if expected is not None:assert abs(f-expected)<radius
        trials.append(dict(model=mode,N=N,faults=sum(fault),fault_rate=f,analytic=expected if expected else 'unfitted',
                           lower=f-radius,upper=f+radius))
        same=np.ones(N,dtype=bool);series[mode]=[]
        for j in range(1,17):
            if mode=='baker':
                same&=((x<.5)==(y<.5))
                x=(2*x)%1;y=(2*y)%1
                target=2.**-j
            else:
                same&=((x[:,2]>0)==(y[:,2]>0))
                if mode in ['quarter','irrational']:
                    target=anglelaw(theta,j)
                    x=turn(x,cos(theta),sin(theta));y=turn(y,cos(theta),sin(theta))
                else:
                    # Always independent commands in the unconditioned word test, even for the faulty calibration.
                    target=2.**-j
                    x=turn(x,2*rng.integers(2,size=N)-1,0);y=turn(y,2*rng.integers(2,size=N)-1,0)
            if mode=='quarter':assert abs(target-2**(-min(j,2)))<1.e-9
            assert abs(same.mean()-target)<radius
            lower=a*max(0,1-j*(f+radius))
            if mode!='shared':assert target+1.e-9>=lower
            elif j==12:assert target<lower
            series[mode].append(target)
            rows.append(dict(model=mode,n=j,N=N,hits=int(sum(same)),frequency=same.mean(),target=target,simultaneous=radius,
                             bound_if_valid=lower,correct_calibration=int(mode!='shared')))
    save(name+'-data',rows);save(name+'-trials',trials)
    fig,(l,r)=figure(name,'A single step with nearby states constrains long records',(11.3,4.3))
    j=np.arange(1,17)
    l.plot(j,100*np.maximum(0,1-2.**(-j)/a)/j,color=blue,lw=2,label='Required for fair independent clicks')
    l.axhline(100*b,ls='--',color=orange,label='A fixed rotation')
    l.scatter([12],[100*t],color=blue,s=40)
    l.set(title='One-step disagreement or separation',xlabel='Length of the proposed record',ylabel='Close pairs (%)',
          xticks=[1,4,8,12,16],ylim=(0,11.7));l.legend(loc='upper left',fontsize=9)
    r.plot(j,series['quarter'],color=green,lw=2,label='Quarter turn')
    r.plot(j,series['irrational'],color=gray,lw=2,label='Irrational turn')
    r.plot(j,2.**(-j),color=blue,lw=2,label='Independent fair records')
    r.plot(j,a*(1-j*b),color=orange,lw=2,ls='--',label='Lower bound for any fixed turn')
    r.set(title='Two unrestricted starts',xlabel='Record length',ylabel='Probability of a full match',yscale='log',xticks=[1,4,8,12,16])
    r.legend(loc='lower left',fontsize=8.5)
    finish(fig,name)
if __name__=='__main__':run()
