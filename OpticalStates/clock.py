"""What happens to an optical match if the two histories are retimed together?"""
from math import sqrt,pi,exp,log,ceil
import numpy as np
from scipy.special import jv
from common import save


def times(kind,b,m):
    t = 2*pi*np.arange(m)/m
    z = np.exp(1j*t)
    if kind=="disk":
        return (z-b)/(1-b*z),(1-b*b)/abs(1-b*z)**2
    if kind=="ripple":
        return np.exp(1j*(t+b*np.sin(2*t))),1+2*b*np.cos(2*t)
    return np.exp(1j*(t+b)),np.ones(m)


def action(f,power=1):
    m = len(f)
    nu = abs(np.fft.fftfreq(m,1/m))
    v = abs(np.fft.fft(f)/m)**2
    return 2*(nu**power)@v


def lattice(f):
    m = len(f)
    mu = 2*np.arcsinh(abs(np.sin(pi*np.fft.fftfreq(m))))
    return (m/pi)*np.sinh(mu)@(abs(np.fft.fft(f)/m)**2)


def main():
    rows,mesh = [],[]
    for name,values in [('shift',[.6]),('disk',[.6,.8,.37]),('ripple',[.4,.23])]:
        for b in values:
            for m in [16,32,64,128,256,1024,4096,16384]:
                g,rate = times(name,b,m)
                c,y = g.real,g.imag
                Q,R = action(c),action(y)
                v = abs(np.fft.fft(g)/m)**2
                nu = np.fft.fftfreq(m,1/m)
                negative = abs(nu)@(v*(nu<0))
                E = 2*np.mean((rate*y)**2)
                W = 2*np.mean((rate*c)**2)
                mesh.append(dict(kind=name,b=b,m=m,action=Q,lattice=lattice(c),
                                 energy=E,fft_energy=action(c,2),degree=nu@v,
                                 negative=negative))
            assert abs((Q+R)/2-1-2*negative)<1e-9
            assert abs(E-action(c,2))+abs(W-action(y,2))<1e-9
            if name=="ripple":
                k = np.arange(-45,46)
                expected = abs(1+2*k)@(jv(k,b)**2)
                assert abs((Q+R)/2-expected)<1e-9
            else:
                assert abs(Q-1)+abs(R-1)<1e-9
                if name=="disk":
                    assert abs(E-(1+b*b)/(1-b*b))<1e-9
            rows.append(dict(kind=name,b=b,cos_action=Q,sin_action=R,mean_action=(Q+R)/2,
                             negative=negative,cos_energy=E,sin_energy=W,pass_action=exp(-Q),
                             pass_energy=exp(-E),min_rate=min(rate),max_rate=max(rate)))
    save("clock-data",rows)
    save("clock-mesh",mesh)
    indices = [1,2,3,5,8,12,20,40,80]
    cross = []
    for n in indices:
        opt = sqrt((n-1)/(n+1))
        for name,b in [('fixed',.6),('tuned',opt)]:
            t = 2*pi*np.arange(16384)/16384
            g,_ = times("disk",b,len(t))
            h,_ = times("disk",-b,len(t))
            # Avoid numerical division by a small Fourier coefficient.
            left = (action(g.real+np.cos(n*t))-action(g.real-np.cos(n*t)))/4
            right = (action(np.cos(t)+(h**n).real)-action(np.cos(t)-(h**n).real))/4
            prediction = n*(1-b*b)*b**(n-1)
            assert max(abs(left-prediction),abs(right-prediction))<1e-9
            cross.append(dict(n=n,design=name,b=b,first=left,second=right,
                              common=prediction,amplification=1/prediction,
                              max_rate=(1+b)/(1-b)))
    save("clock-cross",cross)
    cutoff = []
    for b in [.37,.6,.8]:
        for N in [2,4,8,12,24,48,96,192]:
            j = np.arange(1,N+1)
            weights = ((1-b*b)*b**(j-1))**2
            cutoff.append(dict(b=b,N=N,action=j@weights,energy=(j**2)@weights,
                               action_tail=b**(2*N)*(1+N*(1-b*b))))
            assert abs(1-j@weights-cutoff[-1]["action_tail"])<1e-9
    save("clock-cutoff",cutoff)
    t = np.arange(2048)*pi/1024
    u,v = np.cos(t),np.sin(2*t)+.2*np.cos(t)
    controls = []
    for basis in ['action','energy','quartic']:
        x,y = u,v
        for repeat in range(3):
            q = lambda f:action(f,2 if basis=='energy' else 1)**(2 if basis=='quartic' else 1)
            controls.append(dict(metric=basis,mixes=repeat,joint=exp(-q(x)-q(y))))
            x,y = (x+y)/sqrt(2),(x-y)/sqrt(2)
    assert abs(controls[0]['joint']-controls[1]['joint'])<1e-9
    assert abs(controls[3]['joint']-controls[4]['joint'])<1e-9
    assert abs(controls[6]['joint']-controls[7]['joint'])>1e-5
    save("clock-control",controls)
    p,q = rows[1]['pass_action'],rows[1]['pass_energy']
    margin = (p-q)/2-.002
    L = ceil(log(100)/(2*margin**2))
    save("clock-test",[dict(action=p,energy=q,midpoint=(p+q)/2,launches=L,
                            bias=.002,risk=exp(-2*L*margin**2))])


if __name__=="__main__":
    main()
