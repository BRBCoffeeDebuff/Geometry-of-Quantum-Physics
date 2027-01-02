"""64M. Estimate realized action variability using observable record prefixes."""
from common import np, save, figure, finish, blue, orange, green, gray

rng = np.random.default_rng(64013)
n, blocks = 8192, 128
N = blocks*n
e = .0001*n
d = 2+e
rate = 1/(32*d*d)


def certify(w, sign, paid1, paid2):
    # Inputs are observed only. No target energy or action supplied.
    position = np.arange(N)
    past_weight = np.r_[0, np.cumsum(w[:-1])]
    past_total = np.r_[0, np.cumsum((paid1+paid2)[:-1])]
    pred = np.zeros(N)
    pred[1:] = w[1:]*past_total[1:]/past_weight[1:]
    z = paid1-paid2-sign*pred
    z[0] = 0.
    walk = z.reshape(blocks,n).cumsum(axis=1)
    h = np.max(abs(walk[:,:-1]))+d
    denom = 1-2*rate*h*h
    b = (2+e*((position[1:]+n-1)//n))/past_weight[1:]
    loose = np.linalg.norm(np.sqrt(w[1:])*b)
    # Use the exact weight W_previous/W_current in the update identity.
    extra = np.linalg.norm(np.sqrt(w[1:]*past_weight[1:]/(past_weight[1:]+w[1:]))*b)
    weight = past_weight[-1]+w[-1]
    fit = np.sum(paid1+paid2)/weight
    shift = (2+blocks*e)/weight
    summary = dict(fit=fit,fit_radius=shift,h=h,denominator=denom,
                   row_cost=np.sum((abs(walk[:,-1])+d)**2),extra_norm=extra,loose_norm=loose)
    if denom <= 0 or fit <= shift:
        return dict(**summary,loose_upper='inconclusive',cv_upper='inconclusive',credit=False)
    upper = (summary['row_cost']+np.log(100)/rate)/denom
    ratio = (np.sqrt(upper/np.min(w))+extra)/np.sqrt(weight)/(fit-shift)
    return dict(**summary,loose_upper=ratio+(loose-extra)/np.sqrt(weight)/(fit-shift),
                cv_upper=ratio,credit=ratio < .05)


def case(name):
    w = np.resize([1.,2.,np.sqrt(2)] if name=='third' else [1.,2.],N)
    sign = 2*rng.integers(2,size=N)-1
    action = np.full(N,.83)
    if name=='other':
        action.fill(1.42)
    if name=='fluctuate':
        action *= rng.choice([.6,1.4],N)
    if name=='fixed_energy':
        action = 1.245/w
    if name=='lost':
        action *= rng.random(N)>.01
    if name in ('octaves','third'):
        action *= (1+.15*(1-np.cos(2*np.pi*np.log2(w))))
    if name=='common':
        action *= rng.choice([.75,1.25])
    t = action*w
    paid1,paid2 = (sign==1)*t,(sign==-1)*t
    if name=='stores':
        # Remainder in eighth units, carried across every block.
        def pay(incoming):
            s = np.cumsum(incoming)
            return np.diff(np.floor(8*s)/8,prepend=0)
        paid1,paid2=map(pay,[paid1,paid2])
    observed = certify(w,sign,paid1,paid2)
    center = t.sum()/w.sum()
    spread = w @ ((action-center)**2)
    sw = np.cumsum(w,dtype=np.longdouble)
    m = np.cumsum(t,dtype=np.longdouble)/sw
    online = float(np.sum(w[1:]*(sw[:-1]/sw[1:])*(action[1:]-m[:-1])**2))
    assert abs(online-spread)<1.e-9*(1+spread)
    return dict(mode=name,action=center,cv=np.sqrt(spread/w.sum())/center,
                welford_error=abs(online-spread),**observed)


rows = [case(mode) for mode in ['primary','other','stores','fluctuate','fixed_energy',
                                'lost','octaves','third','common']]
save("oneslope-data",rows)
assert rows[0]['credit'] and rows[1]['credit'] and rows[6]['credit']
assert all(not rows[i]['credit'] for i in [3,4,5,7])
# Independent upper limit on the ideal result, without simulating signs.
cost = (blocks*d*d+np.log(100)/rate)*16/15
extra = d+e*np.sqrt(2*N)/n
bound = (np.sqrt(cost)+extra)/np.sqrt(1.5*N)/(.83-(2+blocks*e)/(1.5*N))
assert bound<.05
save("oneslope-limit",[dict(launches=N,rate=rate,cost=cost,extra=extra,relative=bound)])
fig,(a,b)=figure("oneslope","Do different colors carry the same action?")
x = np.logspace(0,1,300,base=2.)
y = .83*(1+.15*(1-np.cos(2*np.pi*np.log2(x))))
a.plot(x,x*.83,color=blue,label="One action")
a.plot(x,x*y,color=orange,label="Repeats by octave")
a.scatter([1,2],[.83,1.66],s=45,zorder=4,c=green,label="Tested colors")
a.set(xlabel="Angular frequency", ylabel="Energy")
a.legend(fontsize=9)
b.plot(x,np.full_like(x,.83),color=blue)
b.plot(x,y,color=orange)
b.axvline(np.sqrt(2),color=gray,ls='--',label="Held-out color")
b.scatter([1,2],[.83,.83],s=45,zorder=4,c=green)
b.set(xlabel="Angular frequency",ylabel="Action per pulse",ylim=(.8,1.16))
b.legend(fontsize=9)
finish(fig,"oneslope")
