"""28J. Independent sweep controls and measurement costs."""
from math import pi,sqrt,log,ceil
import numpy as np
from check import save
from robust import state,score,FLAGS
from train import marginal,temporal
from hidden import change,distance

TARGET=(2.517070292986625,29*pi/16,4.283980829510247)


def forecast(tau):
    # Coordinates by occupied or missing site in each sector.
    u,v=tau[np.ix_([4,2,1],[4,2,1])],tau[np.ix_([3,5,6],[3,5,6])]
    fixed=-.5*(tau[0,0]+tau[7,7])-(.75*(u[0,0]+v[0,0]+u[1,1]+v[1,1])
                                +.25*(u[2,2]+v[2,2]))+.5*(u[0,1]+v[0,1]).real
    harmonic=sqrt(3)/2*(u[0,2]+u[1,2]-v[2,0]-v[2,1])
    return fixed.real,harmonic,np.array([u[0,2]+v[2,0],u[1,2]+v[2,1]])


def check(label,t,mode="chirp",flip=False):
    r,err=state(areas=t,mode=mode)
    tau,_=temporal(2,0,t,mode)
    if flip:
        # Deliberately insert a controlled sign on two early transfers.
        signs=1-2*(FLAGS[:,0]*FLAGS[:,1])
        r=r*np.outer(signs,signs)
        small=np.array([1]*6+[-1]*2)
        tau=tau*np.outer(small,small)
    base,h,z=forecast(tau)
    mixed=change(r,visibility=0.)
    observed=[]
    for j in (0,1):
        u=marginal(r,3,(j,2))
        val=u[3,1]+u[6,2]
        dist=distance(u,marginal(mixed,3,(j,2)))
        assert abs(abs(val)-dist)<1.e-8
        observed.append(val)
    phase=np.angle(h)
    peak=score(change(r,angle=phase))
    direct=max(abs(peak-(base+abs(h))),abs(base-score(mixed)),err,
               abs(score(r)-base-h.real),max(abs(z-np.array(observed))))
    assert direct<1.e-8
    gap=peak-sqrt(3)*max(abs(z))
    if mode=="chirp" and not flip:
        assert gap<=1.e-8 and peak<-.01
    if flip:
        assert peak>.09
    return dict(case=label,A=t[0],B=t[1],C=t[2],fixed=score(r),phase=phase,peak=peak,
                D13=abs(z[0]),D23=abs(z[1]),gap=gap,error=direct)


def vector_grid(t,n):
    # Fourth-order Runge Kutta on all pulse lengths. Independent of interval propagation.
    factor=np.sqrt((2+np.arange(3)[:,None])/2)

    def rhs(s,y):
        z=.7*s*s*(3-2*s)-.35
        x=.4*factor*np.sin(pi*s)**2
        return -1j*t/n*np.array([z*y[0]+x*y[1],x*y[0]-z*y[1]])

    y=np.zeros((2,3,len(t)),complex)
    y[0]=1
    for j in range(n):
        a=rhs(j/n,y)
        b=rhs((j+.5)/n,y+a/2)
        c=rhs((j+.5)/n,y+b/2)
        d=rhs((j+1)/n,y+c)
        y+=(a+2*b+2*c+d)/6
    return y


def sweep_plot_data():
    t=np.arange(1,801)/32
    coarse=vector_grid(t,256)
    y=vector_grid(t,1024)
    fine=vector_grid(t,2048)
    delta=max(abs(y-fine).ravel())
    print("Grid comparisons",max(abs(coarse-y).ravel()),delta)
    assert delta<1.e-8 and max(abs(fine[0].imag).ravel())<1.e-8
    rows=[]
    for i,C in enumerate(t):
        f,g=fine[:,:,i]
        r,h=abs(f[1]),abs(g[1])
        left=3*(r*h)**2-.25-.5*((h*abs(f[0]/g[0]))**2+(r*abs(g[2]/f[2]))**2)
        p=abs(f[0]*f[1]/(g[0]*g[1]))
        q=abs(f[2]*g[1]/(f[1]*g[0]))
        rows.append(dict(T=C,last_test=left,ratio_B=p,ratio_C=q,f0=f[0].real,
                         f1=f[1].real,f2=f[2].real,delta=np.angle(g[1]*g[0].conjugate())))
    save("sweep-curve",rows)


def scan(f,g,flip=1):
    a=np.arange(160)[:,None]; b=np.arange(160)[None,:]
    u=f[0,a]*f[0,b]
    v=g[0,a]*g[1,b]*flip
    w=g[0,a]*f[1,b]
    t=f[0,a]*g[0,b]
    best=(-10.,)
    by_last=[]
    count=0
    for i in range(160):
        x=w*f[1,i]; y=t*f[1,i]; z=u*g[0,i]
        X=t*g[1,i]; Y=w*g[1,i]; Z=v*f[2,i]
        e=u*f[0,i]; h=v*g[2,i]
        base=(-.5*(abs(e)**2+abs(h)**2)-.75*(abs(w)**2+abs(t)**2)
              -.25*(abs(z)**2+abs(Z)**2)+.5*(w*t.conj()).real)
        peak=base+sqrt(3)/2*abs((x+y)*z.conj()-Z*(X+Y).conj())
        p,q=np.unravel_index(np.argmax(peak),peak.shape)
        best=max(best,(peak[p,q],(p+1)/4,(q+1)/4,(i+1)/4))
        count+=np.sum(peak>0)
        by_last.append(dict(C=(i+1)/4,A=(p+1)/4,B=(q+1)/4,peak=peak[p,q],
                            positive=int(np.sum(peak>0))))
    return best,count,by_last


def costs():
    signal=.09760666015
    n=ceil(2*((sqrt(log(100))+sqrt(log(20)))/(.8832*(signal+.01)-.02))**2)
    print("Sweep only",n,.010-.008832+sqrt(2*log(100)/n))
    factor=1+sqrt(1.5)
    n=ceil(2*(factor*(sqrt(log(900))+sqrt(log(180)))/(.8832*.114982942515-2*factor*.01))**2)
    print("n per reading",n,"total",5*n,"cutoff",factor*(.01+sqrt(2*log(900)/n)))


def run():
    out=[check("resonant",TARGET,"resonant"),check("same_numbers",TARGET)]
    for t in (1.,8.,32.,128.):
        out.append(check("equal_"+str(int(t)),(t,t,t)))
    for key,t in [("fast",(.2,.4,.6)),("mixed",(4.,3.5,10.5)),("other",(12.,14.,10.5))]:
        out.append(check(key,t))
    for steps in (512,1024):
        grid=vector_grid(np.arange(1,161)/4,steps)
        for flip in (1,-1):
            (best,a,b,c),count,curve=scan(*grid,flip=flip)
            print("Grid",steps,flip,"positive",count,"best",best,a,b,c)
            if steps==1024:
                save("sweep-grid-"+str(int(flip<0)),curve)
                label="grid_best" if flip==1 else "controlled_sign"
                row=check(label,(a,b,c),flip=flip==-1)
                assert abs(row["peak"]-best)<1.e-8
                out.append(row)
    out.append(check("no_gate",(3.5,3.25,10.5)))
    save("sweep-data",out)
    sweep_plot_data()
    costs()


if __name__=="__main__":
    run()
