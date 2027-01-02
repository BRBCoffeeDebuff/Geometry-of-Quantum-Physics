"""Drive one fixed dispersive coupling. Split rotations and simultaneous propagation."""
from common import np,save,figure,finish,blue,orange,green,gray
tau=2*np.pi
name='fixedaxis'

def desired(case,j):
    if case=='grouped':return .83225*(j==0)+.55375*(j==1)
    if case=='unit':return 1.*(j==0)
    return np.full(j.shape,.5)

def polynomials(case,M,oversample):
    # Prescribe the transition amplitude explicitly, choose the outer survival factor.
    if case=='flat':
        a=np.zeros(M,complex);a[0]=2**-.5
        return a,a.copy()
    k=np.arange(M)
    b=np.ones(M,complex)/M
    if case=='grouped':
        b*=np.sqrt(.83225)+1j*np.sqrt(.55375)*np.exp(-1j*tau*(k-(M-1)/2)/M)
    n=oversample*M
    p=1-abs(np.fft.ifft(b,n)*n)**2
    if case=='unit':
        # Remove |1-z|^2 analytically at the single zero.
        p[0]=(M*M-1)/12
        p[1:]/=(2*np.sin(np.pi*np.arange(1,n)/n))**2
    assert p.min()>0
    f=np.fft.fft(np.log(p))/n
    f[0]*=.5;f[n//2:]=0
    a=(np.fft.fft(np.exp(n*np.fft.ifft(f)))/n)[:M]
    if case=='unit':a[1:]-=a[:-1].copy()
    return a,b

def pulses(case,M,oversample=256):
    a,b=polynomials(case,M,oversample)
    angles=[]
    for k in range(M):
        r=b[0]/a[0]
        c=1/np.sqrt(1+abs(r)**2)
        s=c*r
        angles.append(np.arctan(abs(r))*r/abs(r) if r!=0 else 0j)
        a,b=(c*a+s.conjugate()*b)[:-1],(-s*a+c*b)[1:]
    return np.array(angles[::-1])

def propagate(angles,j,split=False,scale=1.):
    h=tau/len(angles)
    a=np.ones(len(j),complex);b=a*0
    d=h*j/2
    for r in scale*angles:
        if split:
            c=np.cos(abs(r));s=r*np.sinc(abs(r)/np.pi)
            a,b=c*a-s.conjugate()*b,np.exp(2j*d)*(s*a+c*b)
        else:
            w=np.sqrt(d*d+abs(r)**2)
            z=np.sinc(w/np.pi)
            c=np.cos(w)-1j*z*d
            a,b=c*a-r.conjugate()*z*b,r*z*a+c.conj()*b
    assert max(abs(abs(a)**2+abs(b)**2-1))<1.e-10
    return abs(b)**2

def run():
    rows=[];trials=[];drives=[]
    for case in ('grouped','unit','flat'):
        for M in (16,32,64,128,256,512,1024):
            r=pulses(case,M)
            dt=tau/M
            change=np.max(abs(r-pulses(case,M,128)))/dt
            energy=float((abs(r)**2).sum()/dt)
            if case=='grouped':
                assert .2205<energy<.415
                if M==256:
                    for k,z in enumerate(r/dt):
                        drives.append(dict(step=k,u_real=z.real,u_imag=z.imag))
            j=np.arange(M+1)
            hard=propagate(r,j,True)
            soft=propagate(r,j)
            bad=propagate(r,j,False,.99)
            error=abs(soft-desired(case,j))
            diff=max(abs(hard-desired(case,j%M)))
            assert diff<1.e-7
            if case=='grouped' and M==1024:assert max(error[:13])<.001
            rows.append(dict(case=case,M=M,energy=energy,peak=max(abs(r))/dt,
                      log_cost=-2*np.log(np.cos(abs(r))).sum()/dt,
                      mesh_change=change,hard_error=diff,error_12=max(error[:13]),
                      error_quarter=max(error[:M//4+1]),error_full=max(error),
                      wrong_12=max(abs(bad[:13]-desired(case,j[:13])))))
            for k in [0,1,2,3,6,12,M//2,M-1,M]:
                trials.append(dict(case=case,M=M,j=k,want=desired(case,j)[k],
                                   hard=hard[k],actual=soft[k],weak=bad[k]))
    save(name+'-data',rows);save(name+'-trials',trials);save(name+'-drive',drives)
    fig,(a,b)=figure(name,'A fixed coupling with a simultaneous drive',(10.6,3.8))
    t=(np.arange(256)+.5)*tau/256
    for k,col,label in [('u_real',blue,'Real component'),('u_imag',orange,'Imaginary component')]:
        a.plot(t,[v[k] for v in drives],color=col,label=label)
    a.set(title='One approximation for the early detector',xlabel='Time in units of inverse detuning',ylabel='Transverse drive')
    a.axhline(0,color=gray,lw=.7,ls=':')
    a.legend(fontsize=8)
    for case,col,label in [('grouped',blue,'Early detector'),('unit',green,'Flip only on vacuum'),('flat',orange,'Half flip everywhere')]:
        d=[r for r in rows if r['case']==case]
        b.loglog([r['M'] for r in d],[r['energy'] for r in d],'o-',ms=4,label=label,color=col)
    b.set(title='Which designs have bounded cost?',xlabel='Equal time intervals per turn',ylabel='Integrated squared drive')
    b.legend(fontsize=8)
    finish(fig,name)

if __name__=='__main__':run()
