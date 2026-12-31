"""Integer certificate for one infinite-dimensional vacuum probability.

The rounded solver vector is merely a candidate. Verification uses only integers,
including the coupling to the first layer outside the trial space.
"""
from math import isqrt
from common import save, read


def candidate():
    from tones import system, ground
    k=18
    v=ground(system(k,2.,"resonant"),.5,-.5,2.)[2]
    save("tones-vector",[dict(i=t//(k+1),j=t%(k+1),numerator=round(float(x)*10**14))
                         for t,x in enumerate(v)])


def certify():
    D=10**16
    E=-75940804649*10**5  # trial energy E/D
    v={(int(s["i"]),int(s["j"])):int(s["numerator"]) for s in read("tones-vector")}
    assert all(i>=0 and j>=0 for i,j in v)
    t={key:(D*(key[0]+2*key[1])-E)*a for key,a in v.items()}
    def edge(x,y,coefficient):
        t[x]=t.get(x,0)+coefficient*v.get(y,0)
        t[y]=t.get(y,0)+coefficient*v.get(x,0)
    # Ordinary upward edges, each included once even if one endpoint is absent.
    edges=set()
    for i,j in v:
        edges.update([(i,j,0),(i,j,1)])
        if i: edges.add((i-1,j,0))
        if j: edges.add((i,j-1,1))
    for i,j,axis in edges:
        if axis:
            edge((i,j),(i,j+1),isqrt((j+1)*D*D))
        else:
            edge((i,j),(i+1,j),-(isqrt((i+1)*D*D)//2))
    # v2=(sqrt(8),-1)/3, v3=(sqrt(24),-1)/5. Add -(v3 v2^T + h.c.)/5.
    for x,a,sa in [((2,0),8,1),((0,1),1,-1)]:
        for y,b,sb in [((3,0),24,1),((1,1),1,-1)]:
            edge(x,y,-sa*sb*(isqrt(a*b*D*D)//75))
    norm=sum(u*u for u in v.values())
    residual=sum(u*u for u in t.values())
    # Rounded operator residual < 5e-10, plus <=6/D for discarded edge fractions.
    assert residual*(2*10**9)**2 < norm*D*D
    assert 6*10**10<D and 20*E < -15*D
    # The normalized trial vacuum fraction is strictly bracketed.
    assert 5938804718*norm < v[0,0]**2*10**10 < 5938804720*norm
    save("tones-certificate",[dict(D=D,E=E,norm_squared=norm,residual_squared=residual,
         vacuum_numerator=v[0,0]**2,lower="0.5938804708",upper="0.5938804730")])


if __name__=="__main__":
    import sys
    if "--check-only" not in sys.argv:
        candidate()
    certify()
