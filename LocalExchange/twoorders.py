"""Length and duration are different limits. Direct unitary iteration versus finite series."""
from common import np,save,figure,finish,blue,orange,green,gray
from sweepagain import op,slices
name='twoorders'
def direct(U,n,h=-1):
    A=U.copy();A[:,1:]*=h;A[1:]*=h
    V=U.conj().T;v=np.zeros(len(U),complex);v[0]=1;out=[]
    for _ in range(n):
        mid=A@v
        out.append(abs(mid[1:])**2-abs(v[1:])**2)
        v=V@mid
    return np.array(out)
def timeavg(U,n):
    u=abs(U[1:,0])**2;r=abs(U[0,1:])**2
    c=abs(U[0,0]);s=np.linalg.norm(U[1:,0])
    if c==0 or s==0:return np.tile(u,(len(n),1)),u,np.zeros_like(n,dtype=float)
    a=np.arctan2(s,c);F=u/u.sum();B=r/r.sum();k=2*n*a
    g=np.sin(k)/(2*n*np.sin(2*a))
    z=np.outer(.5-g*np.cos(k),F)-np.outer(.5-g*np.cos(k-2*a),B)
    return z,(F-B)/2,np.minimum(1,1/(2*n*np.sin(2*a)))*(F[0]+B[0])
def test():
    n=np.arange(1,4097);rows=[];tests=[];curves={}
    cases=[('primary',.10,32),('tie',.7,32),('opposite',.9,32),('short',.1,4)]+[
           ('sweep'+str(k),.1,k) for k in [64,128,256,512]]+[
           ('perfect',0,0),('off',0,0),('no_phase',.1,32),('new',.1,32)]
    for tag,x,T in cases:
        coarse=fine=0.
        if T:
            raw=op(.7,x,T,rtol=2.e-13)
            coarse,fine=[np.max(abs(abs(slices(.7,x,T,int(T*m),1))**2-abs(raw)**2)) for m in [8,16]]
            assert fine<1.e-5,(tag,fine)
        elif tag=='off':raw=np.eye(3,dtype=complex)
        else:raw=np.eye(3,dtype=complex)[:,[1,2,0]]
        L,_,R=np.linalg.svd(raw);U=L@R
        correction=np.max(abs(raw-U))
        assert correction<1.e-8
        y=direct(U,len(n),1 if tag=='no_phase' else -1)
        if tag=='new':y[:]=y[0]
        means=np.cumsum(y,axis=0)/n[:,None]
        expect,lim,pen=timeavg(U,n)
        err=abs(means-expect)
        if tag not in ['no_phase','new']:
            assert np.max(err)<1.e-6,(tag,np.max(err))
            assert np.all(abs(means[:,0]-lim[0])<=pen+1.e-6)
        q=sum(y[0]);ret=abs(U[0,0])**2
        curves[tag]=(means,lim)
        neg=np.flatnonzero(y.sum(1)<-1.e-9)
        tests.append(dict(tag=tag,T=T,x=x,first=q,remainder=ret,first_negative=neg[0]+1 if len(neg) else 0,
                 long1=lim[0],long2=lim[1],mean256=means[255,0],total256=sum(means[255]),budget256=pen[255],
                 mean4096=means[-1,0],total4096=sum(means[-1]),maxerror=err.max(),
                 coarse=coarse,refined=fine,polar=correction))
        for k in [1,2,4,8,16,32,64,128,256,512,1024,2048,4096]:
            i=k-1
            rows.append(dict(tag=tag,cycles=k,port1=means[i,0],port2=means[i,1],total=sum(means[i]),
                       prediction1=expect[i,0],limit1=lim[0],limit2=lim[1],bound1=pen[i],maxgap=max(err[i])))
    save(name+'-data',rows);save(name+'-trials',tests)
    fig,(a,b)=figure(name,'Slow sweeps can hide a reversal for many cycles',(11.7,4.45))
    for tag,col in zip(['primary','sweep64','sweep128','sweep512'],[blue,orange,green,gray]):
        m,L=curves[tag]
        a.plot(n,m.sum(1),color=col,label='T = '+('32' if tag=='primary' else tag[5:]))
    a.axhline(0,color=gray,lw=.6)
    a.set(xscale='log',xlabel='Cycles with retained wave',ylabel='Mean total / N',ylim=(-.55,1.12),
          title='Same launch, different sweep durations');a.legend(loc='lower center',fontsize=8,ncol=4)
    m,L=curves['primary']
    for k,col in enumerate([blue,orange]):
        b.plot(n,m[:,k],color=col,label='Port '+str(k+1))
        b.axhline(L[k],color=col,ls='--',lw=1)
    b.plot(n,m.sum(1),color=green,label='Sum')
    b.axhline(0,color=gray,lw=.6)
    b.set(xscale='log',xlabel='Cycles with retained wave',ylabel='Mean signed change / N',
          title='At T = 32 the detectors exchange action',ylim=(-.72,1.08))
    b.legend(loc='lower left',fontsize=8,ncol=3);finish(fig,name)
if __name__=='__main__':test()
