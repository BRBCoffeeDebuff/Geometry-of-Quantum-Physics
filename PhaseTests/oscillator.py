"""Fixed-energy oscillator, calibrated distance and failed variants.
Only NumPy required. These are simulations of idealized rules."""
from pathlib import Path
import numpy as np, csv
D=Path(__file__).resolve().parent/"results";D.mkdir(exist_ok=True)
def save(file,rows):
    with (D/file).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
def norm2(x):return np.sum(x*x,axis=-1)
def unit(x):return x/np.sqrt(norm2(x))[...,None]
def ks_uniform(x):
    z=np.sort(x);n=len(x)
    return max(abs(z-np.arange(1,n+1)/n).max(),abs(z-np.arange(n)/n).max())
def gains(theta):
    a=np.array([1.,0,0]);b=np.array([np.cos(theta),np.sin(theta),0])
    return np.array([norm2(a-b),norm2(a+b)])/4
def measure(fractions,g):
    c=np.divide(fractions,g,out=np.full_like(fractions,np.inf),where=g>1e-20)
    return c.argmin(axis=1), c.min(axis=1)
def run(N=1000000,seed=92712):
    rng=np.random.default_rng(seed)
    G=rng.normal(size=(N,2,3));G/=np.sqrt((G*G).sum((1,2)))[:,None,None]
    # The shape of a 3D harmonic oscillator orbit Q cos + P sin
    q,p=G[:,0],G[:,1]
    u=norm2(q)-norm2(p);v=2*(q*p).sum(1);h=u*u+v*v
    print('Orbit H mean, second moment, KS',h.mean(),(h*h).mean(),ks_uniform(h))
    assert ks_uniform(h)<.0025
    # At each angle the orthogonal axes along a+b and a-b change.
    # Compare the two direct costs and the reciprocal-gain costs on the SAME draw.
    angles=[]
    for deg in [5,15,30,45,60,75,90,105,120,135,150,165,175]:
        t=np.deg2rad(deg);a=np.array([1.,0.,0.]);b=np.array([np.cos(t),np.sin(t),0])
        x=norm2(G@(a+b));y=norm2(G@(a-b));equal=x<y
        X=x/norm2(a+b);Y=y/norm2(a-b);U=X/(X+Y)
        gain=gains(t)
        pick,T=measure(np.stack((U,1-U),axis=1),gain)
        assert np.all(equal==(pick==0))
        eps=.9
        weights=1+eps*(2*h-1)
        bias=np.average(equal,weights=weights)
        theory=(1-np.cos(t))/2
        tilt=theory+eps*np.cos(t)*np.sin(t)**2/12
        assert max(abs(equal.mean()-theory),abs(bias-tilt),abs(T.mean()-.5))<.0025
        angles.append(dict(angle_deg=deg,equal=equal.mean(),target=theory,tilted=bias,
            tilted_prediction=tilt,raw_min_squared=np.minimum(x,y).mean(),
            mean_T=T.mean(),mean_sqrt_T=np.sqrt(T).mean(),winner_time_early=equal[T<=.5].mean(),
            winner_time_late=equal[T>.5].mean()))
    save('oscillator.csv',angles)
    # Counterexample to using only a variable-energy mean.
    U=rng.random(N); f=1+.8*(6*U**2-6*U+1)
    bad=[]
    for share in [.1,.25,.5,.75,.9]:
        T=np.minimum(U/share,(1-U)/(1-share))
        bad.append(dict(share=share,P1=np.average(U<share,weights=f),expected=share+.8*share*(1-share)*(1-2*share),
              fixed_E_mean=np.average(T,weights=f),variable_E_mean=np.average(T/f,weights=f)))
        assert abs(bad[-1]['expected']-bad[-1]['P1'])<.002
    save('confounding.csv',bad)
    # Trine aligned with port #1. Naive nearest match, max score, and port effort.
    n=np.array([[1.,0,0],[-.5,np.sqrt(.75),0],[-.5,-np.sqrt(.75),0]])
    g=norm2(n+n[0]);g/=sum(g)
    obs=[dict(rule='nearest_point',P1=1.,target=2/3)]
    score=np.einsum('ni,nij,jk->nk',G[:,:,0],G,n.T,optimize=True)
    obs.append(dict(rule='largest_dot',P1=(score.argmax(1)==0).mean(),target=2/3))
    winner,T=measure((G*G).sum(1),g)
    obs.append(dict(rule='least_effort',P1=(winner==0).mean(),target=2/3))
    assert abs(obs[-2]['P1']-np.sqrt(.75))<.002 and abs(obs[-1]['P1']-2/3)<.002
    save('trine.csv',obs)
    del G,score
    # One vs two vs three real quadratures per output.
    variants=[]
    for k in (1,2,3,4):
        E=norm2(rng.normal(size=(N,2,k))); E/=E.sum(1,keepdims=True)
        for deg in [15,30,45,60,75,90]:
            win,T=measure(E,gains(np.deg2rad(deg)))
            variants.append(dict(k=k,angle_deg=deg,same=(win==0).mean(),
                    mean_T=T.mean(),mean_sqrt_T=np.sqrt(T).mean()))
    save('quadratures.csv',variants)
    # Split one strength into several output channels. Overall strength remains 1.
    refinement=[]
    for g in [[.25,.75],[.25,.375,.375],[.25,.25,.25,.25],[.25]+[.75/7]*7]:
        n=len(g)
        E=norm2(rng.normal(size=(N,n,2)))/2
        winner,t=measure(E,np.array(g));s=t/E.sum(1)
        P=(winner==0).mean()
        d1=ks_uniform(1-(1-s)**(n-1));d2=ks_uniform(1-np.exp(-t))
        assert max(d1,d2,abs(P-.25))<.0025
        refinement.append(dict(n=n,P1=P,mean_fixed=s.mean(),mean_independent=t.mean(),
                    ks_fixed=d1,ks_independent=d2))
    save('refinement.csv',refinement)
    print(angles[4]);print(obs);print(refinement)
if __name__=='__main__':run()
