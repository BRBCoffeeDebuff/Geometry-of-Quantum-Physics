"""Shared table and plotting conventions for the absorption studies."""
import csv
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def save(name,rows):
    with (ROOT/(name+".csv")).open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:format(v,".13g") if isinstance(v,float) else v for k,v in row.items()})


def read(name):
    with (ROOT/(name+".csv")).open() as f:
        return list(csv.DictReader(f))


ink,blue,orange,gray,green="#12394c","#355f99","#b74416","#546d7a","#067363"


def style(plt):
    plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,
                         "text.color":ink,"xtick.color":ink,"ytick.color":ink,
                         "axes.labelcolor":ink,"axes.edgecolor":ink})

def trial_plan(tag,bad,good,bias,seed,alpha=.01,power=.95):
    """Sufficient iid design, including adverse probabilities on both sides."""
    import numpy as np
    from scipy.stats import binom
    p,q=bad+bias,good-bias
    if not 0<p<q<1:
        raise ValueError("no usable upper-tail comparison")
    def check(n):
        k=int(binom.isf(alpha,n,p))+1
        size,hit=binom.sf(k-1,n,p),binom.sf(k-1,n,q)
        if size<=alpha and hit>=power:
            return k,size,hit
    lo,hi=0,1
    while check(hi) is None:
        lo,hi=hi,hi*2
    while lo+1<hi:
        m=(lo+hi)//2
        if check(m):
            hi=m
        else:
            lo=m
    k,size,hit=check(hi)
    rng=np.random.default_rng(seed)
    return [dict(test=tag,case=name,bias=bias,adverse=rate,launches=hi,cutoff=k,
                 size=size,power=hit,replications=50000,
                 rejected=np.mean(rng.binomial(hi,rate,50000)>=k))
            for name,rate in (("bound",p),("design",q))]
