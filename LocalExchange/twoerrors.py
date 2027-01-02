"""64L. The true energies are hidden from the estimator."""
from common import np, save, figure, finish, blue, orange, green, gray
from itertools import product

rng = np.random.default_rng(64012)
n, blocks = 4096, 8192
d = 4+.0001*n
alpha, beta = 1/(32*d*d), 4.e-6
tail = np.log(200.)


def tree():
    # Literal decision tree. Step sizes change after earlier signs.
    values = []
    for seq in product([-1,1],repeat=9):
        u = q = c = 0.
        for sign in seq:
            x = .4 + .35*(u < 0) + .2*(u > 1)
            q += x*x
            c += u*u*x*x
            u += sign*x
        values.append([u*u-q,np.exp(.23*(u*u-q)-2*.23**2*c),
                       np.exp(-.23*(u*u-q)-2*.23**2*c)])
    err, plus, minus = np.mean(values,axis=0)
    assert abs(err) < 1.e-10 and max(plus,minus) <= 1+1.e-10
    return dict(paths=len(values),mean_difference=err,exp_plus=plus,exp_minus=minus)


def summarize(name, count):
    # Use only measured prefix and endpoint summaries for estimation.
    data = dict(row_square=0.,row_prefix=0.,col_square=0.,col_prefix=0.,
                col_area=0.,total=0.)
    amount = split = 0.
    fill = np.zeros(4)
    for b in range(0,count,64):
        shape = (min(64,count-b),n)
        row, swap = [2*rng.integers(2,size=shape,dtype=np.int8)-1 for _ in range(2)]
        # Hidden logical assignments. The leaked control sees swap illegally.
        sign = 2*rng.integers(2,size=shape,dtype=np.int8)-1
        t, diff = np.ones(shape), sign.astype(float)
        if name == 'halves':
            diff[:] = 0
        if name == 'unequal':
            diff *= .75
        if name == 'alternating':
            t[:,::2] = 2
            t[:,1::2] = 0
            diff *= t
        if name == 'adaptive':
            diff[:,1:] *= .5+.5*swap[:,:-1]
        if name == 'leaked':
            diff = swap/np.sqrt(n)
        amount += np.sum((t-1)**2)
        split += np.sum(t*t-diff*diff)
        # Four physical paths, accumulate each to a whole unit in the
        # fractional control. Carry every fractional remainder across blocks.
        col = swap*diff
        left, right = (t+col)/2,(t-col)/2
        meter = []
        for s in [1,-1]:
            for z in [left,right]:
                u = np.cumsum((row==s)*z,axis=1)
                if name in ('halves','unequal','adaptive'):
                    # Unit-step payment. All these paths use multiples of 1/8.
                    idx = len(meter)
                    end = np.cumsum(u[:,-1])+fill[idx]
                    start = np.r_[fill[idx], end[:-1]] % 1.
                    u = np.floor(u+start[:,None])
                    fill[idx] = end[-1] % 1.
                meter.append(u)
        tl,tr,bl,br = meter
        data['total'] += sum(x[:,-1].sum() for x in meter)
        a = tl+tr-bl-br-np.cumsum(row,axis=1)
        p = tl-tr+bl-br
        data['row_prefix'] = max(data['row_prefix'],np.abs(a[:,:-1]).max())
        data['col_prefix'] = max(data['col_prefix'],np.abs(p[:,:-1]).max())
        data['row_square'] += np.sum((abs(a[:,-1])+d)**2)
        data['col_square'] += np.sum(np.maximum(0,abs(p[:,-1])-d)**2)
        data['col_area'] += len(p)*d*d+np.sum((abs(p[:,:-1])+d)**2)
    N = n*count
    return data,amount/N,split/N


def estimate(data,count):
    N = n*count
    denom = 1-2*alpha*(data['row_prefix']+d)**2
    if denom <= 0:
        return dict(amount_limit='inconclusive',difference_floor=0.,
                    split_limit='inconclusive',credit=False)
    amount = (data['row_square']+tail/alpha)/denom
    budget = (np.sqrt(data['col_area'])+(data['col_prefix']+d)*np.sqrt(amount))**2
    low = max(0.,data['col_square']-2*beta*budget-tail/beta)
    high = amount + 2*(data['total']+count*d) - N - low
    return dict(amount_limit=amount/N,difference_floor=low/N,split_limit=high/N,
                credit=bool(amount/N < .01 and 0 <= high/N < .25))


save('twoerrors-check',[tree()])
rows, raw = [], []
for name in ['photon','halves','unequal','alternating','adaptive','leaked']:
    count = blocks if name in ['photon','leaked'] else 1024
    data, amount, split = summarize(name,count)
    raw.append(dict(mode=name, blocks=count, **data))
    rows.append(dict(mode=name,blocks=count,true_amount=amount,true_split=split,
                     **estimate(data,count)))
save('twoerrors-record',raw)
save('twoerrors-data',rows)
assert rows[0]['credit'] and rows[-1]['credit']
assert not any(r['credit'] for r in rows[1:-1])

fig,(a,b) = figure("twoerrors","One amount and one destination are separate questions")
x = np.arange(n)
for z,col,label in [(np.ones(n),blue,"Exactly one"),
                    (np.tile([2,0],n//2),orange,"Two or zero")]:
    y = np.cumsum((2*rng.integers(2,size=n)-1)*(z-1))
    a.plot(x+1,y,color=col,label=label)
a.set(xlabel="Launches in one example block",ylabel="Row difference minus reference")
a.legend(fontsize=9)
sel = [0,1,2,4,5]
loc = np.arange(len(sel))
b.barh(loc+.17,[rows[i]['true_split'] for i in sel],height=.31,color=orange,label="Actual")
b.barh(loc-.17,[rows[i]['split_limit'] for i in sel],height=.31,color=blue,label="Upper limit")
b.set_yticks(loc,labels=['One photon','Half each','7 to 1','Adaptive','Leaked swap'])
b.set(xlabel="Average of four times the product",ylim=(-.5,5.4))
b.invert_yaxis()
b.legend(ncols=2,fontsize=8,loc='lower left')
finish(fig,"twoerrors")
