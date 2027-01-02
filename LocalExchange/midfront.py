"""A sharp halfway envelope and fixed one-port readout."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm
from scipy.optimize import minimize_scalar
name='midfront'
t=np.pi/4
p0=1-1/np.sqrt(2)
b=9*np.sqrt(2)/4
g=1/np.sqrt(4+b*b);a=(1-b*g)/2
def single(p):
    return 2*np.sqrt(p*(1-p))
def multiple(p):
    if p<=p0:return single(p)
    return np.sqrt(max(0,1-2*p))*(1+np.sqrt(4*p-1))
def ops(n):
    p=np.arange(n+1)
    e=np.diag(np.sqrt((n+1-p[1:])*p[1:])/n,-1)
    return e+e.T,np.diag(p/n)
def run():
    rows=[];trials=[]
    X,D=ops(2)
    for p in [0.,.05,.25,p0,.3,.3125,.35,.3871,.41,.45,.49,.499,.5]:
        r=max(.5,(1-p)**2)
        x=np.sqrt(np.maximum(0,[r,2*(1-p-r),2*p+r-1]))
        v=np.eye(3)[0]
        if p>0:
            y=x.copy();y[0]=0.;y/=np.linalg.norm(y)
            A=(np.outer(y,v)-np.outer(v,y))*np.arccos(x[0])/t
        else:A=np.zeros((3,3))
        z=expm(t*A)@v
        F=z@X@z
        def neg(r):
            return -2*np.sqrt(max(0.,1-p-r))*(np.sqrt(r)+np.sqrt(max(0.,2*p+r-1)))
        lo=max(.5,1-2*p);hi=1-p
        opt=minimize_scalar(neg,bounds=(lo,hi),method='bounded',options={'xatol':1.e-14})
        numeric=-min(opt.fun,neg(lo),neg(hi))
        assert max(abs(z@D@z-p),np.linalg.norm(A,2)-1,abs(F-multiple(p)),abs(numeric-F))<1.e-8
        rows.append(dict(p=p,multi=F,number_opt=numeric,single=single(p),width=np.linalg.norm(A,2),
                   analyzer=a+g*(F+b*p)))
    save(name+'-data',rows)
    Q=a+g*(multiple(.41)+b*.41)
    for n in [1,2,3,4,7,16,32]:
        X,D=ops(n)
        S=np.eye(n+1)[0]
        for angle in [0.,b,6.]:
            c=1/np.sqrt(4+angle**2);h=(1-angle*c)/2
            A=h*np.eye(n+1)+c*(X+angle*D)
            f=lambda s:np.linalg.eigvalsh(A+s*np.outer(S,S))[-1]-s/2
            res=minimize_scalar(f,bounds=(0,3),method='bounded',options={'xatol':1.e-12})
            assert res.success
            if angle==b:
                target=Q if n>1 else .5+g
                assert res.fun<target+1.e-8
                if n<=2:assert abs(res.fun-target)<1.e-8
            trials.append(dict(n=n,tilt=angle,penalty=res.x,upper=res.fun))
    save(name+'-trials',trials)
    X,D=ops(2)
    e=np.diag(np.sqrt([2,2]),-1)
    z=expm((e-e.T)*t)@np.eye(3)[0]
    assert a+g*(z@X@z+b*z@D@z)>Q+.13
    fig,(u,v)=figure(name,'A single tilted output combines arrival and interference',(10.8,4.1))
    p=np.linspace(0,.5,401)
    u.plot(p,single(p),color=blue,label='One excitation allowed')
    u.plot(p,[multiple(x) for x in p],color=orange,label='Multiple only')
    u.plot(p,multiple(.41)+b*(.41-p),color=gray,ls='--',label='Fixed output')
    u.scatter([.41,.5],[multiple(.41),1],color=[orange,blue],zorder=5)
    u.set(title='Halfway through the transfer',xlabel='Fraction already at pad',ylabel='Largest balanced difference',ylim=(0,1.14))
    u.legend(loc='lower center',fontsize=8)
    f=np.linspace(0,1,101)
    v.plot(f,.5*(1+multiple(.3125))+f*.5*(1-multiple(.3125)),label='Balanced output',color=gray)
    v.plot(f,Q+f*(.5+g-Q),label='Tilted output',color=green)
    v.fill_between(f,Q,Q+f*(.5+g-Q),color=green,alpha=.09)
    v.axhline(.74,color=blue,ls='--',label='Example reading')
    v.set(title='How much could this output collect?',xlabel='Single share of mean action',ylabel='Maximum output fraction',ylim=(.58,1.045))
    v.legend(fontsize=8)
    finish(fig,name)
if __name__=='__main__':run()
