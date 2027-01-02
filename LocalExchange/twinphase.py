"""Two phase visits at adjustable common duration. Use the global probability constraint."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import brentq,minimize_scalar
from scipy.special import roots_legendre
from scipy.spatial import HalfspaceIntersection
from halffringe import forward
name='twinphase'

def tangent(m):
    return np.array([1-2*m*m,m/2])/(1-m*m)**1.5
def solution(a):
    m=np.cos(a/2)**2
    return tangent(m) if m<=1/np.sqrt(2) else np.array([0.,1.])
def dirn(a):
    a=np.atleast_1d(a)
    return np.stack([2*np.sin(a/2)**2/a,np.sin(a)**2/a],axis=-1)
def bias(a):return .5-(dirn(a)@solution(a))[0]/2
def discrete():
    t=np.linspace(0,2*np.pi,8192,endpoint=False)
    Y=np.c_[np.sin(t),np.sin(2*t),-np.ones_like(t)]
    vertices=HalfspaceIntersection(Y,np.zeros(2)).intersections
    best=(1,None)
    for V in np.array_split(np.linspace(.0001,2*np.pi,16000),125):
        vals=(1-(dirn(V)@vertices.T).max(1))/2
        k=vals.argmin()
        if vals[k]<best[0]:best=(vals[k],V[k])
    return vertices,best

def optics(v,m):
    # Unit-circle contacts at the two points with opposite sine.
    a,b=v;u=np.arccos(m)
    def factor(sign):
        # For 1/2 + sign * (a sin t + b sin 2t)/2
        z=np.roots([sign*b/(4j),sign*a/(4j),.5,-sign*a/(4j),-sign*b/(4j)])
        other=z[np.argmax(abs(z))]
        c=np.poly([other,np.exp(-1j*sign*u)])[::-1]
        return c/(np.sqrt(2)*np.linalg.norm(c))
    V=np.stack([factor(1),factor(-1)],axis=1)
    paths=[]
    for _ in range(2):
        v=np.array([-V[0,1].conjugate(),V[0,0].conjugate()]);v/=np.linalg.norm(v)
        paths.append(v)
        V=V[:-1]+np.diff(V,axis=0)@np.outer(v.conj(),v)
    return np.vstack([V[0]/np.linalg.norm(V[0]),paths[::-1]])

def study():
    z=brentq(lambda t:2*(1+t*t)*np.arctan(t)-2*t-t**3,1.,8.)
    a=2*np.arctan(z);m=1/(1+z*z);v=solution(a)
    q=brentq(lambda x:np.tan(x/2)-x,1,3)
    C=optics(v,m)
    V,(low,grid)=discrete()
    local=minimize_scalar(bias,bounds=(.001,np.pi),method='bounded',options={'xatol':1.e-13})
    assert abs(low-bias(a))<1.e-5 and abs(bias(a)-local.fun)<1.e-11
    save(name+'-settings',[dict(step=j,a_real=t[0].real,a_imag=t[0].imag,b_real=t[1].real,b_imag=t[1].imag)
                           for j,t in enumerate(C)])
    X,Y=roots_legendre(96)
    R=[];A=[]
    t=(np.arange(24001)+.432)*2*np.pi/24001
    M=np.c_[np.sin(t),np.sin(2*t)]
    fitted=forward(t,C)
    assert abs(fitted-(1+M@v)/2).max()<1.e-7
    for p in [0,.01,.25,.5,.7,.99,1.]:
        u=a*(p-(1+X)/2)
        prob=Y@forward(u,C)/2
        A.append(dict(p=p,a=a,visits=2,rate=prob,bias=prob-p,optimum=bias(a),
                      grid_scale=grid,grid_optimum=low,continuous_optimum=local.fun,
                      filter_error=abs(fitted-(1+M@v)/2).max()))
    for t0 in [.5,1.,q/2,2*np.arccos(2**(-.25)),np.pi/2,a,q,np.pi,4.,5.,7.,9.]:
        w=solution(t0);m0=np.cos(t0/2)**2
        cap=np.max(abs(M@w))
        gridbias=(1-(dirn(t0)@V.T).max())/2
        assert cap<1+1.e-7 and abs(gridbias-bias(t0))<1.e-5
        R.append(dict(scale=t0,per_photon_exposure=2*t0,m=m0,first=w[0],second=w[1],bias=bias(t0),
              one_at_same_scale=.5-dirn(t0)[0,0]/2,one_at_double=.5-dirn(2*t0)[0,0]/2,
              grid_bias=gridbias,peak_contrast=cap,raw_tangent_peak=max(abs(M@tangent(m0)))))
    save(name+'-data',R);save(name+'-trials',A)
    return a,q
def chart(a,q):
    fig,(ax,b)=figure(name,'Two identical visits help when the phase advance can change',(11.2,4.2))
    t=np.linspace(.001,5.9,1200)
    ax.plot(t,50*(1-dirn(t)[:,0]),color=gray,label='one visit')
    ax.plot(t,50*(1-dirn(2*t)[:,0]),color=orange,ls='--',label='one double visit')
    ax.plot(t,[100*bias(x) for x in t],color=blue,label='best two visits')
    ax.scatter([a,np.pi],[100*bias(a),100*bias(np.pi)],color=blue,zorder=4)
    ax.set(xlabel='Phase scale per visit',ylabel='Worst bias (percentage points)',title='Changing the clock changes the answer')
    ax.legend(fontsize=8,loc='lower right')
    y=np.linspace(-1,1,500);v=solution(a)
    b.plot(y,(1+np.sin(q*y))/2,color=gray,label='best one visit')
    b.plot(y,(1+np.sin(2*a*y))/2,color=orange,ls='--',label='one double visit')
    b.plot(y,(1+v[0]*np.sin(a*y)+v[1]*np.sin(2*a*y))/2,color=blue,label='best two visits')
    b.axhline(.5,ls=':',color=gray)
    b.set(xlabel='Signed difference p − x',ylabel='First-answer probability',title='Leaving the photon alone can reverse the order')
    b.legend(fontsize=8,loc='lower right')
    for x in (ax,b):x.grid(alpha=.16)
    finish(fig,name)
if __name__=='__main__':chart(*study())
