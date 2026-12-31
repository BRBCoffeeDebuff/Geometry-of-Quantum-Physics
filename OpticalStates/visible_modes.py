"""40V. Independent finite Fermi sea expansion in normalized current occupations."""
from functools import lru_cache
from math import sqrt
import numpy as np


def occupations(total,maximum):
    if not total:
        yield ()
        return
    for k in range(min(maximum,total),0,-1):
        for rest in occupations(total-k,k):
            yield (k,)+rest


def expand(H):
    """Return the photon counts by an explicit Slater-determinant calculation.

    Bits stand for half-integral modes from -N+1/2 to N-1/2.
    A partition is a descending tuple of positive bosonic frequencies.
    """
    N=len(H)
    vacuum=(1<<N)-1
    outgoing={}
    for i,h in enumerate(H):
        state=vacuum^(1<<i)^(1<<(i+N))
        outgoing[state]=(-1)**(N-1-i)*h/sqrt(N)

    @lru_cache(None)
    def create(key):
        if not key:
            return {vacuum:1.}
        shift=key[0]
        scale=sqrt(shift*key.count(shift))
        result={}
        for word,a in create(key[1:]).items():
            # Sum all moves of one occupied fermion up by 'shift'.
            active=word & ~(word>>shift) & ((1<<(2*N-shift))-1)
            while active:
                source=active & -active
                active-=source
                target=source<<shift
                sign=(-1)**((word & (target-2*source)).bit_count())
                new=word^source^target
                result[new]=result.get(new,0.)+a*sign/scale
        return result

    events=[]
    for p in occupations(N,N):
        state=create(p)
        assert abs(sum(a*a for a in state.values())-1)<1.e-11
        overlap=sum(a*outgoing.get(word,0.) for word,a in state.items())
        events.append((p,float(abs(overlap)**2)))
    create.cache_clear()
    return events


def compare(H,cut=.2):
    N=len(H)
    prob=expand(H)
    measured=np.zeros(N+1)
    hard=clicks=total=0.
    for p,weight in prob:
        total+=weight
        k=sum(j/N>=cut for j in p)
        hard+=weight*(k>=2)
        clicks+=weight*(1-2*.6**k+.2**k)
        for j in p:
            measured[j]+=weight
    direct=np.zeros(N+1)
    direct[N]=abs(np.mean(H))**2
    for j in range(1,N):
        direct[j]=np.sum(abs(H[j:]-H[:-j])**2)/(N*j)
    err=max(abs(measured-direct))
    assert max(err,abs(total-1))<1.e-10
    return dict(N=N,cut=cut,partitions=len(prob),mass=total,one=measured[N],
                mean=measured.sum(),two_visible=hard,clicks=clicks,error=err),prob
