"""Compare phase histories, measured response and hidden or coherent controls."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm,block_diag
from itertools import product
name='ordertrace'
rng=np.random.default_rng(73025)
eps=1e-9
def inner(x,y):
    return np.vdot(x,y).real
def wedge(x,y):
    u=np.outer(x,y.conj())
    return u-u.conj().T
# Leaf order ++,+-,-+,--, with signs for halves, children and their product.
labels=np.array(list(product([1.,-1.],repeat=2)))
sigma,tau=labels.T
f=np.ones(4)/2
a,b,c=sigma*f,tau*f,sigma*tau*f
def make(k):
    H=wedge(a,f)/2
    K=(wedge(c,f)+k*wedge(b,a))/2
    return f,H,K,sigma,tau,sigma*tau
def hidden(memory):
    q,H,K,A,B,C=[],[],[],[],[],[]
    for t,p in [(.5,.75),(1.5,.25)]:
        for sign in [1,-1]:
            e=sign*np.sqrt(.5) if t==.5 and memory else 0
            q.extend(np.sqrt(p/2)*f)
            H.append((t+e)*(wedge(a,f)+wedge(c,b))/2)
            K.append((t-e)*(wedge(c,f)+wedge(b,a))/2)
            A.extend(t*sigma)
            B.extend(t*tau)
            C.extend(t*sigma*tau)
    return np.array(q),block_diag(*H),block_diag(*K),np.array(A),np.array(B),np.array(C)
def random_model():
    # Arbitrary amplitudes and correlated internal dynamics, including complex phases.
    def rand(n):
        return rng.standard_normal(n)+1j*rng.standard_normal(n)
    u=rand(12)
    p=u/np.linalg.norm(u)
    def rot():
        m=rand((12,12))
        return (m-m.conj().T)/10
    t=rng.uniform(0,1.5,3)
    return p,rot(),rot(),np.kron(t,sigma),np.kron(t,tau),np.kron(t,sigma*tau)
def orders(model,s,ph):
    p,_,K,A,B,_=model
    U=expm(s*K)
    r=np.exp(1j*ph*A)
    first=r*(U@p)
    other=U@(r*p)
    # Joint measurement of the two quadratures with the final meter label.
    x=abs(first-other)**2/4
    y=np.array([abs(first-1j*other)**2,abs(first+1j*other)**2])/4
    assert abs(y.sum()-1)<eps
    return np.sum(x), (y[0]-y[1])@B, y
def compare(model):
    p,H,K,A,B,C=model
    hr=H@p
    kr=K@p
    er=2*hr-A*p
    es=2*kr-C*p
    comm=K@(A*p)-A*kr
    first=inner(B*p,comm)
    second=inner(A*B*p,es)
    third=inner(B*kr-K@(B*p),er)
    mixed=2*inner(B*kr,hr)+2*inner(B*p,K@hr)
    direct=inner(p,A*B*C*p)
    assert abs(mixed-direct-first-second-third)<eps
    assert abs(first)<=np.linalg.norm(B*p)*np.linalg.norm(comm)+eps
    return dict(direct=direct,mixed=mixed,order=first,second=second,upstream=third,
                order_norm=np.linalg.norm(comm),tilt_r=np.linalg.norm(er),tilt_s=np.linalg.norm(es))
def means(model,r,s):
    p,H,K,A,B,_=model
    u=expm(s*K)@expm(r*H)@p
    return abs(u)**2@B,abs(u)**2@(A*B)
def fixed(model,s):
    p,H,K,A,B,C=model
    U=expm(s*K)
    y=U@p
    diff=U@(A*p)-A*y
    exact=2*inner(B*y,U@(H@p))-inner(y,A*B*y)
    return exact,inner(B*y,diff),np.linalg.norm(diff)
cases={f'k{k}':make(k) for k in [0,1,2]}
cases.update(local=hidden(False),memory=hidden(True))
data,curves,refine,hold,trials,power=[],[],[],[],[],[]
test=np.pi/3
phi=np.pi/4
for key,mod in cases.items():
    info=compare(mod)
    exact,signed,norm=fixed(mod,test)
    dark,signal,prob=orders(mod,test,phi)
    data.append(dict(case=key,**info,finite=exact,signed=signed,dark=dark,YB=signal))
    if key[0]=='k':
        k=int(key[-1])
        assert abs(info['mixed']-(1+k)/2)<eps
        assert abs(exact-2*signal)<eps
        for s in np.linspace(0,2,161):
            dark,signal,_=orders(mod,s,phi)
            exact,calc,norm=fixed(mod,s)
            assert abs(exact-(np.sin((k+1)*s/2)-np.sin(s)))<eps
            assert abs(dark-np.sin(phi)**2*np.sin((k-1)*s/4)**2)<eps
            assert abs(2*signal-exact)+abs(exact-calc)<eps
            curves.append(dict(k=k,s=s,response=exact,dark=dark,YB=signal))
    else:
        assert abs(info['mixed']-(.75 if key=='memory' else .9375))<eps
        assert dark<eps and abs(signal)<eps
    for h in [.02,.005,.001,.0003,.0001]:
        ms=sum(i*j*means(mod,h*i,h*j)[0] for i,j in product([-1,1],repeat=2))/(4*h*h)
        side=(means(mod,h,test)[0]-means(mod,-h,test)[0])/(2*h)-means(mod,0,test)[1]
        phase=(orders(mod,test,h)[1]-orders(mod,test,-h)[1])/(2*h)
        response=(orders(mod,h,h)[1]-orders(mod,-h,h)[1])/(2*h*h)
        errors=[abs(ms-info['mixed']),abs(side-fixed(mod,test)[0]),
                abs(phase-signed),abs(response-info['order'])]
        if h==.0001:
            assert max(errors)<1e-6
        refine.append(dict(case=key,step=h,mixed_error=errors[0],tilt_error=errors[1],
                           phase_error=errors[2],order_error=errors[3]))
for j in range(50):
    mod=random_model()
    info=compare(mod)
    h=.0001
    exact,sign,norm=fixed(mod,test)
    p,H,K,A,B,C=mod
    diff=inner(B*(expm(test*K)@p),expm(test*K)@(2*H@p-A*p))
    assert abs(exact-sign-diff)<eps
    dark,signal,_=orders(mod,test,phi)
    q,r,_=orders(mod,test,h)
    neg,rm,_=orders(mod,test,-h)
    central=(r-rm)/(2*h)
    paired=np.sqrt(2*(q+neg))/h
    assert abs(central-sign)<1e-6 and abs(paired-norm)<1e-6
    hold.append(dict(case=j,truth=sign,one_sided=r/h,one_sided_error=abs(r/h-sign),
                     small_kick=central,paired_norm=paired,wrong_two_level=2*signal,
                     mismatch=abs(2*signal-sign),loss=dark,**info))
assert max(v['mismatch'] for v in hold)>.05
for n in [256,1024,2048,4096]:
    threshold=.005+2*np.sqrt(np.log(1000)/(2*n))
    power.append(dict(n=n,margin=threshold,min_signal_for_power_999=2*threshold,
                      sufficient=int(2*threshold<abs(orders(cases['k0'],test,phi)[1]))))
    if n in [256,2048]:
        for k in [0,1,2]:
            mod=make(k)
            dark,signal,P=orders(mod,test,phi)
            X=np.r_[tau,-tau]
            shots=rng.choice(X,n,p=P.ravel())
            se=np.sqrt(1-signal**2)/np.sqrt(n)
            assert abs(shots.mean()-signal)<5*se+.0001
            trials.append(dict(k=k,n=n,YB=signal,mean=shots.mean(),se=se,
                       reject_below=-threshold,reject=int(shots.mean()<-threshold)))
for tag,rows in zip(('data','angles','refine','random','power','trials'),
                    (data,curves,refine,hold,power,trials)):
    save(name+'-'+tag,rows)
fig,(ax,bx)=figure(name,'Two changes can give the same mismatch and opposite responses',(10.8,4.12))
for k,color,style in [(0,blue,'-'),(2,orange,'--'),(1,green,':')]:
    rows=[v for v in curves if v['k']==k]
    for axis,key in [(ax,'dark'),(bx,'YB')]:
        axis.plot([v['s'] for v in rows],[v[key] for v in rows],style,lw=2,color=color,
                  label=['Speed zero','Ordinary','Double speed'][k])
for axis in (ax,bx):
    axis.axvline(test,ls=':',lw=1,color=gray)
    axis.set_xlabel('Second rotation parameter s')
ax.set(ylabel='Difference port probability',title='The unsigned comparison')
bx.set(ylabel='Mean signed reading',title='With the quarter-cycle reference')
ax.legend(fontsize=9)
finish(fig,name)
