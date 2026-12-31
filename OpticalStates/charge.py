"""40N. Frequency scaling before or after an actual exchange."""
from math import asin,sqrt,ceil,pi,cos,exp
import numpy as np
from scipy.linalg import expm
from common import save

a=1.1
p=.7
gap=1.
edge=2.172
low=2.
d=(a-1)*gap/a


def rotate(q):
    V=expm(asin(sqrt(q))*np.array([[0.,-1.],[1.,0.]]))
    assert np.linalg.norm(V.T@V-np.eye(2))<1.e-14
    return V[:,0]


def propagate(width,origin=low,q=p,phase=0.,external=False,nodes=0,scale=a):
    # wave observed at final frequency y, detector label j, one run per ordering
    # reconstruct input coordinate by undoing the actual maps in reverse order.
    step=0. if external else gap
    coeff=rotate(q)
    L=np.zeros(4)
    R=np.zeros(4)
    z=0j
    for j in [0,1]:
        l=scale*(origin-j*step)
        r=scale*origin-j*step
        B=scale*width
        cuts=[0.,l,l+B,r,r+B,edge-j*gap,scale*(1-j)*step,(1-j)*step]
        if nodes:
            # Unaligned control. Cover all allowed outputs.
            knots=np.linspace(0.,max(cuts),nodes+1)
        else:
            knots=np.unique(np.maximum(0,cuts))
        y=(knots[:-1]+knots[1:])/2
        dy=np.diff(knots)
        def output(first_scale):
            E=y+j*step if first_scale else y/scale+j*step
            x=E/scale if first_scale else E
            mask=(x>=origin)&(x<origin+width)
            val=np.where(E>=step,coeff[j],1-j)*np.exp(1j*phase*j*E)
            return mask*val/sqrt(B)
        u=output(False)
        v=output(True)
        for arr,w in [(L,u),(R,v)]:
            b=abs(w)**2*dy
            arr+=np.array([b.sum(),j*b.sum(),b@(y+j*gap<edge),b@(y+j*gap)])
        if phase:
            # On each occupied cell the relative phase is linear in output y.
            z+=np.sum(u.conj()*v*dy*np.sinc(phase*j*(1-1/scale)*dy/(2*pi)))
        else:
            z+=np.sum(u.conj()*v*dy)
    return dict(left_norm=L[0],right_norm=R[0],left_paid=L[1],right_paid=R[1],
                left_low=L[2],right_low=R[2],mean_L=L[3],mean_R=R[3],
                real=z.real,imag=z.imag,visibility=abs(z))


def sweep():
    rows=[]
    for width in [.04,.065,.10,.22,.4,.8]:
        g=propagate(width)
        z=1-p+p*max(0,1-d/width)
        n=ceil(width/d)
        cap=1-p+p*cos(pi/(n+1))
        residual=max(abs(g["visibility"]-z),abs(g["left_paid"]-p),abs(g["right_paid"]-p),
                     abs(g["mean_R"]-g["mean_L"]-(a-1)*p),abs(g["left_norm"]-1),abs(g["right_norm"]-1))
        assert residual<1.e-9
        rows.append(dict(width=width,**g,flat=z,shape_cap=cap,residual=residual))
    save("charge-data",rows)
    rows=[]
    for x in [.04,.065,.22,.4]:
        ideal=propagate(x)
        for n in [40,100,400,2000,20000,200000]:
            r=propagate(x,nodes=n)
            err=max(abs(r[k]-ideal[k]) for k in ("left_paid","right_paid","visibility","left_low","right_low"))
            rows.append(dict(width=x,n=n,**r,error=err))
    save("charge-grid",rows)


def controls():
    rows=[]
    for name,w,kw in [("exchange",.04,{}),("elastic",.04,dict(q=0.)),
                     ("complete",.04,dict(q=1.)),("one_threshold",.02,dict(origin=.94)),
                     ("wrong_scale",.04,dict(scale=1.02)),("external_supply",.04,dict(external=True)),
                     ("phase",.4,dict(phase=40.)),("broad",.4,{})]:
        r=propagate(w,**kw)
        rows.append(dict(name=name,width=w,**r))
    save("charge-controls",rows)
    rows=[]
    for x in np.linspace(.001,.60,600):
        n=ceil(x/d)
        rows.append(dict(width=x,flat=1-p+p*max(0.,1-d/x),
                         cap=1-p+p*cos(pi/(n+1)),path=propagate(x)["visibility"]))
    save("charge-curve",rows)


def resolution():
    # Forward propagation of incident rays. Bounded reading error uniform
    # on [-width,width], exact split at all changes in the response function.
    rows=[]
    for err in [0.,.01,.027,.03,.04,.06,.1,.2]:
        def integrate(x):
            z=.04*a
            cuts=np.unique(np.clip([x,x+z,edge-err,edge+err],x,x+z))
            y=(cuts[:-1]+cuts[1:])/2
            v=(y<edge) if not err else np.clip((edge+err-y)/(2*err),0,1)
            return (np.diff(cuts)@v)/z
        right=integrate(a*low)
        left=(1-p)*right+p*integrate(a*low-(a-1)*gap)
        rows.append(dict(error=err,left=left,right=right,difference=left-right))
    save("charge-resolution",rows)
    n=200
    bias=.02
    h=.25
    save("charge-test",[dict(n=n,bias=bias,difference_cut=h,min_count_difference=51,
                             size=exp(-n*(h-2*bias)**2),miss=exp(-n*(p-h-2*bias)**2))])


if __name__=="__main__":
    sweep()
    controls()
    resolution()
