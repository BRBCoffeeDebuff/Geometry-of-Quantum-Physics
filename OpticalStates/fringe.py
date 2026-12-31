"""38V. Optical phase stepping after a rotor exchange with coherent illumination."""
from math import pi,sqrt,exp,ceil,log
import numpy as np
from scipy.linalg import expm
from scipy.stats import poisson
from debit import sector,pair,angles
from common import save

R=4
K=9
cap=50
means=[.5,1.,2.,4.,6.,8.,10.]


def response(nmax,L):
    # Include the switched light and rotor. Known free phase is calibrated away.
    b=np.zeros(nmax+1,complex)
    for n in range(1,nmax+1):
        _,u=sector(n,K**-4,pi/(2*np.sqrt(K)),angles(K*K),L=L,refine=True)
        b[n]=u[L+1]
    return b


def fields(b,x):
    k=np.arange(len(b))
    p=poisson.pmf(k,x)
    w=p[:-1]*np.sqrt(k[:-1]/(k[:-1]+1))
    F=w@((b[:-1].conj())*b[1:])
    return dict(hit=p@abs(b)**2,light=(p*(k-1))@abs(b)**2,real=F.real,imag=F.imag,
                magnitude=abs(F),angle=np.angle(F)),F


def mixers(C):
    # Real rotation of both optical modes separately in each total-number sector.
    out=[]
    for r in range(C+1):
        k=np.arange(r)
        h=np.diag(np.sqrt((k+1)*(r-k)),-1)
        out.append(expm(pi*(h-h.T)/4))
    return out


def camera(b,x,U):
    # Explicit post-interaction amplitudes, no division by the probability of a hit.
    m=np.arange(len(U))
    q=np.sqrt(poisson.pmf(m+1,x))*b[1:len(U)+1]
    ref=np.sqrt(poisson.pmf(m,R))
    result=[]
    for j in range(4):
        z=ref*np.exp(.5j*pi*j*m)
        p=delta=square=0.
        for r,A in enumerate(U):
            weights=abs(A@(q[:r+1]*z[r::-1]))**2
            score=(2*m[:r+1]-r)/(2*sqrt(x*R))
            p+=weights.sum()
            delta+=weights@score
            square+=weights@(score**2)
        result.append(dict(mean=x,total_cut=len(U)-1,phase_quarters=j,success_in_cut=p,
                           score=delta,second=square,variance=square-delta**2))
    return result


def sufficient(W):
    # Four paired estimates from eight independent batches. Bernstein + union bound.
    bias=.002
    tail=max((x+R)*poisson.sf(cap-1,x+R)/(2*sqrt(x*R)) for x in [1.,6.])
    # |dW| <= 2 e + e^2. Reserve margin 1% of the half separation.
    tol=(sqrt(1+.99*abs(W)/2)-1)/sqrt(2)-bias-tail
    assert tol>0
    result=[]
    for x in [1.,6.]:
        B=cap/(2*sqrt(R*x))
        v=1+1/(4*R)+1/(2*x)
        N=ceil(log(800)*(v+2*B*tol/3)/tol**2)
        result.append(dict(mean=x,area=W,threshold=W/2,overflow_bias=tail,
                      calibration_bias=bias,sampling_tol=tol,score_bound=B,
                      variance_bound=v,launches_per_phase=N,
                      risk_per_component=2*exp(-N*tol**2/(v+2*B*tol/3))))
    save("fringe-test",result)


