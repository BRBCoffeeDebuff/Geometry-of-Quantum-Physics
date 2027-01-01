"""Power edges, their angular phases and a calibrated but wrong smooth control."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.special import roots_jacobi,eval_legendre,beta,gamma
from scipy.integrate import quad
from math import pi,sqrt,acos,sin,cos
rng=np.random.default_rng(79011)
name='tiltedge'
h0=(sqrt(13)-2)/3
d0=(3*h0-1)/(1+h0)
# First density is proportional to (u-h)^(a-1) times an affine term.
# Second is proportional to (h^2-t^2)^(b-1) over [-h,h].
cases=[('bounded',h0,1.,1.,d0),('uniform',1/3,1.,1.,0),
       ('quarter',sqrt(.5),.25,1.75,0),('five quarters',sqrt(.5),1.25,.75,0),
       ('moved edge',.66,.25,1.75,0),('fading',.6,1.5,1.,0),('crowded',.62,.8,.8,0)]
def nodes(n,a,b=1):
    x,w=roots_jacobi(n,b-1,a-1)
    return (1+x)/2,w/w.sum()
def laws(n,h,a,b,d):
    x,v=nodes(n,a)
    y,w=nodes(n,b,b)
    v*=1+d*(1-2*x)
    return h+(1-h)*x,v,h*(2*y-1),w
def constants(h,a,b,d):
    cu=a*(1+d)/(1-h)**a
    ct=1/((2*h)**b*beta(b,b))
    s=sqrt(1-h*h)
    m=a+b
    cm=gamma((m+1)/2)/(2*sqrt(pi)*gamma(1+m/2))
    return cu,ct,cu*ct*s**m*beta(a,b)*cm/m
def miss(theta,n,h,a,b,d):
    # Restrict both integrations to the wedge that can miss. No zero-cell subtraction.
    x,v=nodes(n,a)
    y,w=nodes(n,b)
    width=2*sin(acos(h)-theta/2)*sin(theta/2)
    delta=width*x
    u=h+delta
    weight_u=(width/(1-h))**a*(1+d*(1-2*delta/(1-h)))
    amp=np.sqrt(1-u*u)*sin(theta)
    span=amp+h*2*sin(theta/2)**2-delta*cos(theta)
    assert span.min()>0 and span.max()<2*h
    scale=span/(2*h)
    weight_t=(scale**b)/(b*beta(b,b))
    xcos=1-(span/amp)[:,None]*(1-y[None,:])
    frac=np.arccos(np.clip(xcos,-1,1))/pi
    part=(frac*(1-scale[:,None]*y)**(b-1))@w
    return (v*weight_u*weight_t)@part
rows=[];phases=[];moments=[]
for kind,h,a,b,d in cases:
    cu,ct,C=constants(h,a,b,d)
    for th in [.25,.08,.025,.008,.001,1e-4,1e-5]:
        for n in [15,60,180]:
            val=miss(th,n,h,a,b,d)
            ratio=val/(C*th**(a+b))
            if th==1e-5 and n==180:assert abs(ratio-1)<.005,(kind,ratio)
            rows.append(dict(case=kind,edge=h,a=a,b=b,theta=th,order=n,miss=val,
                     nominal=sin(th/2)**2,nominal_ratio=val/sin(th/2)**2,
                     asymptotic_constant=C,asymptotic_ratio=ratio))
    u,v,t,w=laws(507,h,a,b,d)
    s=sqrt(1-h*h)
    for l in [1,3,5,7,9,11,13,15,17,19,21,23]:
        F=v@eval_legendre(l,u)
        G=w@(eval_legendre(l-1,t)-eval_legendre(l+1,t))
        if kind=='bounded' and l==1:assert abs(F*G-1)<1e-10
        if kind=='bounded' and l==3:assert abs(F*G)>.0001
        moments.append(dict(case=kind,l=l,F=F,G=G,signed=F*G))
    for l in [31,33,101,103,301,303,701,703,901,903]:
        k=l+.5
        D=sqrt(2/(pi*s*k))
        ph=k*acos(h)-pi/4
        F=(v@eval_legendre(l,u))/(cu*gamma(a)*(s/k)**a*D)
        G=(w@(eval_legendre(l-1,t)-eval_legendre(l+1,t)))/(4*s*ct*gamma(b)*(s/k)**b*D)
        x=cos(ph-pi*a/2);y=sin(ph+pi*b/2)
        if l>=701:assert max(abs(F-x),abs(G-y))<.03,(kind,l,F,x,G,y)
        phases.append(dict(case=kind,degree=l,source=F,pred_source=x,meter=G,pred_meter=y,
                           gap=max(abs(F-x),abs(G-y))))
save(name+'-data',rows)
save(name+'-moments',moments)
save(name+'-phases',phases)
# Direct average of the clipped linear response over azimuth, then adaptive integration.
def uniform_mean(center,amp,h):
    def plus(c):
        if c>=amp:return c
        if c<=-amp:return 0.
        return (c*acos(-c/amp)+sqrt(amp*amp-c*c))/pi
    return (plus(center+h)-plus(center-h))/(2*h)
def curve(z,h,d):
    s=sqrt(1-z*z)
    cuts=[z*t+i*s*sqrt(1-t*t) for t in [-h,h] for i in (-1,1)]
    def val(u):
        return uniform_mean(u*z,s*sqrt(1-u*u),h)*(1+d*(1-2*(u-h)/(1-h)))/(1-h)
    return quad(val,h,1,points=[c for c in cuts if h<c<1],epsabs=2e-12,epsrel=2e-12)[0]
curves=[]
for z in np.linspace(-1,1,181):
    p=(1+z)/2
    q=curve(z,h0,d0)
    other=curve(z,1/3,0)
    curves.append(dict(z=z,nominal=p,smooth=q,uniform=other,bias=q-p))
save(name+'-curve',curves)
trials=[]
for kind,h,a,b,d in cases:
    n=360000
    x=rng.random(n)**(1/a)
    if d:x=2*x/(1+d+np.sqrt((1+d)**2-4*d*x))
    u=h+(1-h)*x
    t=h*(2*rng.beta(b,b,n)-1)
    offset=np.sqrt(1-u*u)*np.cos(rng.uniform(0,2*pi,n))
    for theta in [.08,.25,.314]:
        prob=np.mean(u*cos(theta)+offset*sin(theta)<t)
        target=miss(theta,180,h,a,b,d)
        assert abs(prob-target)<.005
        if b==1. and a==1.:assert abs(1-curve(cos(theta),h,d)-target)<1e-6
        trials.append(dict(case=kind,n=n,theta=theta,mc=prob,integral=target,
                       error=abs(prob-target),se=sqrt(target*(1-target)/n)))
save(name+'-trials',trials)
fig,(ax,bx)=figure(name,'What happens at the edge of the noise?',(11.75,4.4))
for kind,col in [('crowded',orange),('bounded',blue),('fading',green)]:
    d=[v for v in rows if v['case']==kind and v['order']==180]
    ax.plot([v['theta'] for v in d],[v['nominal_ratio'] for v in d],'.-',color=col,lw=2,
            label={'crowded':'Too much near the edge','bounded':'Matched leading term','fading':'Too little near the edge'}[kind])
ax.set(xscale='log',yscale='log',xlabel='Angle from the north pole (radians)',ylabel='Miss rate / quantum miss rate',
       title='A small turn probes both edges at once')
ax.legend(loc='lower right',fontsize=8)
z=np.array([v['z'] for v in curves])
bx.plot(z,[100*v['bias'] for v in curves],color=blue,lw=2.4)
bx.axhline(0,color=gray,ls='--')
bx.set(xlabel='Height of the analyzer setting',ylabel='Plus rate error in percentage points',
       title='Matching two checks still misses the curve')
finish(fig,name)
