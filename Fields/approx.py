"""Approximate the 26H examples, at fixed nonzero residual, on the 26I line."""
from math import pi
import numpy as np
from scipy.integrate import solve_ivp
from regions import grid, ROOT, save


def read(name):
    return np.genfromtxt(ROOT/f"sensitivity-{name}.csv",delimiter=",",names=True,dtype=None,
                         encoding="utf-8")


def params(label):
    rows=read("carriers")
    r=rows[rows["label"]==label]
    records=read("profiles")
    rec=records[records["label"]==label][0]
    return r["carrier"],r["weight"],rec


def nodes(S,n):
    u,w=grid(n)
    x=np.arange(-S-1,S+1)
    return (x[:,None]+u).ravel(),np.tile(w,len(x))


class Target:
    def __init__(self,label,S,d):
        self.label,self.S,self.d=label,S,d
        self.end=S+1
        self.c,self.w,self.record=params(label)
        self.sigma=self.record["sigma"]
        z=self.record["squeeze"]
        self.scale=np.sqrt(np.array([(1-z)/(1+z),(1+z)/(1-z)]))
        s,w=nodes(S,32)
        self.N=np.sqrt(2/(w@(self.env(s)[0]**2*self.wave(s)[2])))
        q=np.subtract.outer(self.c,self.c)
        self.N0=np.sqrt(2/(self.w@(np.exp(-.25*(q/self.sigma)**2)@(
            self.c*self.w))*np.sqrt(pi)/self.sigma))
        self.t=np.tanh(self.end/2)

    def wave(self,s):
        a=np.exp(1j*np.asarray(s)[...,None]*self.c)
        z,z1,z2,z3=[a@(self.w*(1j*self.c)**i) for i in range(4)]
        det=lambda x,y:np.imag(np.conj(x)*y)
        A=det(z,z1)
        B=det(z,z2)
        C=det(z1,z2)
        V=.25+(1.5*C+.5*det(z,z3))/A-.75*(B/A)**2
        xy=lambda x:self.scale*np.stack((x.real,x.imag),axis=-1)
        return xy(z),xy(z1),A,B,V

    def env(self,s,full=False):
        e=np.exp(-.5*(s*self.sigma)**2)
        y=np.clip(self.end-abs(s),0.,1.)
        if full:
            return e,-e*self.sigma**2*s
        f=y**3*(10+y*(-15+6*y))
        fp=-np.sign(s)*30*y*y*(1-y)**2
        return e*f,e*(fp-f*self.sigma**2*s)

    def pair(self,s,full=False):
        e,ep=self.env(s,full)
        v,v1=self.wave(s)[:2]
        n=self.N0 if full else self.N
        return n*e[:,None]*v,n*(ep[:,None]*v+e[:,None]*v1)

    def basis(self,s):
        v,v1,A,B,_=self.wave(s)
        l=1+np.cosh(s)
        v1=l*(v1-.5*(B/A+np.tanh(s/2))*v)
        return np.array([v,v1])@np.array([[0.,-1.],[1.,0.]])/np.sqrt(A*l)

    def direct(self,n=32):
        s,w=nodes(self.S,n)
        K,Kp=self.pair(s)
        t=np.tanh(s/2)
        l=1+np.cosh(s)
        cov=[]
        # Full real time double integral including both exterior half-lines
        for k,kp in zip(K.T,Kp.T):
            dist=np.subtract.outer(t,t)
            np.fill_diagonal(dist,1.)
            diff=np.subtract.outer(k,k)/dist
            np.fill_diagonal(diff,l*kp)
            wt=w/l
            cov.append((.5*wt@(diff**2)@wt+2*self.t*wt@(k*k/(self.t**2-t*t)))/(2*pi))
        M=K.T@(w/l*2/np.sqrt(2*pi)/(1+1j*t)**2)
        return np.array(cov),M

    def fourier(self,n=128,length=64):
        # FFT over s, not t. Compare with the weighted current spectrum.
        s=np.arange(-n*length//2,n*length//2)/n
        K=self.pair(s)[0]
        K0=self.pair(s,True)[0]
        k=np.fft.fftfreq(len(s),1/n)*2*pi
        def transform(U):
            return np.fft.fft(np.fft.ifftshift(U,axes=0),axis=0)/n
        U=transform(K)
        W=abs(k).copy()
        take=W>0
        W[take]/=np.tanh(pi*W[take])
        W[~take]=1/pi
        var=lambda U:(W@abs(U)**2)/(2*length)
        sel=(k!=0)&(abs(k)<120)
        p=k[sel]
        M=(p*np.exp(pi*p/2)/np.sinh(pi*p))@U[sel]
        M=(M+U[0]/pi)*np.sqrt(2*pi)/length
        return var(U),M,np.sqrt(sum(var(transform(K-K0))))

    def rates(self,V,M):
        F=self.d/2+(1-self.d)*V
        C=F+.5
        quiet=1/np.sqrt(np.prod(C))
        hit=1-quiet*(1-(1-self.d)*sum(abs(M)**2/C))
        # omit final calibration, leaving a unit-frequency free rotation
        B=self.basis(self.end)
        broken=1-1/np.sqrt(np.linalg.det((B*F)@B.T+.5*np.eye(2)))
        return np.array([1-quiet,hit,broken])

    def desired(self):
        r=self.record["dark"]
        d=self.d
        C=1+(1-d)*r/(1-r)
        # 26H: u and v give components along the two thermal partners
        overlap=(self.record["u"]**2+r*self.record["v"]**2)/(1-r)
        return 1-1/C,1-1/C+(1-d)*overlap/C**2

    def ode(self,step):
        # Independent physical q,p solver in stretched independent variable.
        # D stored as a separate control clock. Final columns 1/2 are seed trials.
        def rhs(s,state):
            D=state[6]
            t=np.tanh(s/2)
            l=1+np.cosh(s)
            e,ep=self.env(s)
            _,_,A,B,V=self.wave(s)
            a=np.sqrt((1-self.d)*A*l/(2*D))*self.N
            g=a*e
            gp=a*l*(ep+.5*e*(B/A+t))-g**3/2
            spring=l*l*V+g**4/4
            q,p=state[:3],state[3:6]
            force=np.array([0.,0.,np.sqrt(2)*g*(np.cos(2*t+.2)+.6*np.sin(5*t))])
            return np.r_[p,force-g*g*p-(spring+g*gp)*q,g*g*D]/l
        y0=np.r_[np.column_stack((self.basis(-self.end),np.zeros(2))).ravel(),self.d]
        sol=solve_ivp(rhs,(-self.end,self.end),y0,method="DOP853",rtol=1e-9,atol=1e-11,
                      max_step=step)
        assert sol.success
        y=sol.y[:,-1]
        R=np.linalg.solve(self.basis(self.end),y[:6].reshape((2,3)))
        s,w=nodes(self.S,32)
        t=np.tanh(s/2)
        target=np.sqrt(1-self.d)*self.pair(s)[0].T@(
            w*(np.cos(2*t+.2)+.6*np.sin(5*t))/(1+np.cosh(s)))
        return dict(label=self.label,S=self.S,delta=self.d,step=step,steps=len(sol.t)-1,
                    seed_error=np.max(abs(R[:,:2]-np.sqrt(self.d)*np.eye(2))),
                    wave_error=np.max(abs(R[:,2]-target)),clock_error=abs(y[6]-1))


def main():
    out,solve=[],[]
    for label in ["single4","mix0"]:
        for d in [.01,.1]:
            for S in [2,3,4,5,6,7,8,9,10]:
                r=Target(label,S,d)
                for n,l in [(64,48),(128,64)]:
                    a,b,E=r.fourier(n,l)
                    c,e=r.direct(n//4)
                    rates=r.rates(a,b)
                    dark,hit=r.desired()
                    err=max(abs(rates-r.rates(c,e)))
                    out.append(dict(label=label,S=S,delta=d,n=n,length=l,N=r.N,N0=r.N0,error=E,
                                    dark=rates[0],hit=rates[1],uncalibrated=rates[2],
                                    full_dark=dark,full_hit=hit,method_error=err,
                                    max_bias=max(abs(rates[0]-dark),abs(rates[1]-hit))))
                    assert err<1e-5
                if S==4:
                    for step in [.1,.045,.02]:
                        solve.append(r.ode(step))
                    assert max(solve[-1][k] for k in ["seed_error","wave_error","clock_error"])<1e-6
    save("approx-rates",out)
    save("approx-ode",solve)
    assert max(r["max_bias"] for r in out if r["S"]==10)<1e-6
    assert max(r["error"] for r in out if r["S"]==10)<1e-6
    assert max(abs(r["N"]/r["N0"]-1) for r in out if r["S"]==10)<1e-10


if __name__=="__main__":
    main()
