"""Two delayed settings. Unit vectors, angular integration, and exact tail probabilities."""
from common import np,save,figure,finish,blue,orange,green,gray
from math import acos,cos,sin,pi,sqrt
from scipy.integrate import quad
from scipy.stats import binom
name='firstcap'
def radius(p):return acos(1-2*p)
def integral(p,q,h,K,tol):
    a,b=radius(p),radius(q)
    if h==0:return (1-cos(min(a,b/K)))/2
    if h==pi:return max(0,(cos((pi-b)/K)-cos(a))/2)
    def mass(x):
        t=(cos(b)-cos(h)*cos(K*x))/(sin(h)*sin(K*x))
        return sin(x)*acos(min(1,max(-1,t)))/(2*pi)
    points=sorted({x/K for x in [h-b,h+b,b-h,2*pi-h-b] if 0<x<K*a})
    return quad(mass,0,a,points=points,epsabs=tol,epsrel=tol,limit=200)[0]
def main():
    rng=np.random.default_rng(8707);N=400000
    rows=[];theory=[];checks=[];stats=[]
    assert 1.05*radius(.126)+radius(.126)+np.deg2rad(2)<pi/2
    for j,(p,q,K) in enumerate([(.125,.125,1),(.125,.125,1.05),(.125,.125,1.4),(.2,.2,1),(.05,.32,1)]):
        assert K*radius(p)<pi
        # Gaussian normalization samples the ray sphere without using target rates.
        V=rng.normal(size=(N,3));V/=np.linalg.norm(V,axis=1)[:,None]
        yes=V[:,2]>=1-2*p
        polar=np.arccos(V[yes,2])
        X=V[yes,0]/np.sin(polar)*np.sin(K*polar);Z=np.cos(K*polar)
        for angle in range(0,181,3):
            h=angle*pi/180;y=Z*cos(h)+X*sin(h)
            row=dict(p=p,q=q,K=K,deg=angle)
            for tag,h0,Y in [('north',h,y),('south',pi-h,-y)]:
                fine=integral(p,q,h0,K,1.e-12);rough=integral(p,q,h0,K,1.e-7)
                assert abs(rough-fine)<1.e-8
                row[tag]=fine;row[tag+'_refinement']=abs(fine-rough)
                for n in [25000,N]:
                    hits=int(np.count_nonzero(Y[:int(yes[:n].sum())]>=1-2*q))
                    rows.append(dict(case=j,deg=angle,tail=tag,N=n,hits=hits,expected=fine,error=abs(hits/n-fine)))
            if K*radius(p)+radius(q)<pi/2:assert min(row['north'],row['south'])<1.e-12
            theory.append(row)
    for mode in ('fresh','mixture','fixed'):
        X=rng.uniform(-1,1,size=N);Y=np.sqrt(1-X*X)*np.cos(rng.uniform(0,2*pi,size=N))
        if mode=='fresh':z=rng.uniform(-1,1,size=N)
        elif mode=='mixture':z=np.choose(rng.choice(3,N,p=[.125,.75,.125]),[X,Y,-X])
        else:z=Y
        for cut in [.125,.875]:
            v=np.bincount((X>=.75)*2+(z>=1-2*cut),minlength=4)
            for i,r in enumerate(v):
                a,b=divmod(i,2);prod=(.125 if a else .875)*(cut if b else 1-cut)
                expectation=prod
                if mode=='fixed':
                    aa=0 if cut==.125 else .125
                    expectation=[1-.125-cut+aa,cut-aa,.125-aa,aa][i]
                checks.append(dict(mode=mode,cut=cut,label=['BB','BA','AB','AA'][i],N=N,hits=r,expect=expectation,
                                   product=prod,error=abs(r/N-expectation)))
    for r in rows+checks:
        r['radius']=sqrt(np.log(2*(len(rows)+len(checks))/.01)/(2*r['N']))
        assert r['error']<=r['radius']
    for K in [1,1.05,1.4,2,4]:
        lo=0;hi=pi/(2*K)
        for _ in range(60):
            a=(lo+hi)/2;b=pi/2-K*a
            if np.tan(b/2)>K*np.tan(a/2):lo=a
            else:hi=a
        p=(1-cos(a))/2;q=(1-cos(b))/2
        stats.append(dict(K=K,first=p,last=q,supremum=p*q))
    save(name+'-optima',stats)
    save(name+'-risk',[dict(starts=1000,cutoff=5,size=binom.sf(4,1000,.001),nominal=.125**2,
          minimum=.124**2-.001,power_lower=1-2*binom.cdf(4,1000,.124**2-.001),
          slack_deg=88-2.05*np.rad2deg(radius(.126)))])
    save(name+'-data',theory);save(name+'-trials',rows);save(name+'-control',checks)
    fig,(a,b)=figure(name,'Can the same small patch reach both poles?',(10.9,4.3))
    angle=np.linspace(0,2*pi,501);a.plot(np.cos(angle),np.sin(angle),color='#b3c3cb')
    for center,col,start in [(pi/2,blue,'North'),(-pi/2,orange,'South'),(0,green,'')]:
        t=np.linspace(center-radius(.125),center+radius(.125),200)
        a.plot(np.cos(t),np.sin(t),color=col,lw=8,solid_capstyle='butt')
        if start:a.text(0,1.15*np.sin(center),start,ha='center',va='center',color=col)
    a.text(.5,0,'First A\nafter a\n90° turn',va='center',ha='center',color=green)
    a.text(-.42,0,'41.41°\nradius',va='center',ha='center')
    a.plot([.0, .75],[0,np.sqrt(1-.75**2)],color=gray,ls='--')
    a.plot([.0, .75],[0,-np.sqrt(1-.75**2)],color=gray,ls='--')
    a.set_aspect('equal');a.set(xlim=(-1.2,1.2),ylim=(-1.27,1.27),title='One great circle, cuts at ⅛ and ⅞');a.axis('off')
    s=theory[:61];x=[t['deg'] for t in s]
    for f,col,label in [('north',blue,'AA, low cut'),('south',orange,'AB, high cut')]:
        b.plot(x,[100*t[f] for t in s],color=col,label=label,lw=2.5)
    b.axhline(100/64,color=gray,ls='--',label='Fresh, both')
    b.set(xticks=np.arange(0,181,30),xlabel='Turn from the first axis (degrees)',ylabel='All starts (%)',title='One fixed rotation, uniform initial wave')
    b.legend(loc='upper center');finish(fig,name)
if __name__=='__main__':main()
