"""Compare a live-link Ramsey reading with a read based on the unpulsed trajectory."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.sparse import diags,kron,eye
from scipy.sparse.linalg import expm_multiply
from scipy.linalg import eigh_tridiagonal
from numpy.polynomial.legendre import leggauss
u=np.pi
axis=np.array([1,np.exp(-1j*np.pi/4)])/np.sqrt(2)
kick=np.array([[1.,1.],[-1.,1.]])/np.sqrt(2)
def full(n,a,d,t):
    S=diags(np.ones(n-1),1,shape=(n,n))
    T=diags(np.eye(n-1)[0],1,shape=(n,n))
    F=kron(S-T,eye(2))+kron(T,np.array([[0.,1.],[1.,0.]]))
    v=np.repeat((a-d)*(np.arange(n)>0),2)+np.tile([0,d],n)
    H=(F+F.T+diags(v)).tocsr()
    y=expm_multiply(-1j*t*H,np.eye(2*n)[0])
    initial=y.reshape(n,2)@kick.T
    out=expm_multiply(-1j*u*H,initial.ravel())
    # Independent occupation integral using the full spin graph.
    from scipy.integrate import simpson
    live=expm_multiply(-1j*H,y,start=0.,stop=u,num=257)
    avg=simpson(np.sum(abs(live[:,:4])**2,axis=1),dx=1./256)
    return np.linalg.norm(out.reshape(n,2)@axis.conj())**2,avg
def calc(n,a,d,ts,k):
    E,V=eigh_tridiagonal(a*(np.arange(n)>0),np.ones(n-1))
    O,W=eigh_tridiagonal(np.r_[d,np.full(n-1,a-d)],np.ones(n-1))
    before=(V*V[0])@np.exp(-1j*np.outer(E,ts))
    after=(V*V[0])@np.exp(-1j*np.outer(E,ts+u))
    other=before.copy()
    other[0]*=-1
    other=(W*np.exp(-1j*O*u))@(W.T@other)
    y=(after*axis[1].conj()+other*axis[0].conj())/np.sqrt(2)
    y[0]=(after[0]*axis[0].conj()+other[0]*axis[1].conj())/np.sqrt(2)
    p=np.sum(abs(y)**2,axis=0)
    miss=abs(after[0])**2
    x,w=leggauss(k)
    pcontact=np.zeros(len(ts))
    for r,b in zip((1+x)*u/2,w/2):
        f=(V[:2]*V[0])@np.exp(-1j*np.outer(E,ts+r))
        pcontact+=b*np.sum(abs(f)**2,axis=0)
    expected=float(d==.25)
    factor=u*np.sqrt(1+np.sin(2*d*u)/(2*d*u))
    bound=(np.sqrt(miss)+factor*np.sqrt(pcontact))**2
    upper=(np.sqrt(miss+.009)+factor*np.sqrt(pcontact+.009))**2
    assert max(abs(p-expected)-bound)<1.e-8
    return [dict(n=n,a=a,d=d,t=t,p=x,wrong=abs(x-expected),source_end=s,contact=c,
                 upper=b,experimental_upper=min(1.,z)) for t,x,s,c,b,z in zip(ts,p,miss,pcontact,bound,upper)]
steps=[];rows=[]
for a in [.5,1.5]:
    for d in [.25,1.25]:
        for n in [12,36,80,160]:
            observed,avg=full(n,a,d,20.)
            for k in [3,8,24,48]:
                r=calc(n,a,d,np.array([20.]),k)[0]
                steps.append(dict(**r,nodes=k,explicit=observed,avg_check=avg,defect=abs(r["p"]-observed)))
            assert abs(observed-r["p"])<1.e-8 and abs(avg-r['contact'])<1.e-8
            assert abs(steps[-1]['contact']-steps[-2]['contact'])<1.e-8
        assert abs(steps[-1]['p']-steps[-5]['p'])<1.e-8
        for n in [12,160]:
            rows+=calc(n,a,d,np.arange(0.,50.25,.25),24)
pair=[]
for d in [.25,1.25]:
    p,avg=full(2,0.,d,np.pi/2)
    pair.append(dict(d=d,pulse_time=np.pi/2,initial_source=0,final_unpulsed_source=0,
                     contact=avg,actual=p,isolated_prediction=int(d==.25)))
save("after-pair",pair)
save("after-data",rows)
save("after-steps",steps)
fig,(a,b)=figure('after','Reading the memory without switching off the coupling',size=(10.3,3.85))
for d,col in [(.25,blue),(1.25,orange)]:
    r=[x for x in rows if x['n']==160 and x['d']==d and x['a']==.5]
    a.plot([x['t'] for x in r],[x['p'] for x in r],color=col,label=f'Gap {d:g}')
a.set(xlabel='Time before the pulse',ylabel='Reference probability',title='Equal propagation before the pulse')
a.legend(fontsize=8,loc='center right')
for n,h,col,label in [(160,.5,blue,'Long line'),(12,.5,orange,'Reflection'),(160,1.5,green,'Trapping')]:
    r=[x for x in rows if x['n']==n and x['d']==.25 and x['a']==h]
    b.plot([x['t'] for x in r],[min(1,x['upper']) for x in r],color=col,label=label)
b.set(xlabel='Time before the pulse',ylabel='Upper bound on error',title='Using only unpulsed observations')
b.legend(fontsize=8,loc='center right')
finish(fig,'after')
print(steps[15],steps[31])
