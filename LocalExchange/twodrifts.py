"""Ramsey comparator of separately supplied shares. The controls see only p-x through the relative phase."""
from common import np,save,figure,finish,blue,green,orange,gray
from scipy.optimize import brentq,minimize_scalar
from scipy.special import roots_legendre
name='twodrifts'
def port(y,a):
    # Propagate with opposite half shifts, then use the fixed quadrature outputs.
    v=np.stack([np.exp(.5j*a*y),np.exp(-.5j*a*y)],axis=-1)/np.sqrt(2)
    M=np.array([[1,1j],[1,-1j]])/np.sqrt(2)
    P=abs(v@M.T)**2
    assert abs(P.sum(axis=-1)-1).max()<1.e-12
    return P[...,0]
def predicted(p,a):return .5+np.sin(.5*a)*np.sin(a*(p-.5))/a
def worst(a):
    t,w=roots_legendre(48)
    return w@port((t-1)/2,a)/2
def integrated(p,f,n):
    t,w=roots_legendre(n);u=(1+t)/2;w/=2
    low=p*(w@(1-f(p*u)));high=(1-p)*(w@f(-(1-p)*u))
    return p-low+high,low+high
def study():
    a=brentq(lambda s:np.tan(s/2)-s,1.,3.12,xtol=1.e-14)
    sol=minimize_scalar(worst,bounds=(1,3.14),method='bounded',options={'xatol':1.e-13})
    assert abs(sol.fun-worst(a))<1.e-12
    print('scale',a,'opt',sol.x,'value',sol.fun)
    h=.001
    deriv=lambda x:(worst(x-2*h)-8*worst(x-h)+8*worst(x+h)-worst(x+2*h))/(12*h)
    refined=brentq(deriv,1.,3.,xtol=1.e-13)
    assert abs(refined-a)<1.e-8
    print('refined',refined)
    data=[];trials=[];curves=[]
    for tag,s,col in [('short',1.,gray),('best',a,blue),('half',np.pi,green),('wrapped',1.8*np.pi,orange),
                       ('uneven',None,'black')]:
        f=(lambda y:port(y,s)) if s else (lambda y:.35+.2*np.cos(9*y)-.1*np.sin(2*y))
        h=np.linspace(0,1,401);Y=[];E=[];diff=0.
        u,w=roots_legendre(96);u=(1+u)/2;w/=2
        for p in h:
            low=p*(w@(1-f(p*u)));high=(1-p)*(w@f(-(1-p)*u))
            Y.append(p+high-low);E.append(high+low)
        Y=np.array(Y);E=np.array(E)
        bound=max(Y[0],1-Y[-1])
        assert abs(max(abs(Y-h))-bound)<1.e-11 and max(E)<=2*bound+1.e-11
        assert np.max(np.diff(Y-h))<=1.e-11
        if s:
            diff=abs(predicted(h,s)-Y).max()
            assert diff<1.e-8
            curves.append((tag,s,col,Y,h))
        z=np.linspace(-.999,.999,2000)
        trials.append(dict(tag=tag,scale=s,worst=bound,largest_pointwise_mismatch=max(E),
                    signed_bias_step=np.diff(Y-h).max(),wrong_sign_grid=int((z*(f(z)-.5)<-1.e-12).sum()),
                    formula_error=diff,scale_search=sol.x if tag=='best' else None,refined=refined if tag=='best' else None))
        for p in [.7,0.,.01,.25,.5,.99,1.]:
            v,r=integrated(p,f,96);v2,r2=integrated(p,f,48)
            assert max(abs(v-v2),abs(r-r2))<1.e-8
            data.append(dict(tag=tag,scale=s,p=p,prior_label=p,first=v,bias=v-p,wrong_winner=r,
                        q_left=f(np.array([p]))[0],q_right=f(np.array([p-1]))[0],change=max(abs(v-v2),abs(r-r2))))
    save(name+'-data',data);save(name+'-trials',trials)
    return curves
def draw(C):
    fig,(a,b)=figure(name,'The brighter port can be right while the counting rates are wrong',(11.2,4.25))
    x=np.linspace(0,1,501);a.axvline(.7,ls=':',color=gray);a.axhline(.5,ls=':',color=gray)
    a.plot(x,(x<.7).astype(float),'--',color=gray,label='ideal label')
    for tag,s,col,Y,h in C:
        if tag in ['best','wrapped']:
            a.plot(x,port(.7-x,s),color=col,label=f'phase scale {s:.2f}')
        if tag!='half':
            b.plot(h,Y,color=col,label=f'phase scale {s:.2f}')
    b.plot([0,1],[0,1],'--',color='black',label='desired rate')
    a.set(xlabel='Hidden first share x',ylabel='Fraction at port 1',title='A single programmed launch, p = .70')
    b.set(xlabel='Squared gain p',ylabel='Average port 1 fraction',title='Fresh uniform share each time')
    for ax in (a,b):ax.grid(alpha=.17);ax.legend(loc='lower left',fontsize=8)
    finish(fig,name)
if __name__=='__main__':draw(study())
