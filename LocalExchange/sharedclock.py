"""One unknown angle versus four local angles. Direct field propagation."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
name='sharedclock'
rng=np.random.default_rng(78014)
pi=np.pi
# Two digits name the settings from the CEG list. Guard rows in the seven bases.
ray={'15':[0,0,1,0],'13':[1,1,0,0],'17':[1,-1,0,0],
     '25':[0,1,0,0],'28':[1,0,1,0],'24':[1,0,-1,0],
     '34':[1,-1,1,-1],'37':[0,0,1,1],'48':[0,1,0,-1],'78':[1,1,-1,1]}
guard={'12':[0,0,0,1],'36':[1,-1,-1,1],'46':[1,1,1,1],
       '59':[1,0,0,1],'56':[1,0,0,-1],'79':[1,1,1,-1],'89':[-1,1,1,1]}
V='1234578'
psi=np.array([0,1,-1,0])/np.sqrt(2)
def unit(v):return np.array(v)/np.linalg.norm(v)

E=sorted(ray)
L=np.array([s.split() for s in ['13 15 17 12','24 28 25 12','13 34 36 37','24 34 48 46',
       '56 15 25 59','78 79 17 37','78 28 48 89']])
U=np.array([[unit((ray|guard)[e]) for e in line] for line in L])
amp=U@psi
P=amp**2
assert np.max(abs(U@U.transpose(0,2,1)-np.eye(4)))<1e-14

def angles(K):
    tag=np.zeros_like(P)
    for v,line in enumerate(P):
        q=np.where(abs(line-.25)<1e-8)[0]
        if len(q):tag[v,q]=[pi/4,-pi/4]
        else:tag[v,np.where(line>.4)[0]]=[pi/2,-pi/2]
    return tag/K
def read(z,K):
    power=abs(z)**2
    cos=np.cos(K*np.angle(z))
    return np.where(power>.375,cos>=0,(power>.1)&(cos<-1/np.sqrt(2)))
bits=(np.arange(16)[:,None] >> np.arange(4))%2
def counts(flags):
    ids=flags.astype(int)@(1<<np.arange(4))
    return np.bincount(ids,minlength=16)/len(ids)
def bases(v):
    direct=np.zeros(16)
    direct[1<<np.arange(4)]=P[v]
    separate=np.prod(np.where(bits,P[v],1-P[v]),axis=1)
    return direct,separate
def blank(q):
    out=q*.95
    out[0]+=.05
    return out
rows,mesh,samples=[],[],[]
for K in (2,32,65536):
    tag=angles(K)
    for v,key in enumerate(V):
        direct,separate=bases(v)
        shift=tag[v]
        y=(np.exp(1j*shift)[:,None]*U[v])@psi
        assert np.max(abs(abs(y)**2-P[v]))<1e-12
        for cells in [16,256,4096]:
            t=(np.arange(cells)+.371)*2*pi/(K*cells)
            flags=read(np.exp(1j*t[:,None])*y,K)
            q=counts(flags)
            err=np.max(abs(q-direct))
            assert err<1e-10
            mesh.append(dict(K=K,setting=key,cells_in_period=cells,max_error=err,
                max_power_error=np.max(abs(abs(y)**2-P[v])),max_tag_rad=max(abs(shift))))
        bad=counts(read(np.exp(1j*t[:,None])*amp[v],K))
        assert np.max(abs(bad-direct))>.1
        if K==32:
            for i in range(16):
                rows.append(dict(setting=key,ABCD=''.join(map(str,bits[i])),direct=direct[i],
                    synchronised=q[i],separate=separate[i],zero_tags=bad[i],
                    at_95_photon=blank(direct)[i],at_95_wave=blank(q)[i]))
        n=100000
        source=rng.random((n,1))*2*pi
        for case,rotation,target in [('common',0,direct),('private',rng.random((n,4))*2*pi,separate),
                                  ('grid512',rng.integers(512,size=(n,4))*2*pi/512,
                                   direct if K%512==0 else separate)]:
            z=np.exp(1j*(source+rotation))*y
            f=read(z,K)
            r=counts(f)
            err=np.max(abs(r-target))
            assert err<.01
            samples.append(dict(K=K,setting=key,mask=case,n=n,max_record_error=err,
                sole=r[1<<np.arange(4)].sum(),blank=r[0],multi=r[bits.sum(1)>=2].sum()))
save(name+'-data',rows)
save(name+'-mesh',mesh)
save(name+'-samples',samples)

# Count grid hits directly over a full cell translation, using half-open arcs.
controls=[]
M=512
for K in [1,7,32,128,512]:
    g=(np.arange(M)[None,:]+np.arange(256)[:,None]/256)/M
    for test in ['aligned','random']:
        edge=np.sort(rng.random(2*K)) if test=='random' else (
            (np.arange(K)[:,None]+[.125,.625])/M).ravel()
        rate=(np.searchsorted(edge,g,side='right')%2).mean(1)
        spread=np.ptp(rate)
        assert spread<=K/M and (test!='aligned' or spread==K/M)
        controls.append(dict(M=M,K=K,arcs=test,low=min(rate),high=max(rate),spread=spread,bound=K/M))
save(name+'-controls',controls)
def upper(d):
    return (6+max(d,2*d*(1-d),3*d*(1-d)**2))/7
trials=[]
for M in [128,256,512,1024]:
    d=32/M
    n=2048
    cap=upper(d)+.005
    hit=next(k for k in range(n+2) if binom.sf(k-1,n,cap)<=.001)
    trials.append(dict(M=M,K=32,bias=d,protected_null=cap,n=n,threshold=hit,
        risk=binom.sf(hit-1,n,cap),previous=binom.sf(hit-2,n,cap),power=binom.sf(hit-1,n,.945)))
save(name+'-trials',trials)

fig,(a,b)=figure(name,'One random angle can coordinate several receivers',(11.1,3.95))
K=32
x=(np.arange(2048)+.5)/2048
f=read(amp[0]*np.exp(1j*(2*pi*x[:,None]/K+angles(K)[0])),K)
for i,c in enumerate((blue,orange,green)):
    a.fill_between(x,i+.05,i+.8,where=f[:,i],color=c)
a.set(yticks=np.arange(3)+.425,yticklabels=['A   ¼','B   ½','C   ¼'],xlim=(0,1),xticks=np.arange(5)/4,
      xlabel='Fraction of a cycle of the fast response',title='Setting 1   ·   who reports?')
a.invert_yaxis()
for i,t in enumerate(['Common phase','Private grid, resonant','Private angles']):
    s=[row for row in samples if row['K']==65536 and row['mask']==['common','grid512','private'][i]]
    l=0
    for j,(key,c) in enumerate(zip(('sole','multi','blank'),(blue,orange,gray))):
        w=np.mean([r[key] for r in s])
        b.barh(i,w,left=l,color=c,height=.61,label=['One','Several','None'][j] if not i else None)
        if w>.1:b.text(l+w/2,i,f'{w:.1%}',ha='center',va='center',color='white')
        l+=w
b.set(yticks=range(3),yticklabels=['Common','512 phases','Continuous'],xlim=(0,1),
      xlabel='Fraction of all launches',title='Seven settings   ·   65,536 cycles')
b.invert_yaxis()
b.legend(ncol=3,loc='upper center',bbox_to_anchor=(.5,-.2))
finish(fig,name)
