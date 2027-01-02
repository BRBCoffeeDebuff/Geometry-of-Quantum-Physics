"""64O. Two physical couplers, a tag filter and a circular time readout."""
from common import np, save, figure, finish, blue, orange, green, gray

H = np.array([[1,1],[1,-1]])/np.sqrt(2)
rng = np.random.default_rng(64015)
angle = np.pi/3


def optical(a,b,d=angle,aligned=0,width=0.,cells=1,closed=True,phase=0.):
    detune = width*((np.arange(cells)+.5)/cells-.5)
    freq = np.arange(2)[None,:]+detune[:,None]-aligned
    ports = np.zeros((2,cells,2),complex)
    ports[0,:,:] = [a,b*np.exp(1j*phase)]
    ports = np.einsum('ij,jfc->ifc',H,ports)
    ports[1] *= np.exp(2j*d*freq)
    if closed:
        ports = np.einsum('ij,jfc->ifc',H,ports)
    assert abs(np.sum(abs(ports)**2)/cells - (a*a+b*b)) < 1e-11
    return ports


def tags(outputs,err,model):
    # Blue tag. Values are per emitted excitation, with unobserved exits summed.
    p = np.array([err,1-err])
    weights = abs(outputs)**2
    total = np.mean(weights.sum(axis=2),axis=1)
    mass = np.mean(weights @ p,axis=1)
    cross = np.mean(outputs[:,:,1]*outputs[:,:,0].conj(),axis=1)
    if model=='filter':
        z = np.sqrt(np.prod(p))*cross
    elif model=='separate':
        z = mass*cross/np.where(total>1.e-15,total,1)
    else:
        raise ValueError(model)
    return mass.sum(),z.sum()


def circular(outputs,err,model,size):
    theta = np.arange(size)*2*np.pi/size
    assert outputs.shape[1]==1
    fields = outputs[:,0,:]
    m = np.array([err,1-err])
    basis = np.exp(-1j*np.outer(np.arange(2),theta))
    if model=='filter':
        wave = (fields*np.sqrt(m))@basis
        hist = (abs(wave)**2).sum(axis=0)
    else:
        weights = abs(fields)**2
        prob = (weights @ m)/np.maximum(1.e-15,weights.sum(axis=1))
        hist = prob @ abs(fields@basis)**2
    return theta,hist/size


def sampling(theta,p):
    # Add one atom for all red reports. Midpoint of bins is fixed by clock.
    k = rng.choice(len(theta)+1,size=50000,p=np.r_[p,1-p.sum()])
    values = np.r_[np.cos(theta-angle),0][k]
    return values.mean(),values.std(ddof=1)/np.sqrt(len(k))


rows,checks,trials,mesh=[],[],[],[]
r = 1/np.sqrt(2)
for e in [0,.01,.10,.50]:
    for model in ['filter','separate']:
        for j in range(4):
            pair = []
            for closed in [False,True]:
                out = optical(r,r*2**-j,closed=closed)
                prob,z = tags(out,e,model)
                for size in [16,64,256,1024]:
                    theta,p = circular(out,e,model,size)
                    diff = max(abs(p.sum()-prob),abs(p@np.exp(1j*theta)-z))
                    assert diff < 1.e-10
                    if j==0:
                        checks.append(dict(e=e,model=model,closed=closed,bins=size,error=diff))
                x = np.real(z*np.exp(-1j*angle))
                if e==.01 and j==0:
                    mean,se = sampling(theta,p)
                    trials.append(dict(model=model,closed=closed,expected=x,mean=mean,se=se))
                pair.append((prob,x))
            assert abs(pair[0][0]-pair[1][0])<1.e-12
            gap = pair[1][1]-pair[0][1]
            if model=='filter' or e==.50:
                assert abs(gap)<1.e-12
            rows.append(dict(blue_error=e,model=model,halvings=j,blue_mass=pair[0][0],
                             open=pair[0][1],closed=pair[1][1],gap=gap))
        for width in [.2,.05,.005]:
            for cells in [2,8,32,128,512,2048]:
                zs = []
                for closed in [False,True]:
                    y,z = tags(optical(r,r,width=width,cells=cells,closed=closed),e,model)
                    zs.append(np.real(z*np.exp(-1j*angle)))
                mesh.append(dict(error=e,model=model,width=width,cells=cells,
                                 gap=zs[1]-zs[0],open=zs[0],closed=zs[1]))
                if model=='filter':
                    assert abs(zs[1]-zs[0])<1.e-12
        for align in [0,1]:
            for delta in [np.pi/2,angle]:
                for phase in [.211,2.03]:
                    a = [tags(optical(r,r,d=delta,aligned=align,closed=c,phase=phase),
                              e,model)[1] for c in [False,True]]
                    if delta==np.pi/2 or model=='filter':
                        assert abs(a[0]-a[1])<1.e-12
save('beatlabel-data',rows)
save('beatlabel-steps',checks)
save('beatlabel-trials',trials)
save('beatlabel-band',mesh)
fig,(a,b) = figure("beatlabel","The clock and color records must be compared together")
for closed,col,style in [(False,blue,'-'),(True,orange,'--')]:
    t,p = circular(optical(r,r,closed=closed),.01,'separate',256)
    a.plot(t/(2*np.pi),p*len(t),ls=style,color=col,lw=2.4,
           label='Recombined' if closed else 'Open')
a.legend()
a.set(xlabel="Fraction of one beat",ylabel="Blue reports per unit beat",ylim=(0,1.24))
x=np.linspace(0,.5,301)
b.plot(x,2*np.sqrt(x*(1-x)),lw=2.4,color=green,label="Quantum maximum")
b.axhline(1,ls='--',color=orange,label="Separate draws")
bound=np.minimum(1,2*np.min([2**k*x+2**(-k)*(1-x) for k in range(4)],axis=0))
b.plot(x,bound,color=blue,label="Three steps, cosine law only")
b.scatter([.01],[.4075],color=blue)
b.set(xlabel="Chance of wrong color on a pure input",ylabel="Timing visibility",
      ylim=(0,1.27))
b.legend(loc="lower right",fontsize=8)
finish(fig,"beatlabel")
