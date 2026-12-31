"""53M. Find a primal and dual witness. Verify with independent exact.py."""
import numpy as np
from math import pi
from common import save
from onehump_search import optimize,wave
from onehump_exact import S,certify
from cheaploop import measure,finite


def generate():
    a,z,V=optimize(2048)
    trial=[]
    for key,values in [("dual",[a[0],a[1]-.0003,-.04679]),
                       ("potential",V[1:25]),("angle",z/2)]:
        for i,v in enumerate(values,1):
            trial.append(dict(variable=key,index=i,integer=round(float(v)*S)))
    save("onehump-trial",trial)
    data,minors=certify()
    print(data,minors)
    data["previous_lower"]=finite(.5,.5)
    save("onehump-data",[data])
    save("onehump-minors",minors)
    return 2*np.rint(z*S/2)/S


def propagate(z,N):
    # Independently build each angle change from the finite cosine series.
    j=np.arange(1,len(z)+1)
    step=2*pi/N
    change=-2*z*np.sin(j*step/2)
    x=np.array([1.,0.])
    a=[]
    for i in range(N):
        a.append(x)
        d=np.sin((i+.5)*step*j)@change
        c,s=np.cos(d),np.sin(d)
        x=np.array([[c,-s],[s,c]])@x
    xy=np.array(a)
    u=wave(z,N)
    diff=np.max(abs(xy[:,0]+1j*xy[:,1]-np.exp(1j*u)))
    # Cost from every pair, with analytic diagonal.
    pairs=0.
    for r in range(1,N):
        pairs+=np.mean(np.sum((xy-np.roll(xy,r,axis=0))**2,axis=1))/(4*np.sin(r*step/2)**2)
    E=(pairs+.5*np.sum((j*z)**2))/N
    err=abs(E-measure(u)[1])
    assert max(diff,err)<1e-9
    return dict(n=len(z),grid=N,propagation_error=diff,chord_error=err,cost=E)


def run():
    trial=generate()
    checks=[]
    traj=[]
    costs=[]
    for n in (8,32,128,512,2048):
        z=optimize(n)[1] if n!=2048 else trial
        if n<=32:
            checks.extend(propagate(z,N) for N in (16*n,32*n))
        p,e,d=measure(wave(z,n*32))
        old=measure(wave(z,n*16))
        costs.append(dict(n=n,transfer=p,cost=e,speed2=d,grid_error=max(abs(p-old[0]),abs(e-old[1]),abs(d-old[2]))))
        if n in (8,2048):
            vals=np.sin(wave(z,65536))**2
            for i in range(0,65536,128):
                traj.append(dict(n=n,fraction=i/65536,q=vals[i]))
            traj.append(dict(n=n,fraction=1.,q=vals[0]))
    save("onehump-profile",traj)
    save("onehump-cutoff",costs)
    save("onehump-propagate",checks)
    mixed=[]
    # Use two separate cutoffs and an off-centre weight.
    a,b=[wave(optimize(n)[1],32768) for n in (17,57)]
    for w in (0.,.37,1.):
        q=(1-w)*np.sin(a)**2+w*np.sin(b)**2
        p,e,d=measure(np.arcsin(np.sqrt(q)))
        mixed.append(dict(weight=w,P=p,E=e,D=d))
    for key in ("E","D"):
        assert mixed[1][key]<.63*mixed[0][key]+.37*mixed[2][key]
    save("onehump-mix",mixed)


if __name__=="__main__":
    run()
