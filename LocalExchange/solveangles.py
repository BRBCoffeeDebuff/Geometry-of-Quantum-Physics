"""Invert only reference phases and known gains. Input and inverse use different integration methods."""
from common import np,save,figure,finish,blue,orange,green,gray
from phaseorder import adaptive,propagate
name='solveangles'
def ref(z):return np.angle(z*z[...,-1:].conj())
def normalize(z,p):
    a=-z.max(1);b=(1/(1+p)-z).min(1)
    for k in range(60):
        h=(a+b)*.5
        r=np.maximum(z+h[:,None],0)
        less=(p*r/(1-r)).sum(1)<1
        a=np.where(less,h,a);b=np.where(less,b,h)
    return np.maximum(z+((a+b)*.5)[:,None],0)
def shares(p,d):return p*d/(1-d)
def model(p,d,T,n):return ref(propagate(p,shares(p,d),T,n)[:,1:])
def recover(p,obs,T,initial,n):
    # No hidden input used, all calculations simultaneous across the cases.
    hist=[];d=initial.copy()
    hit=np.zeros(len(p),int)
    for k in range(500):
        b=model(p,d,T,n)
        z=normalize(d+(2/T)*(b-obs),p)
        step=np.ptp(z-d,axis=1)
        hist.append((d.copy(),step,np.ptp(b-obs,axis=1)))
        new=(hit==0)&(step<1.e-10)
        hit[new]=k+1
        if np.all(hit):break
        d=np.where((hit==0)[:,None],z,d)
    return d,hist,hit
def test():
    rng=np.random.default_rng(8724)
    rows=[];traces=[];pairs=[];plots=[]
    for m in [2,3,8,16]:
        for T in ([1,4,8] if m==2 else [1,4]):
            n=8
            p=list(rng.dirichlet(np.ones(m),n));x=list(rng.dirichlet(np.ones(m),n))
            tags=['random'+str(k) for k in range(n)]
            x[0]=np.eye(m)[-1];tags[0]='vertex'
            x[1]=p[1].copy();tags[1]='tie'
            p[2]=np.r_[1.e-5,np.full(m-1,(1-1.e-5)/(m-1))];tags[2]='weak'
            if m==3:
                a=.3526330209155
                x+= [np.array([.2,a,.8-a]),np.array([a,.2,.8-a])]
                p+= [np.array([.3,.3,.4])]*2;tags+=['first','swap']
            if T==8:
                p[4]=np.array([.7,.3]);x[4]=np.array([.01,.99]);tags[4]='wrap'
            p=np.array(p);x=np.array(x);n=len(p)
            truth=np.array([ref(adaptive(u,v,T,np.zeros(m))[1:]) for u,v in zip(p,x)])
            assert np.max(abs(truth[:,-1]))<1.e-12
            noise=rng.uniform(-.001,.001,truth.shape);noise[:,-1]=0
            labels=[];data=[];starts=[]
            for tag in ['balanced','vertex','random','noise','mask']:
                labels.extend([tag]*n)
                obs=truth.copy()
                if tag=='noise':obs+=noise
                if tag=='mask':obs[:,0]=np.angle(np.exp(1j*(obs[:,0]-.65)))
                data.append(obs)
                x0=p.copy()
                if tag=='vertex':x0=np.broadcast_to(np.eye(m)[0],p.shape)
                if tag=='random':x0=rng.dirichlet(np.ones(m),n)
                starts.append(x0/(x0+p))
            P=np.tile(p,(len(data),1));X=np.tile(x,(len(data),1));D=X/(X+P)
            inp=np.concatenate(data);start=np.concatenate(starts)
            d,hist,it=recover(P,inp,T,start,T*96)
            fitted=shares(P,d)
            drift=np.max(abs(fitted.sum(1)-1))
            assert drift<1.e-8
            residual=np.ptp(model(P,d,T,T*192)-inp,axis=1)
            refinemax=np.max(abs(model(P,d,T,T*192)-model(P,d,T,T*96)),axis=1)
            for j,label in enumerate(labels):
                tag=tags[j%n];loss=max(abs(fitted[j]-X[j]))
                noerr=label in ['balanced','vertex','random']
                if T<=4 and noerr:assert loss<1.e-6 and it[j]>0,(m,T,label,tag,loss)
                budget=(residual[j]+.002)/(.23*T)
                cert=np.diff(np.sort(d[j])[:2])[0]>budget
                direct=np.diff(np.sort(inp[j])[-2:])[0]>.002
                ok=(np.argmin(d[j])==np.argmin(D[j])) and tag!='tie'
                if T<=4 and label=='noise':
                    assert max(abs(D[j]-d[j]))<=budget+1.e-7
                    if cert:assert ok
                    if direct:assert np.argmax(inp[j])==np.argmin(D[j]) and tag!='tie'
                rows.append(dict(m=m,T=T,case=tag,mode=label,steps=it[j],share_error=loss,
                    freq_error=max(abs(d[j]-D[j])),phase_residual=residual[j],refinement=refinemax[j],
                    norm_error=abs(fitted[j].sum()-1),radius=budget,cert=int(cert),direct=int(direct),correct=int(ok)))
                if m==3 and T==4 and tag in ['first','swap']:
                    pairs.append(dict(tag=tag,mode=label,b1=inp[j,0],b2=inp[j,1],x1=fitted[j,0],
                                      x2=fitted[j,1],x3=fitted[j,2],steps=it[j],error=loss))
                    if noerr or label=='noise':
                        a=[]
                        for k,(r,step,gap) in enumerate(hist[:it[j]]):
                            y=shares(P[j],r[j])
                            delta=max(abs(y-X[j]));a.append(delta)
                            traces.append(dict(tag=tag,mode=label,k=k,step=step[j],residual=gap[j],
                                         x1=y[0],x2=y[1],x3=y[2],error=delta))
                        if tag=='first':plots.append((label,a))
    save(name+'-data',pairs);save(name+'-trials',rows);save(name+'-history',traces)
    fig,(a,b)=figure(name,'Recovering shares using relative angles alone',(11.3,4.35))
    for col,(label,z) in zip([blue,orange,green,gray],plots):
        a.semilogy(np.arange(len(z)),np.maximum(z,1.e-13),marker='o',lw=1.6,color=col,label=label.capitalize())
    a.set(xlabel='Iteration',ylabel='Maximum share error',title='First of the two equal-power launches')
    a.legend(fontsize=8)
    for k,(label,col) in enumerate([('balanced',blue),('noise',orange),('mask',gray)]):
        vals=[t['share_error'] for t in rows if t['T']<=4 and t['mode']==label]
        b.semilogx(np.maximum(np.sort(vals),1.e-12),np.arange(1,len(vals)+1)/len(vals),
                   lw=2,label=['Calibrated','Angle noise','Offset missed'][k],color=col)
    b.set(xlabel='Maximum share error, floor at 10⁻¹²',ylabel='Cumulative fraction',title='Checks at durations 1 and 4')
    b.legend(fontsize=8);finish(fig,name)
if __name__=='__main__':test()
