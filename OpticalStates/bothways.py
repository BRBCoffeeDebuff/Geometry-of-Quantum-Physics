"""46M. Opposite local phase versus an orthogonal input."""
from math import sqrt,pi,sin,cos
import numpy as np
from scipy.linalg import expm
from scipy.stats import wasserstein_distance
from threechecks import p,a,u,rate,rotate
from common import save


def limits(e):
    s=sqrt(e)
    eta=sqrt(2)*s+e
    r=sqrt(2)*eta
    B=(1+2*sqrt(2))*r+4*eta
    h=2*B/pi
    imag=B/2+1.5*sqrt(s*B)
    law=h+sqrt(h*h+(h+sqrt(2)*s)**2+imag**2)
    return B,min(1.,2*h),min(1.,law),min(1.,2*sqrt(2)*s)


def four(V,W,x):
    return [rate(V,W,x,a,a,0.),rate(V,W,x,p,p,0.),rate(V,W,x,p,u,pi/2),
                  rate(V,W,x,p,u.conj(),-pi/2)]


def rotate_case(v,phase):
    w=sin(v)*np.exp(1j*phase)
    return np.array([[cos(v),-w],[w.conjugate(),cos(v)]],complex)


def tilt():
    rows=[]
    for t in np.geomspace(1.e-5,.32,125):
        V=rotate(t)
        x=np.array([0.,1.])
        e=four(V,V.conj().T,x)
        right=rate(V,V.conj().T,x,p*[1,-1],u*[1,-1],pi/2)
        other=rate(V,V.conj().T,1-x,p,u.conj(),pi/2)
        r=sin(t)
        assert abs(e[2]-r**4)<1.e-10 and abs(e[2]-right)<1.e-10
        assert abs(e[3]-other)<1.e-10 and abs(e[3]-(2*r*r-r**4))<1.e-10
        rows.append(dict(angle=t,routing=r,forward=e[2],orthogonal=right,
                         conjugate=e[3],complement=other,limit=limits(max(e))[2]))
    save("bothways-data",rows)
    rows=[]
    for m in (8,31,96,257):
        for v in (.002,.025,.17):
            vals=[]
            for phi in np.arange(m)*2*pi/m:
                V=rotate_case(v,phi)
                f=four(V,V.conj().T,x)
                vals.append([f[2],max(f)])
            s=sin(v)
            assert np.min(np.array(vals)[:,1])>=s*s-1.e-10
            rows.append(dict(phases=m,v=v,min_first=min(x[0] for x in vals),
                             min_both=min(x[1] for x in vals),best_first=s**4,best_both=s**2))
    save("bothways-angle",rows)


def checks():
    gen=np.random.default_rng(4613)
    rows=[]
    for n in (2,4,8,12,18):
        def generator():
            y=gen.normal(size=(n,n))+1j*gen.normal(size=(n,n))
            return (y-y.conj().T)/np.linalg.norm(y-y.conj().T,ord=2)
        G=generator()
        R=generator()
        x=np.linspace(0.,1.,n)
        x[[n//2,-1]]=x[[-1,n//2]]
        for z in (0.,.0003,.004,.02,.14):
            V=expm(z*G)[:,[0,n//2]]
            W=expm(z*R)
            miss=four(V,W,x)
            # Independently assemble output effects in the storage basis.
            dif=[]
            tests=[(a,a,0),(p,p,0),(p,u,1),(p,u.conj(),-1)]
            for err,(inp,out,sign) in zip(miss,tests):
                gate=np.diag(np.exp(1j*sign*pi*x/2))
                effect=np.kron(np.outer(out,out.conj()),np.eye(n//2))
                U=W@gate@V
                prob=np.vdot(inp,U.conj().T@effect@U@inp).real
                dif.append(abs(prob+err-1))
            assert max(dif)<1.e-9
            r=max(miss)
            B,h,L,mid=limits(r)
            vec=V@p
            D=V@np.array([1,-1])/sqrt(2)
            M=np.cos(pi*x/2)-np.sin(pi*x/2)
            K=np.cos(pi*x/2)+np.sin(pi*x/2)-1
            gap=abs(np.vdot(D,M*vec)-1-abs(vec)**2@K)
            assert gap<=B+1.e-9
            center=abs(vec)**2@((x>=.25)&(x<=.75))
            assert center<=mid+1.e-9
            for grid in (5,13):
                worst=0.
                for k in range(grid+1):
                    for phi in np.arange(2*grid)*pi/grid:
                        frac=k/grid
                        b=np.array([sqrt(1-frac),sqrt(frac)*np.exp(1j*phi)])
                        w=abs(V@b)**2
                        worst=max(worst,wasserstein_distance(x,[0.,1.],w,[1-frac,frac]))
                assert worst<=L+1.e-9
                rows.append(dict(n=n,z=z,grid=grid,miss=r,overlap_error=gap,overlap_bound=B,
                        inside=center,inside_bound=mid,transport=worst,law_limit=L,check=max(dif)))
    save("bothways-grid",rows)


def decision():
    rows=[]
    for n,bias in ((20000,.0001),(1000000,.000001)):
        e=1-(.01/4)**(1/n)+bias
        B,h,L,mid=limits(e)
        rows.append(dict(launches=n,bias=bias,bad_limit=e,overlap=B,wrong_mean=h,
                     law=L,inside=mid,example=sqrt(e)))
    save("bothways-test",rows)


if __name__=="__main__":
    tilt()
    checks()
    decision()
