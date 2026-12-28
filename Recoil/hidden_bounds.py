"""28I. Intermediate value and score certificate using outward rational enclosures."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import csv
from train_bounds import S, I, PI, const, trig

B=Q(29,16)
LO=Q(13636334502549,10**13)
HI=Q(13636334502550,10**13)


def prove():
    u=trig(B,1,0)*trig(B,0,0)
    w=trig(B,1,0)*trig(B,0,1)
    v=trig(B,0,1)*trig(B,1,1)
    den=u.square()+const(2)*w.square()+v.square()
    assert den.a>0 and w.b<0

    def F(c):
        return u*trig(c,1,0)*trig(c,0,1)+v*trig(c,1,1)*trig(c,2,0)

    left,right=F(LO),F(HI)
    assert left.a>0 and right.b<0
    # Over this C interval, every sin and cos has absolute derivative < 2 in C.
    delta=PI*const(2*(HI-LO))

    def t(n,y):
        return trig(LO,n,y)+I(-delta.b,delta.b)

    x,y=w*t(1,0),w*t(1,1)
    a,z=u*t(0,1),v*t(2,0)
    empty,all_=u*t(0,0),v*t(2,1)
    base=-(empty.square()+all_.square())*const(Q(1,2))-x.square()-y.square()
    base=base-const(Q(1,4))*(a.square()+z.square())
    root=isqrt(3*S*S)
    amp=I(root,root+1)*(x*a-y*z)
    # Divide only positive denominator intervals, outward rounding the reciprocal.
    inv=const(Q(S,den.b),Q(S,den.a))
    base,amp=base*inv,amp*inv
    peak=base+amp
    assert peak.a>const(Q(11498294,10**8)).b and base.b<0
    # On pair 12 the bit-level separability test. The other two pairs have zero hopping.
    margin=((empty.square()+a.square())*(all_.square()+z.square())-
            (x.square()+y.square()).square())*inv.square()
    assert margin.a>0
    values=dict(F_left_times_1e14=left*const(10**14),F_right_times_1e14=right*const(10**14),normalizer_squared=den,third_angle=PI*const(LO,HI),
                incoherent=base,cosine=amp,coherent=peak,pair12_margin=margin,
                single_product=x*a*inv,double_product=y*z*inv)
    return [(k,*v.report()) for k,v in values.items()]


if __name__=="__main__":
    rows=prove()
    with Path(__file__).with_name("hidden-bounds.csv").open("w",newline="") as f:
        csv.writer(f,lineterminator="\n").writerows([("quantity","lower","upper"),*rows])
    print("Certified opposite endpoint signs and positive score.")
