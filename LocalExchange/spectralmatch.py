"""Three physically attenuated inputs and one marked energy law."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.linalg import expm

name='spectralmatch'
rng=np.random.default_rng(75026)
w=np.array([.25,2.25])
x=np.exp(-w)
u=np.ones(2)/np.sqrt(2)
T=np.pi
diag=np.diag(np.sqrt([.9,.6]))
row=u[None,:]
q=np.array([-np.log(x.mean())])
def check(v,energy,V,input_,width):
    # Diagonalize only the output observable, allowing complex hidden orientations.
    d=len(v)
    lam,U=np.linalg.eigh(energy)
    Z=U.conj().T@V
    assert np.linalg.norm(V,2)<=1.+1.e-10
    diff=v[:,None]-v[None,:]
    F=np.sinc(width*diff/(2*np.pi))
    rho=np.outer(input_,input_.conj())*F
    spectra=[]
    for h in [np.ones(d),np.exp(-v),1-np.exp(-v)]:
        state=rho*np.outer(h,h)
        r=np.diag(Z@state@Z.conj().T).real
        assert min(r)>-1.e-9 and r.sum()<1+1.e-10
        spectra.append(np.maximum(r,0))
    a,b,c=spectra
    y=np.exp(-lam)
    score=-a@(y*(1-y))+b@(1-y)+c@y
    B=expm(-energy)@V-V@np.diag(np.exp(-v))
    independent=np.trace(B@rho@B.conj().T).real
    quant=np.linalg.norm(B,2)**2
    dist=np.linalg.norm(B*input_[None,:])**2
    eig=np.linalg.eigvalsh(F)
    reig=np.linalg.eigvalsh(rho)
    assert abs(independent-score)<1.e-9
    assert eig[0]*dist<=score+1.e-9 and eig[-1]*dist>=score-1.e-9
    assert reig[0]*quant<=score+1.e-9
    return dict(width=width,mark=a.sum(),score=score,diagonal=dist,worst=quant,
                floor=eig[0],frame=reig[0],error=abs(score-independent)),(spectra,y)


samples=[]
laws={}
def write(label,v,e,V,input_,width):
    z,res=check(v,e,V,input_,width)
    samples.append(dict(label=label,**z))
    laws[label]=res
    return z


for a in [0.,.1*T,T]:
    lab=' zero' if a==0 else (' beat' if a==T else ' short')
    for key,e,V in [('right',np.diag(w),diag),('swap',np.diag(w[::-1]),diag),
                    ('coherent',np.diag(q),row),('blind',np.diag(q),np.zeros((1,2)))]:
        z=write(key+lab,w,e,V,u,a)
        if key in ('right','blind') or (key=='coherent' and a==0):
            assert abs(z['score'])<1.e-10
write('missing line',w,np.diag([w[0],1.]),np.eye(2),np.array([1.,0.]),T)
write('polarization',w.repeat(2),np.diag([.25,2.,2.25,.5]),np.eye(4),
      np.array([u[0],0,u[1],0]),T)
for n in [3,4,8,14]:
    z=rng.normal(size=(n*3,n))+1j*rng.normal(size=(n*3,n))
    V=np.linalg.qr(z)[0][:n*2]
    a=rng.normal(size=(n*2,n*2))+1j*rng.normal(size=(n*2,n*2))
    e=a.conj().T@a/(2*n)
    f=np.sort(rng.uniform(.15,3.2,n))
    pulse=rng.normal(size=n)+1j*rng.normal(size=n)
    pulse/=np.linalg.norm(pulse)
    for width in [0.,.5,6.,80.]:
        write('complex '+str(n),f,e,V,pulse,width)
save(name+'-data',samples)
def short(delta):
    v=np.array([.25,.25+delta])
    E=np.diag([*v,2.25])
    V=np.vstack([np.eye(2),np.array([u[0],-u[1]])])/np.sqrt(2)
    return check(v,E,V,u,1.)[0]


tail=[dict(gap=d,**short(d)) for d in np.geomspace(1.e-6,1.,31)]
assert tail[0]['score']<1.e-10 and tail[0]['worst']>.2 and tail[0]['mark']>.49
save(name+'-near',tail)
mesh=[]
for width in [.1*T,T,.67*T]:
    ref=check(w,np.diag(q),row,u,width)[0]
    for n in [2,8,32,128,512,2048]:
        t=width*((np.arange(n)+.5)/n-.5)
        waves=u[:,None]*np.exp(-1j*np.outer(w,t))
        raw=[]
        for h in [np.ones(2),x,1-x]:
            raw.append(np.mean(abs(row@(h[:,None]*waves))**2))
        y=x.mean()
        value=-y*(1-y)*raw[0]+(1-y)*raw[1]+y*raw[2]
        mesh.append(dict(width=width,n=n,exact=ref['score'],value=value,error=abs(value-ref['score'])))
    assert mesh[-1]['error']<1.e-8
save(name+'-mesh',mesh)
tests=[]
N=2**17
cut=.003+np.sqrt((2+1/16)*np.log(1000)/(2*N))
for label in ['right beat','swap beat','coherent beat','coherent zero','coherent short','blind beat',
              'missing line','polarization']:
    rates,y=laws[label]
    vals=np.zeros(20000)
    for p,cost in zip(rates,[-y*(1-y),1-y,y]):
        draws=rng.multinomial(N,np.r_[p,max(0.,1-p.sum())],size=len(vals))
        vals+=draws[:,:-1]@cost/N
    for extra in [0.,.003 if label.startswith('right') else -.003]:
        tests.append(dict(label=label,shift=extra,launches=N,cut=cut,median=np.median(vals+extra),
                    reject=sum(vals+extra>cut),repeats=len(vals)))
save(name+'-trials',tests)
fig,(a,b)=figure(name,'Changing the launch time can expose a false energy match',(11.5,4.25))
t=np.linspace(-.5*T,.5*T,401)
waves=u[:,None]*np.exp(-1j*np.outer(w,t))
at=abs((x.mean()*row-row@np.diag(x))@waves).ravel()**2
a.plot(t/T,at,label='Error at a fixed delay',color=blue,lw=2)
a.axhline(laws['coherent beat'][0][0].sum()*(x[0]-x[1])**2/4,color=orange,
          label='Average over a full beat',ls='--',lw=2)
a.set(xlabel='Launch delay in beat periods',ylabel='Squared mismatch per launch',
      title='At zero delay the errors cancel',ylim=(-.005,.156))
a.legend(loc='upper center',fontsize=8)
xgap=np.array([z['gap'] for z in tail])
for k,col,ls,label in [('score',orange,'-','Measured mismatch in one time unit'),
                     ('worst',blue,'--','Worst input available')]:
    b.loglog(xgap,[z[k] for z in tail],label=label,color=col,ls=ls,lw=2)
b.set(xlabel='Angular frequency separation',ylabel='Squared mismatch',title='A short scan can miss a large error',
      ylim=(1.e-15,10.))
b.legend(loc='lower right',fontsize=8)
finish(fig,name)
