"""Compare integrated action meters and arbitrary unitary circuits with the two-reflection prediction."""
from common import np,save,figure,finish,blue,orange,green,gray
from sweepagain import canonical,sequence
name='twomirrors'
def law(q,j):
    theta=np.arcsin(np.sqrt(np.clip(q,0,1)))
    return np.sin(theta)*np.sin((4*j+1)*theta)
def second(q):return q*(5-20*q+16*q*q)
def random_examples():
    rng=np.random.default_rng(8714);trials=[]
    j=np.arange(12)
    for d in [2,3,4,9]:
        u=rng.normal(size=(200,d,d))+1j*rng.normal(size=(200,d,d))
        U=np.linalg.qr(u)[0]
        for k,q in enumerate([0.,.5,1.]):
            U[k]=np.eye(d)
            U[k,:2,:2]=[[np.sqrt(1-q),-np.sqrt(q)],[np.sqrt(q),np.sqrt(1-q)]]
        v=np.broadcast_to(np.eye(d,dtype=complex)[0],(200,d))
        D=np.pi*np.ones((12,200,d));D[:,:,0]=0.
        errors=rng.uniform(-.001,.001,D.shape);errors[:,:,0]=0.
        a=sequence(U,D,v,12);b=sequence(U,D+errors,v,12)
        y=a[:,:,3*d+1:].sum(-1);z=b[:,:,3*d+1:].sum(-1)
        q=y[:,0]
        bound=np.abs(y-law(q[:,None],j)).max(axis=1)
        drift=abs(z[:,1]-second(z[:,0]))
        assert max(bound)<1.e-9 and max(drift)<.006
        for k in range(len(y)):
            trials.append(dict(dim=d,run=k,first=q[k],next=y[k,1],max_error=bound[k],
                           phase_error=drift[k],recenter_error=abs(q[k]-y[k,1])))
    save(name+'-trials',trials)
def cases():
    points=[];checks=[];records={};pi=np.pi
    for tag,p,x,T,d,scale in [
        ('primary',.7,.7,4,[pi,pi],1),('slow',.7,.7,32,[pi,pi],1),
        ('short',.7,.7,2,[pi,pi],1),('longer',.7,.7,8,[pi,pi],1),
        ('away',.7,.21,4,[pi,pi],1),('different',.26,.81,8,[pi,pi],1),
        ('off',.7,.7,4,[pi,pi],0),('drift',.7,.7,4,[pi-.001,pi+.001],1),
        ('split',.7,.7,4,[0,pi],1),('flat',.7,.7,4,[0,0],1),
        ('inverse',.7,.7,4,[pi,pi],1),('recenter',.7,.7,4,[pi,pi],1)]:
        data=canonical(p,x,T,d,scale,undo=tag=='inverse')
        if tag=='recenter':data=np.repeat(data[:1],12,axis=0)
        j=np.arange(12)
        y=data[:,10:12].sum(-1);q=y[0]
        pred=law(q,j)
        assert abs(second(q)-pred[1])<1.e-9
        err=abs(y-pred)
        if tag not in ['split','flat','drift','recenter']:assert max(err)<1.e-7,(tag,max(err))
        if tag=='drift':assert err[1]<.006
        checks.append(dict(tag=tag,T=T,p=p,x=x,phase1=d[0],phase2=d[1],q=q,
             y2=y[1],residual2=err[1],worst=max(err),min=min(y),max=max(y)))
        for i in j:
            points.append(dict(tag=tag,cycle=i+1,entry=data[i,0],turn=data[i,3],end=data[i,6],
                port1=data[i,10],port2=data[i,11],total=y[i],predicted=pred[i],error=err[i]))
        records[tag]=(q,y)
    save(name+'-data',points);save(name+'-checks',checks)
    fig,(a,b)=figure(name,'One reading sets the rotation',(10.8,4.15))
    x=np.linspace(0,1,501)
    a.axhline(0,color=gray,lw=.8);a.plot(x,second(x),color=blue,label='Reuse at half-turn')
    a.plot(x,x,ls='--',color=gray,label='Recenter')
    for tag in ['short','primary','away','longer','different','slow']:
        q,y=records[tag]
        a.scatter(q,y[1],s=30,color=orange,zorder=4,label='Rotor equations' if tag=='primary' else None)
    a.set(xlabel='First total / N',ylabel='Second total / N',title='A negative reading returns action')
    a.legend(fontsize=8)
    q,y=records['primary']
    b.axhline(0,color=gray,lw=.8);b.plot(j+1,law(q,j),color=blue,label='From first total')
    b.scatter(j+1,y,facecolor='white',edgecolor=orange,label='Integrated torque',zorder=4)
    b.plot(j+1,records['recenter'][1],ls='--',color=gray,label='Recenter')
    b.set(xlabel='Cycle',ylabel='Signed total / N',title=f'70/30 tie, T = 4, first total {q:.4f}',ylim=(-1.2,1.05),
          xticks=[1,3,6,9,12]);b.legend(fontsize=8,loc='lower center',ncol=3)
    finish(fig,name)
if __name__=='__main__':random_examples();cases()
