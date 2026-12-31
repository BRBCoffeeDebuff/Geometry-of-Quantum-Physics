"""Compare equal ray distances with the phase of a closed triangle."""
from scipy.integrate import solve_ivp
from scipy.linalg import expm
from common import np,save,figure,finish,blue,orange

rows,tests=[],[]
times=np.linspace(0,2*np.pi,129)
v=np.eye(4)[0].astype(complex)


def test(tag,a,shift=0.,broken=False):
    r=a*(1-a)
    q=np.array([0.,1.,1/(1-2*r),2.])
    histories=[]
    for rev in (False,True):
        law=np.convolve([a,1-a],[1-a,a] if rev else [a,1-a])
        f=np.arange(3.)
        basis=np.linalg.qr(np.sqrt(law[:,None])*np.vander(f,3,increasing=True))[0]
        block=basis.T@(f[:,None]*basis)
        assert abs(block[0,2])<1e-14
        block[0,2]=block[2,0]=0
        ix=[0,1,2 if rev and not broken else 3]
        H=shift*np.eye(4)
        H[np.ix_(ix,ix)]+=block
        assert max(abs(q[:,None]-q)[abs(H)>0])==1.
        y=np.array([expm(-1j*t*H)@v for t in times])
        p=abs(y)**2
        mean=p@q
        power=np.einsum('ij,jk,ik->i',y.conj(),1j*(H@np.diag(q)-np.diag(q)@H),y).real
        c=y[:,0]
        tri=c[32]**2*c[64].conj()
        error=[]
        for tol in [1e-6,1e-12]:
            ode=solve_ivp(lambda t,x:-1j*H@x,(0,times[-1]),v,method="DOP853",
                          t_eval=times,rtol=tol,atol=tol*.01)
            error.append(abs(ode.y.T-y).max())
        expect=np.exp(-1j*times[:,None]*(f+shift))@law
        last=abs(1-np.exp(-1j*times))**4/(np.array([1.,4.,1.])@(1/law))
        upper=p[:,1]+2*p[:,ix[2]]
        residual=max(error[-1],abs(expect-c).max(),abs(last-p[:,ix[2]]).max())
        assert residual<1e-9
        histories.append((abs(y.conj()@y.T),mean,power,upper,np.linalg.eigvalsh(H),tri))
        for i,t in enumerate(times):
            if tag=="primary":
                rows.append(dict(t_pi=t/np.pi,contact="B" if rev else "A",
                             return_prob=p[i,0],one=p[i,1],fractional=p[i,2],two=p[i,3],
                             mean=mean[i],power=power[i],ceiling=upper[i]))
        tests.append(dict(case=tag,contact="B" if rev else "A",factor=a,shift=shift,
                   last_energy=q[ix[2]],p_last_pi=p[64,ix[2]],mean_pi=mean[64],
                   gap_pi=upper[64]-mean[64],triangle_real=tri.real,triangle_imag=tri.imag,
                   coarse=error[0],overall=residual))
    A,B=histories
    assert max(abs(A[i]-B[i]).max() for i in (0,4))<1e-10
    if broken:
        assert abs(A[1]-B[1]).max()>.1
    else:
        assert max(abs(A[i]-B[i]).max() for i in (1,2))<1e-10
        assert abs(A[5]-B[5])>.001 and B[3][64]-B[1][64]>.1
    return np.array([A[5],B[5]])


base=test("primary",.8)
test("held",.7)
test("held2",.91)
test("broken",.8,broken=True)
assert max(abs(test("shift",.8,1.17)-base))<1e-10
save("angles-data",rows)
save("angles-tests",tests)
print(tests[0],tests[1])
fig,(a,b)=figure("angles","The same distances and mean, two different energy limits")
for device,col,style in [("A",blue,"-"),("B",orange,"--")]:
    d=[r for r in rows if r["contact"]==device]
    a.plot(times/np.pi,[r["return_prob"] for r in d],style,lw=2.1,color=col,label=device)
    b.plot(times/np.pi,[r["ceiling"] for r in d],style,lw=2.1,color=col,
           label="A ceiling and both means" if device=="A" else "B ceiling")
for ax in (a,b):
    ax.set_xlabel("Time difference / π" if ax is a else "Time / π")
    ax.legend(fontsize=9,loc="lower left" if ax is a else "upper right")
a.set_ylim(-.2,1.05)
b.set_ylim(-.05,2.4)
a.set_ylabel("Squared overlap")
b.set_ylabel("Energy / step")
finish(fig,"angles")
