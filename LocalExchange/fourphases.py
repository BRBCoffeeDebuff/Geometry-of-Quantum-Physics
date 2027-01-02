"""64P. The readout functions receive fields from physical two-arm matrices."""
from common import np, save, figure, finish, blue, orange, green, gray
from math import gcd

rng = np.random.default_rng(64016)
mix = np.array([[1,1],[1,-1]])/np.sqrt(2)
delta = np.arccos(1/3)


def arms(z,turns,align,theta=delta):
    ports = mix @ np.stack([z,z*0])
    ports[1,1-align] *= np.exp((1-2*align)*2j*turns*theta)
    return ports,mix @ ports


def response(z,model):
    a,b = abs(z)
    if model == 'real':
        return (z.real.sum())**2/2
    if model == 'fourth':
        return (a*a+b*b)**2
    if model == 'alias':
        return .5*(a*a+b*b)+a*b*np.cos(5*np.angle(z[1]*z[0].conj()))
    k=.8
    if model=='ripple' and a*b>1.e-16:
        k *= np.cos(2*np.pi*np.log(b/a)/np.log(3))
    return .5*(a*a+b*b)+k*np.real(z[0].conj()*z[1])


def summed(ports,model):
    return sum(response(z,model) for z in ports)


def expected(z,turns,align,model):
    # Alternative evaluation by projecting the first angular harmonic.
    a,b=abs(z)
    d=turns*delta-(turns==2)*np.pi
    r=np.cos(d)
    k1=k2=.8
    if model=='ripple':
        k1 *= np.cos(2*np.pi*np.log(b/a)/np.log(3))
        k2 *= np.cos(2*np.pi*np.log((b/a)*r**(1-2*align))/np.log(3))
    x = .5*(a*a+b*b)
    y = a*b*r*np.cos(np.angle(z[1]*z[0].conj())+d)
    return np.array([x+k1*y,x+k2*y])


checks=[]
for turns in [1,2]:
    for align in [0,1]:
        maxima=np.zeros(8)
        for _ in range(260):
            z = (rng.normal(size=2)+1j*rng.normal(size=2))*rng.uniform(.01,2)
            raw = rng.normal(size=(3,2))+1j*rng.normal(size=(3,2))
            raw /= np.linalg.norm(raw)
            op,cl=arms(z,turns,align)
            quad=abs(np.linalg.norm(raw @ op.T)**2-np.linalg.norm(raw @ cl.T)**2)
            real=abs(summed(op,'real')-summed(cl,'real'))
            real_phase=abs(response(z,'real')-response(1j*z,'real'))
            fourth=abs(summed(op,'fourth')-summed(cl,'fourth'))
            alias=abs(summed(op,'alias')-summed(cl,'alias'))
            a,b=arms(z,turns,align,np.pi/3)
            alias_alt=abs(summed(a,'alias')-summed(b,'alias'))
            formula=0.
            for m in ['constant','ripple']:
                v=np.array([summed(op,m),summed(cl,m)])
                formula=max(formula,max(abs(v-expected(z,turns,align,m))))
            maxima=np.maximum(maxima,[quad,real,real_phase,fourth,alias,alias_alt,
                                       formula,abs(v[0]-v[1])])
        checks.append(dict(turns=turns,align=align,quadratic=maxima[0],
                           real_balance=maxima[1],real_phase_change=maxima[2],
                           fourth=maxima[3],fifth=maxima[4],third_turn_fifth=maxima[5],
                           formula=maxima[6],ripple=maxima[7]))
        assert max(maxima[[0,1,5,6]]) < 1.e-10
        assert min(maxima[[2,3,4]])>.1
        assert (maxima[7]<1.e-10)==(turns==1)
save('fourphases-check',checks)

# cos(k arccos(1/3)) = A_k / 3^k. No rounding used.
num=[1,1]
for _ in range(2,129):
    num.append(2*num[-1]-9*num[-2])
assert [k for k,a in enumerate(num) if 3*abs(a)==3**k]==[1]
assert all(gcd(a,3)==1 for a in num)
save('fourphases-harmonics',[dict(k=k,numerator=str(a),denominator=str(3**k),
     compatible=int(3*abs(a)==3**k)) for k,a in enumerate(num)])

rows=[]
for turns in [1,2]:
    for i,t in enumerate(np.linspace(-1,1,161)):
        ratio=3**t
        z=np.array([1,ratio*np.exp(-1j*(turns*delta-(turns==2)*np.pi))])/np.hypot(1,ratio)
        op,cl=arms(z,turns,0)
        o,c=[summed(ports,'ripple') for ports in [op,cl]]
        rows.append(dict(passes=turns,ratio=ratio,open=o,closed=c,gap=c-o))
save('fourphases-data',rows)

z=np.array([1,np.exp(-1j*(2*delta-np.pi))])/np.sqrt(2.)
trial=[]
for model in ['constant','ripple']:
    for setting,ports in zip(['open','recombined'],arms(z,2,0)):
        weights=np.sum(abs(ports)**2,axis=1)
        prob=np.array([response(v,model)/w for v,w in zip(ports,weights)])
        chosen=rng.choice(2,p=weights,size=5000)
        yes = rng.random(len(chosen))<prob[chosen]
        trial.append(dict(model=model,setting=setting,mean=weights@prob,
                          positives=int(sum(yes)),n=len(yes),observed=yes.mean()))
save('fourphases-trials',trial)
fig,(a,b)=figure("fourphases","An intensity-dependent fringe can pass every one-traversal check")
for ax,turns in [(a,1),(b,2)]:
    part=[r for r in rows if r['passes']==turns]
    x=[np.log(r['ratio'])/np.log(3.) for r in part]
    for key,color,style in [('open',blue,'-'),('closed',orange,'--')]:
        ax.plot(x,[r[key] for r in part],color=color,ls=style,lw=2.4,
                label="Open" if key=="open" else "Recombined")
    ax.set(title=['One traversal','Two traversals'][turns-1],
           xlabel="Blue to red amplitude ratio",ylim=(.1,.9))
    ax.set_xticks([-1,-.5,0,.5,1],['1/3','0.58','1','1.73','3'])
a.set_ylabel("Mean positive fraction")
a.legend(fontsize=9,loc='upper left')
finish(fig,"fourphases")
