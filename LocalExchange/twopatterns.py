"""Test two intensity profiles of a central probe. The full evolutions never use the two-state prediction."""
from common import np,save,figure,finish,blue,orange,green,gray
from sweepagain import op,canonical,sequence,slices
name='twopatterns'
def predict(u,r,cmd):
    q=np.clip(sum(u),0,1)
    if q==0:return np.zeros((len(cmd),len(u)))
    c=np.sqrt(1-q);s=np.sqrt(q);R=np.array([[c,s],[s,-c]])
    h=np.array([1.,0.]);pred=[]
    for t in cmd:
        D=np.array([1,np.exp(1j*t)])
        turn=D*(R@(D.conj()*h))
        pred.append((u*abs(turn[1])**2-r*abs(h[1])**2)/q)
        h=R@turn
    return np.array(pred)
def full(U,cmd,split=False):
    n=len(cmd);d=len(U);ang=np.outer(cmd,np.r_[0,np.ones(d-1)])
    if split:ang[:,1]=0.
    return sequence(U,ang,np.eye(d,dtype=complex)[0],n)[:,3*d+1:]
def profiles(U):return abs(U[1:,0])**2,abs(U[0,1:])**2
def generate():
    rows=[];checks=[];j=np.arange(12);pi=np.pi;curves={}
    def check(tag,U,cmd,y,fine=0.,coarse=0.,broken=False):
        u,r=profiles(U);z=predict(u,r,cmd)
        wrong=np.outer(y.sum(1),u/sum(u)) if sum(u)>0 else z
        error=np.max(abs(z-y))
        if not broken:assert error<1.e-7 and fine<1.e-5,(tag,error,fine)
        if cmd[0]==pi and cmd[1]==pi:
            assert np.max(abs((3-4*sum(u))**2*u-4*(1-sum(u))*r-z[1]))<1.e-9
        curves[tag]=(u,r,y,wrong)
        checks.append(dict(tag=tag,first=sum(u),u1=u[0],r1=r[0],port1=y[1,0],
                  second_miss=abs(y[1,0]-wrong[1,0]),worst_single=np.max(abs(y-wrong)),
                  both=error,slices8=coarse,slices16=fine))
        for k in j:
            rows.append(dict(tag=tag,cycle=k+1,command=cmd[k],total=sum(y[k]),
                       y1=y[k,0],y2=y[k,1],pred1=z[k,0],pred2=z[k,1],single1=wrong[k,0]))
    R=np.array([[1,1,0],[1,-1,0],[0,0,np.sqrt(2)]])/np.sqrt(2)
    for tag,U in [('same',R),('exchange',R[:,[0,2,1]])]:
        cmd=np.repeat(pi,12);check(tag,U,cmd,full(U,cmd))
    for tag,p,x,T,t in [('primary',.7,.1,5,pi),('tie',.7,.7,5,pi),('slow',.7,.1,32,pi),
                         ('balanced',.5,.8,8,1.1),('quarter',.7,.21,16,pi/2),('zero',.7,.1,5,0.)]:
        U=op(p,x,T);cmd=np.repeat(t,12)
        y=canonical(p,x,T,[t,t])[:,10:12]
        errors=[np.max(abs(full(slices(p,x,T,int(k*T),1),cmd)-y)) for k in [8,16]]
        check(tag,U,cmd,y,errors[1],errors[0])
    rng=np.random.default_rng(8715);trials=[]
    for d in [3,4,9]:
        for i in range(128):
            U=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
            cmd=rng.uniform(-np.pi,np.pi,12);u,r=profiles(U);z=predict(u,r,cmd)
            y=full(U,cmd);bad=full(U,cmd,True)
            err=np.max(abs(z-y));assert err<1.e-9
            trials.append(dict(dim=d,trial=i,max_error=err,split=np.max(abs(z-bad)),
                    single=np.max(abs(y-np.outer(y.sum(1),u/sum(u))))))
            if d==3 and not i:
                check('vary',U,cmd,y);check('separate',U,cmd,bad,broken=True)
    save(name+'-trials',trials);save(name+'-data',rows);save(name+'-checks',checks)
    fig,(a,b)=figure(name,'The same first split can hide a different return',(11.35,4.3))
    xx=np.arange(4)
    for c,key,label,sign in [(blue,'same','First device',-1),(orange,'exchange','Swap inputs',1)]:
        u,r,y,w=curves[key]
        a.bar(xx+.17*sign,np.r_[u,y[1]],width=.34,label=label,color=c)
    a.set(xticks=xx,xticklabels=['1st, port 1','1st, port 2','2nd, port 1','2nd, port 2'],
          ylabel='Change / N',title='Two arrangements of three modes',ylim=(-1.12,.89))
    a.axhline(0,color=gray,lw=.6);a.legend(fontsize=8,ncol=2)
    u,r,y,w=curves['slow']
    b.plot(j+1,w[:,0],ls='--',color=gray,label='One pattern')
    b.plot(j+1,predict(u,r,np.repeat(pi,12))[:,0],color=blue,label='Both patterns')
    b.scatter(j+1,y[:,0],facecolor='white',edgecolor=orange,label='Rotor',zorder=4)
    b.set(xlabel='Cycle',ylabel='Port 1 change / N',title='Held-out sweep at X = 0.10, T = 32',
          xticks=[1,3,6,9,12],ylim=(-1.1,1.25));b.legend(fontsize=8,ncol=3,loc='upper center')
    finish(fig,name)
if __name__=='__main__':generate()
