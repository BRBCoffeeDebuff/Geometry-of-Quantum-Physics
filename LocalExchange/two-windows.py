"""Time-window response tests using optical effects and direct pulse projections."""
from common import np,save,figure,finish,blue,orange,green,gray
from scipy.stats import binom
w=.25
rng=np.random.default_rng(614491)
data,controls=[],[]
# Unit modes u, v, and the translated reference z are disjoint.
def reconstruct(Q):
    def read(x):
        return np.vdot(x,Q@x).real
    scans=[read(np.array([1,z,0])/np.sqrt(2)) for z in [1,1j,-1,-1j]]
    c=(scans[0]-scans[2]+1j*(scans[3]-scans[1]))/2
    assert abs(c-Q[0,1])<1.e-9
    return c

for C in [0,.08,.08j]:
    Q=np.array([[.2,C,0],[np.conj(C),.05,0],[0,0,.2]],complex)
    assert min(np.linalg.eigvalsh(Q))>=0 and max(np.linalg.eigvalsh(Q))<=1
    c=reconstruct(Q)
    for coeff in [-.4,-.4j,-c/.2]:
        x=np.array([coeff,1,0])/np.sqrt(1+abs(coeff)**2)
        y=np.array([0,0,x[1]])
        o=np.vdot(x,Q@x).real
        f=w*np.vdot(y,Q@y).real
        assert abs(f-o-(-.2*abs(coeff)**2-2*(np.conj(coeff)*c).real)/(1+abs(coeff)**2))<1.e-9
        controls.append(dict(C_real=c.real,C_imag=c.imag,coef_real=coeff.real,
                     coef_imag=coeff.imag,open=o,delayed=f,gap=f-o))
N=100000
p0,p1=controls[3]["open"],controls[3]["delayed"]
k=np.arange(N+1)
pwr=binom.pmf(k,N,p0+.002)@binom.sf(k+1600,N,p1-.002)
print("direct, delayed, gap, adverse power",p0,p1,p1-p0,pwr)
# Independent family of protected responses Q = integral k(t) |v_t><v_t|.
# Seed v has two separated rectangular lobes. Integrals over each pair of
# translated overlaps are quadratic between knots. Use two Gauss nodes.
W=1/12
T=.75
def projection(h):
    knots={0.,1.,1/3}
    for start in [0,T,W]:
        for delta in [0.,T]:
            for p in [0,W]:
                for q in [0,h]:
                    knot=start+p-delta-q
                    if 0<knot<1: knots.add(knot)
    knots=np.array(sorted(knots))
    a,b=knots[:-1],knots[1:]
    s=((a+b)[:,None]/2+np.array([-1,1])*(b-a)[:,None]/np.sqrt(12)).ravel()
    weight=np.repeat((b-a)/2,2)*np.where(s<1/3,1.5,.375)
    def dot(x,z):
        lo=s+z
        return np.maximum(0,np.minimum(lo+h,x+W)-np.maximum(lo,x))/np.sqrt(W*h)
    return np.array([[[*dot(i,j)] for i in [0,T,W]] for j in [0,T]])*np.sqrt(weight)
for h in [1/96,1/24,1/12,1/6,1/3]:
    L,R=projection(h)
    for phase in [0,*rng.uniform(-np.pi,np.pi,10)]:
        for x in np.linspace(0,.98,50):
            B=np.sqrt(1-x)*L+np.exp(1j*phase)*np.sqrt(x)*R
            Q=B@B.conj().T
            c=reconstruct(Q)
            a,b,f=Q.diagonal().real
            ratio=abs(c)**2/a
            excess=h/2+x*T
            slack=b-w*f
            assert ratio<=slack+1.e-9 and 5*slack/9<=excess+1.e-9
            ev=np.linalg.eigvalsh(Q)
            assert ev[0]>=-1.e-9 and ev[-1]<=1+1.e-9
            # Verify delay contrast on the actual combined profiles.
            z=-c/a
            combined=np.conj(z)*B[0]+B[1]
            assert abs(np.vdot(combined,combined).real-w*f-(slack-ratio))<1.e-9
            if phase==0:
                data.append(dict(width=h,late_weight=x,early=a,late=b,reference=f,cross=c.real,
                                 local_slack=slack,lower=5*ratio/9,excess_mean=excess))
save("two-windows-data",data)
save("two-windows-tests",controls)
fig,(a,b)=figure("two-windows","Interference measures a cost hidden from single flashes",size=(9.9,3.85))
ang=np.linspace(0,2*np.pi,301)
for C,c,l in [(0,green,"Independent powers"),(.08,blue,"Real cross term"),(.08j,orange,"Imaginary cross term")]:
    gap=(-.2*.4**2+.8*(np.exp(-1j*ang)*C).real)/1.16
    a.plot(ang/np.pi,gap,color=c,lw=1.8,label=l)
a.axhline(0,ls=":",color=gray)
a.set(xlabel="Phase of subtraction / π",ylabel="Delayed minus open probability",title="Ordering fails above zero",ylim=(-.13,.043))
a.legend(fontsize=8,loc="lower center",ncol=2)
a.set_ylim(-.134,.043)
for h,c,l in [(1/24,green,"1/24"),(1/12,blue,"1/12"),(1/6,orange,"1/6")]:
    group=[r for r in data if r["width"]==h]
    b.plot([r["excess_mean"] for r in group],[r["lower"] for r in group],
           color=c,lw=1.8,label="Lobe width "+l)
b.set(xlabel="Actual excess lag / maximum delay",ylabel="Certified minimum / maximum delay",title="Cost for protected waveforms")
b.legend(fontsize=8)
finish(fig,"two-windows")
