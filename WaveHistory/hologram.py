"""27U. Phase-stepped boundary readout, input ambiguity, and one-bit retention."""
from itertools import product
from math import sqrt,exp,log,ceil,pi
import numpy as np
from scipy.constants import h,c,k as kb
from scipy.linalg import expm
from scipy.stats import poisson,skellam
from join import save

F,S,G = 40.,40.,12.
ACTIONS = (4.,10.,20.,30.,36.)
ETA,DARK,N=.9,.2,20_000
WAVELENGTH=780.e-9
TEMP=300.
ENERGY=h*c/WAVELENGTH
THETA=np.arange(4)*pi/2


def fields(a,b,v,t,sign,n,eta=1.,dark=0.):
    # Disjoint spatial modes, two polarizations, four frames and two output arrays.
    y,x=np.indices((n,n))
    wave=np.exp(1j*sign*pi*x/2)
    obj=wave[None,:,:,None]*np.array([1.,0.])*sqrt(a)/(2*n)
    ref=np.exp(1j*THETA)[:,None,None,None]*np.array([v,sqrt(max(0.,1-v*v))])*sqrt(b)/(2*n)
    plus,minus=sqrt(t)*obj+sqrt(1-t)*ref,sqrt(1-t)*obj-sqrt(t)*ref
    light=abs(np.stack([plus,minus]))**2
    return eta*light.sum(axis=-1)+dark/(8*n*n),light


def weights(n):
    # Known matched difference for the two possible tilted planes. Even columns are neutral.
    x=np.arange(n)
    q=np.rint(np.sin(THETA)[:,None,None]*np.sin(pi*x/2)).astype(int)
    return np.broadcast_to(np.stack([q,-q]),(2,4,n,n))


def reconstruct(data,reverse=False):
    d=data[0]-data[1]
    ph=np.exp((-1j if reverse else 1j)*THETA)
    return np.einsum("k,kij->ij",ph,d)


def score_law(u,v):
    if min(u,v)<=0:
        return np.sign(u-v)*(1-exp(-abs(u-v))),exp(-abs(u-v))
    return skellam.sf(0,u,v)-skellam.cdf(-1,u,v),skellam.pmf(0,u,v)


def summed_score(u,v,cut):
    x=np.arange(cut+1)
    p,q=poisson.pmf(x,u),poisson.pmf(x,v)
    return p@np.sign(x[:,None]-x[None,:])@q,p@q


