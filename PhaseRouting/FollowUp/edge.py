"""Width predictions from an endpoint doublet and tests against the full star."""
from model import np,evolve,solve_ivp
from binary import write,brentq
from math import pi

def reduced(k,n,R):
    # rescaled endpoint time y DECREASES to zero. Bloch vector in bright/dark basis.
    # i db/dy = [(y^n,-k/2),(-k/2,0)] b
    start=np.array([-k,0.,R**n])
    def rhs(y,v):
        return [-y**n*v[1],y**n*v[0]+k*v[2],-k*v[1]]
    sol=solve_ivp(rhs,(R,0),start/np.linalg.norm(start),method='DOP853',
                  atol=2e-11,rtol=2e-10,t_eval=[0])
    assert sol.success
    return (1+abs(sol.y[0,-1]))/2

def run():
    lim=[]; full=[]
    for r in [2,1]:
        n=2*r
        A=.16*pi**n/.7
        for cutoff in ([3,4,6] if r==2 else [6,10,16]):
            root=brentq(lambda k:reduced(k,n,cutoff)-.75,0,3,xtol=2e-9)
            lim.append(dict(taper=r,n=n,A=A,R=cutoff,k75=root,M_at_1=reduced(1,n,cutoff)))
            print(lim[-1],flush=True)
        write('doublet',lim)
        for p,T in [(.7,t) for t in [512,2048,8192,32768,131072]]+[(.17,8192)]:
            scale=A**(1/(n+1))*T**(-n/(n+1))
            def freq(x): return x/(x+p)-(1-x)/(2-p-x)
            def inv(k): return brentq(lambda x:freq(x)-scale*k,0,1,xtol=2e-15)
            def obs(k,step=.8):
                return max(evolve(inv(k),T,p,step=step,power=r)[0,1:])
            left=brentq(lambda k:obs(k)-.75,-3,0,xtol=1e-9)
            right=brentq(lambda k:obs(k)-.75,0,3,xtol=1e-9)
            width=inv(right)-inv(left)
            err=max(abs(obs(k,.4)-.75) for k in (left,right))
            assert err<1e-7
            full.append(dict(taper=r,p=p,T=T,k_left=left,k_right=right,
                width=width,edge_prediction=8*p*(1-p)*root*scale,
                width_times_T=width*T,M_at_1=obs(1),refined_margin=err))
            print(full[-1],flush=True)
            write('width',full)
if __name__=='__main__': run()
