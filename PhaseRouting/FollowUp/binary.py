"""Independent Test A. Store all three populations per trial, including misses."""
import csv, gzip
from model import np,evolve,direct
from scipy.optimize import brentq

def mass(p,b):
    # |d1-d2| <= b. Endpoints included, even if b exceeds the range.
    def diff(x): return x/(x+p)-(1-x)/(2-x-p)
    def inv(y):
        if y<=diff(0): return 0.
        if y>=diff(1): return 1.
        return brentq(lambda x:diff(x)-y,0,1,xtol=1e-15)
    return inv(b)-inv(-b)

def write(name,rows):
    with open(name+'.csv','w') as f:
        w=csv.DictWriter(f,rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def run():
    summary=[]; checks=[]
    with gzip.GzipFile('joint.csv.gz','wb',mtime=0) as fp:
        fp.write(b'p,T,n,X,q0,q1,q2\n')
        for p,T in [(.7,t) for t in (1,8,16,32,128,512,2048)]+[(.17,96)]:
            for n in [3200,6400,12800]:
                x=(np.arange(n)+.5)/n
                q=evolve(x,T,p)
                c,a,b=q.T
                for i in range(n):
                    fp.write(f'{p},{T},{n},{x[i]:.15g},{c[i]:.15g},{a[i]:.15g},{b[i]:.15g}\n'.encode())
                high=np.maximum(a,b)
                low=np.minimum(a,b)
                target=np.where(x<p,a,b)
                event=high<=.75
                both=low>=.2
                # Only now compare with hidden scores or analytic bounds.
                delta=abs(x/(x+p)-(1-x)/(2-x-p))
                dcap=np.sin(np.minimum(np.pi/2,T*delta))
                assert (abs(a-b)<=dcap+1e-8).all()
                summary.append(dict(p=p,T=T,n=n,original=p*(1-p)/T,
                    angular=mass(p,np.pi/(6*T)),M75=event.mean(),hidden75=(target<=.75).mean(),
                    count=int(event.sum()),both20=both.mean(),M75_both20=(both&event).mean(),
                    M75_center_gt05=(event&(c>.05)).mean(),wrong_gt75=((~event)&(target<=.75)).mean(),
                    max_center=c.max(),mean_center=c.mean(),mean1=a.mean(),mean2=b.mean(),
                    margin75=min(abs(high-.75)),margin20=min(abs(low-.2)),
                    norm_error=max(abs(q.sum(1)-1))))
            print(summary[-1],flush=True)
            xx=np.r_[np.linspace(0,1,29),p,p+np.array([-1,1])*p*(1-p)/T]
            qq=evolve(xx,T,p)
            half=evolve(xx,T,p,step=min(.4,T/80))
            swap=evolve(1-xx,T,1-p)[:,[0,2,1]]
            oracle=direct(p,T,p)[0]
            checks.append(dict(T=T,p=p,refine=np.max(abs(qq-half)),exchange=np.max(abs(qq-swap)),
                direct_tie=max(abs(oracle-qq[29])),center_tie=qq[29,0]))
            assert max(list(checks[-1].values())[2:-1])<1e-7
            write('summary',summary)
            write('checks',checks)
    controls=[]
    for x,T,p in [(.7,32,.7),(.697,128,.7),(.21,32,.7),(.14,96,.17)]:
        for kind,kw in [('zero',{}),('pi',dict(offset=(0,np.pi))),('other',dict(offset=(.35,2.61))),
                   ('inverse',dict(offset=(.35,2.61),undo=True)),('off',dict(links=0)),
                   ('skew',dict(angle=.2,offset=(0,np.pi))),
                   ('loss',dict(loss=.01,offset=(0,np.pi))),('loss0',dict(loss=.01))]:
            q,g,C=direct(x,T,p,**kw)
            if kind not in ('loss','loss0','off','skew'):
                assert max(abs(q-evolve(x,T,p)[0]))<1e-7
            pred=abs(q[0]+np.exp(1j*np.array(kw.get('offset',(0.,0.))))@q[1:])**2
            if kind=='inverse':
                assert abs(C-1)<1e-8 and max(abs(g))<1e-8
            elif not kw.get('loss'):
                assert abs(C-pred)<1e-8 and max(abs(g-q[1:]))<1e-8
            controls.append(dict(p=p,T=T,X=x,control=kind,q0=q[0],q1=q[1],q2=q[2],
                gain1=g[0],gain2=g[1],column_return=C,ideal_reset_formula=pred))
    write('controls',controls)
if __name__=='__main__': run()