def analytic():
    models,checks,spatial=[],[],[]
    for a,t in product(ACTIONS,[.5,.6,.4]):
        b=S-a
        overlap=G/sqrt(a*b)
        u=ETA*((a+b)/2+(t-.5)*(a-b))+DARK/2
        v=ETA*S+DARK-u
        port,tie=score_law(u,v)
        # Each active mask has one quarter of the total expected counts before the fringe term.
        good=ETA*(S+4*sqrt(t*(1-t))*G)/8+DARK/8
        bad=ETA*(S-4*sqrt(t*(1-t))*G)/8+DARK/8
        slope,btie=score_law(good,bad)
        models.append(dict(a=a,b=b,overlap=overlap,t=t,tap=a/F,through=F-a,
            signal_J=a*ENERGY,reference_J=b*ENERGY,through_J=(F-a)*ENERGY,
            optical_J=S*ENERGY,mean_plus=u,mean_minus=v,port_sign=port,
            tie=tie,empty=exp(-u-v),both=(1-exp(-u))*(1-exp(-v)),
            direction_error=(1-slope)/2,direction_tie=btie))
        for label,c1,c2,p in [("port",u,v,port),("direction",good,bad,slope)]:
            for cut in [24,48,96,144]:
                s,j=summed_score(c1,c2,cut)
                delta=abs(s-p)
                if cut>=96:
                    assert delta<1.e-10
                checks.append(dict(a=a,t=t,score=label,cut=cut,exact=p,
                    sum_sign=s,abs_error=delta,tie_mass=j,
                    tail_upper=poisson.sf(cut,c1)+poisson.sf(cut,c2)))
        for n,sign in product([8,16,32],[-1,1]):
            data,pol=fields(a,b,overlap,t,sign,n,ETA,DARK)
            x=np.arange(n)
            fringe=4*sqrt(t*(1-t))*G*np.cos(sign*pi*x/2-THETA[:,None,None])
            diff=ETA*((2*t-1)*(a-b)+fringe)/(4*n*n)
            err=np.max(abs(data[0]-data[1]-diff))
            assert abs(pol.sum()-S)<1.e-10
            assert abs(data[0].sum()-u)<1.e-10
            assert err<1.e-10
            target=ETA*2*sqrt(t*(1-t))*G*np.exp(1j*sign*pi*x/2)/n**2
            ft=reconstruct(data)
            assert np.max(abs(ft-target))<1.e-10
            def peak(y):
                return np.argmax(abs(np.fft.fft(y.sum(axis=0))))%n
            assert peak(ft)==(sign*n//4)%n
            assert peak(reconstruct(data,True))==(-sign*n//4)%n
            w=weights(n)*sign
            assert abs(data[w>0].sum()-good)<1.e-10
            assert abs(data[w<0].sum()-bad)<1.e-10
            base=fields(4.,36.,1.,t,sign,n,ETA,DARK)[0]
            if t==.5:
                assert np.max(abs(data-base))<1.e-10
            spatial.append(dict(a=a,t=t,n=n,sign=sign,intensity_error=err,
                spectrum_peak=peak(ft),reversed_peak=peak(reconstruct(data,True)),
                match_abs_error=np.max(abs(ft-target)),vs_first_L1=abs(data-base).sum(),
                orthogonal_pol=pol[...,1].sum()))
    save("hologram-model",models)
    save("hologram-checks",checks)
    save("hologram-grid",spatial)
    gap=next(r["port_sign"] for r in models if r["a"]==36 and r["t"]==.6)*2
    need=ceil((2*(sqrt(log(100))+sqrt(log(20)))/(gap-.12))**2)
    save("hologram-power",[dict(raw_gap=gap,net=gap-.12,n_per_setting=need,
        planned=N,threshold=.06+2*sqrt(log(100)/N))])


def controls():
    rows=[]
    for rule,a,b,v,t,eta,dark in [("base",4,36,1,.5,ETA,DARK),("exchange",36,4,1,.5,ETA,DARK),
            ("mode_change",20,20,.6,.5,ETA,DARK),("reference_fixed",36,36,1,.5,ETA,DARK),
            ("signal_only",4,0,1,.5,ETA,DARK),("reference_only",0,36,1,.5,ETA,DARK),
            ("no_light",0,0,0,.5,ETA,DARK),("no_match",4,36,0,.5,ETA,DARK),
            ("ideal",4,36,1,.5,1.,0.),("dimmer",4,36,1,.5,.45,DARK),
            ("bright_background",4,36,1,.5,ETA,40.)]:
        n=16
        data,pol=fields(a,b,v,t,1,n,eta,dark)
        w=weights(n)
        s,tie=score_law(data[w>0].sum(),data[w<0].sum())
        rows.append(dict(rule=rule,a=a,b=b,overlap=v,t=t,eta=eta,dark=dark,
            total=data.sum(),empty=exp(-data.sum()),orthogonal_pol=pol[...,1].sum(),
            direction_error=.5*(1-s),tie=tie))
    save("hologram-controls",rows)


def optical_trials():
    rng=np.random.default_rng(272100)
    output=[]
    for a,t in product(ACTIONS,[.5,.6,.4]):
        # Group the full pixel Poisson process by port and score weight. Use both true tilts.
        n=16
        data=np.stack([fields(a,S-a,G/sqrt(a*(S-a)),t,b,n,ETA,DARK)[0] for b in [-1,1]])
        w=weights(n)
        rates=np.array([[[frame[i][w[i]==j].sum() for j in [-1,0,1]] for i in [0,1]]
                        for frame in data])
        bit=rng.integers(0,2,size=N)
        photons=rng.poisson(rates[bit])
        totals=photons.sum(axis=-1)
        z=np.sign(totals[:,0]-totals[:,1])
        m=photons.sum(axis=1)
        decision=np.sign(m[:,2]-m[:,0])
        guess=np.where(decision==0,rng.integers(0,2,size=N),decision>0)
        if a==4 and t==.5:
            label,mark=bit.copy(),guess.copy()
        for count in [N//2,N]:
            q=z[:count]
            cats=[int(np.sum(q==i)) for i in [-1,0,1]]
            assert sum(cats)==count
            output.append(dict(seed=272100,a=a,t=t,n=count,minus=cats[0],ties=cats[1],plus=cats[2],
               mean=q.mean(),se=q.std(ddof=1)/sqrt(count),empty=(totals[:count].sum(axis=1)==0).sum(),
               both=(totals[:count].min(axis=1)>0).sum(),direction_ties=(decision[:count]==0).sum(),
               direction_errors=(guess[:count]!=bit[:count]).sum()))
    save("hologram-trials",output)
    return label,mark

def memory(label,mark):
    rng=np.random.default_rng(272101)
    theory=[]
    bias=score_law(ETA*(S+2*G)/8+DARK/8,ETA*(S-2*G)/8+DARK/8)[0]
    for gap,hold,r in product([4.,8.,12.],[0.,1.,100.],[1.,12.]):
        eq=1/(1+exp(gap))
        reset=eq+(.5-eq)*exp(-r)
        storage=(1-exp(-.002*hold))/2
        answer=(1-bias*(1-2*reset)*(1-2*storage))/2
        # Direct solution of the two master equations.
        prob=(np.array([.5,.5])@expm(np.array([[-eq,eq],[1-eq,eq-1]])*r))[1]
        hold_flip=expm(np.array([[-.001,.001],[.001,-.001]])*hold)[0,1]
        assert abs(prob-reset)<1.e-12 and abs(hold_flip-storage)<1.e-12
        theory.append(dict(gap=gap,hold_s=hold,reset_us=r,reset_prob=reset,
             matrix_reset=prob,matrix_hold=hold_flip,
             flip=storage,reading_error=answer,mean_work_kT=gap*(.5-reset),
             mean_work_J=gap*(.5-reset)*kb*TEMP))
    save("hologram-memory",theory)
    # One long run. Uniformized two-state continuous-time chain at the raised gap.
    state=0
    rows=[]
    flips=rng.poisson(.001,size=N)%2
    resets=rng.poisson(12.,size=N)
    for i in range(N):
        start=state
        written=start^int(mark[i])
        held=written^int(flips[i])
        state=held
        work=8*held
        bath=0
        for draw in rng.random(resets[i]):
            nxt=int(draw<1/(1+exp(8.)))
            bath+=8*(state-nxt)
            state=nxt
        work-=8*state
        assert bath==work
        rows.append([start,written,held,state,int(held!=label[i]),work,bath])
    stats=[]
    for n in [N//2,N]:
        d=np.asarray(rows[:n])
        assert d[1:,0].tolist()==d[:-1,3].tolist()
        stats.append(dict(seed=272101,n=n,held_plus=int(d[:,2].sum()),errors=int(d[:,4].sum()),
            reset_ones=int(d[:,3].sum()),hold_flips=int(flips[:n].sum()),no_refresh=int((resets[:n]==0).sum()),
            mean_work_kT=d[:,5].mean(),positive=(d[:,5]>0).sum(),negative=(d[:,5]<0).sum(),
            neutral=(d[:,5]==0).sum()))
    save("hologram-cycle",stats)


def calibration():
    # Flat reference, variable object, fixed or drifting visibility. Intensities per region.
    rows=[]
    for dx,v in product([0.,.001,.1,2.],[.8,.799]):
        x1,x2=5.,5.+dx
        y1,y2=4*.8**2,4*(1+dx)*v**2
        slope=(y2-y1)/dx if dx else None
        fit=x1-y1/slope if slope else None
        valid=fit is not None and 0<fit<x1 and 0<slope<=fit
        if v==.8 and dx:
            assert abs(fit-4)<1.e-10
        rows.append(dict(signal1=1.,signal2=1+dx,reference=4.,v1=.8,v2=v,S1=x1,S2=x2,
                         product1=y1,product2=y2,fitted_reference=fit,physical_fit=int(valid)))
    save("hologram-flat",rows)


def direct():
    # Unpooled frames as a check on the grouping algorithm.
    rng=np.random.default_rng(272102)
    rows=[]
    for n in [8,16,32]:
        w=weights(n)
        for sign in [-1,1]:
            data=fields(4.,36.,1.,.5,sign,n,ETA,DARK)[0]
            total=np.zeros_like(data)
            bad=tie=count=0
            for batch in range(64):
                trials=rng.poisson(data,size=(64,)+data.shape)
                total+=trials.sum(axis=0)
                z=(trials*w).sum(axis=(1,2,3,4))*sign
                tie+=(z==0).sum()
                bad+=(z<0).sum()
                count+=len(z)
            field=reconstruct(total/count)
            peak=np.argmax(abs(np.fft.fft(field.sum(axis=0))))
            assert peak==(sign*n//4)%n
            rows.append(dict(seed=272102,n=n,sign=sign,launches=count,ties=tie,wrong=bad,
                error_half_ties=(bad+.5*tie)/count,fft_peak=peak,
                mean_counts=total.sum()/count,mean_abs_field=abs(field).sum()))
    save("hologram-direct",rows)


if __name__=="__main__":
    analytic()
    controls()
    calibration()
    memory(*optical_trials())
    direct()