def run():
    b=response(65,32)
    u=response(65,8)
    approx=np.array([pair(n,9) for n in range(66)])
    save('fringe-response',[dict(n=n,hit=abs(a)**2,real=a.real,imag=a.imag,
                           cutoff_change=abs(a-u[n]),pair_probability=abs(approx[n])**2)
                           for n,a in enumerate(b)])
    grid,rows,ctrl=[],[],[]
    sets=[("rotor",b),("projected",approx),("same_hits",abs(b)),("late",b*np.exp(.71j*np.arange(66))),
          ("bare",np.r_[0.,np.ones(65)])]
    for name,c in sets:
        for x in means:
            f,z=fields(c,x)
            rows.append(dict(model=name,mean=x,**f))
        _,a=fields(c,1.)
        _,d=fields(c,6.)
        ctrl.append(dict(profile=name,angle_gap=np.angle(a*d.conjugate()),area=(a*d.conjugate()).imag))
    W=ctrl[0]['area']
    assert abs(ctrl[3]['area']-W)<1e-12 and ctrl[2]['area']==0
    # A real response with a brightness-dependent delay can fake the area.
    a=fields(abs(b),1.)[1]
    d=fields(abs(b),6.)[1]
    shift=np.arcsin(W/(a*d).real)
    fake=fields(abs(b)*np.exp(1j*shift*np.arange(66)),1.)[1]
    ctrl.append(dict(profile="drift",angle_gap=shift,area=(fake*d.conjugate()).imag))
    save("fringe-data",rows)
    save("fringe-controls",ctrl)
    sufficient(W)
    U=mixers(60)
    scan=[]
    for x in means:
        target,F=fields(b,x)
        for cut in [8,16,26,40,52,65]:
            h,A=fields(b[:cut+1],x)
            grid.append(dict(mean=x,quantity="input",cut=cut,hit_error=abs(h['hit']-target['hit']),
                             field_error=abs(A-F)))
        h,A=fields(u,x)
        grid.append(dict(mean=x,quantity="rotor",cut=8,hit_error=abs(h['hit']-target['hit']),
                         field_error=abs(A-F)))
        assert abs(A-F)<1e-9
        for cut in [10,20,35,cap,60]:
            t=camera(b,x,U[:cut+1])
            A=(t[0]['score']-t[2]['score']+1j*(t[1]['score']-t[3]['score']))/2
            grid.append(dict(mean=x,quantity="camera",cut=cut,
                       hit_error=abs(t[0]['success_in_cut']-target['hit']),field_error=abs(A-F)))
            if cut==cap:
                scan.extend(t)
                assert abs(A-F)<1e-9
    save("fringe-grid",grid)
    save("fringe-camera",scan)


def counterexamples():
    m=65
    k=np.arange(m+1)
    # Lossless on occupied inputs. Opposite phase increments with identical
    # weighted sums at the primary settings.
    y=np.zeros(m)
    y[1:4]=.04*np.array([6.,-14.,6.])*np.sqrt(np.arange(2,5)/np.arange(1,4))
    phi=np.r_[0.,np.cumsum(np.arcsin(y))]
    b=np.exp(1j*phi)
    b[0]=0
    rows=[]
    for x in means:
        _,a=fields(b,x)
        _,d=fields(b.conj(),x)
        if x in (1.,6.):
            assert abs(a-d)<1e-12
        # Common component and either distinct tags or even/odd tags.
        for label,v in [('distinct',np.eye(m+1)),('parity',np.eye(2)[k%2])]:
            v=np.column_stack((np.ones(m+1),v))/sqrt(2)
            v[0]=0
            amp=v*np.sqrt(poisson.pmf(k,x))[:,None]
            lowered=amp[1:]
            F=np.vdot(lowered[:-1],np.sqrt(k[1:-1,None])*lowered[1:])/sqrt(x)
            assert abs(F-.5*fields(np.minimum(k,1.),x)[1])<1e-12
            rows.append(dict(mean=x,tags=label,real=F,coherence13=v[1]@v[3],
                       plus_imag=a.imag,minus_imag=d.imag,single_difference=abs(a-d),
                       phase13=phi[3]-phi[1],invariant=(phi[9]-phi[3])-3*(phi[3]-phi[1])))
    save("fringe-hidden",rows)


if __name__=='__main__':
    run()
    counterexamples()
