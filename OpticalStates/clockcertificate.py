"""51R. Standalone verification. Standard library, exact rational inequalities."""
from fractions import Fraction as F
from math import isqrt,comb,lcm

C=(
    7547734956, 6101315413, 2318559101, -253751579, -514113838, 106574266, 226759341, -60299290,
    -127647082, 39137723, 81809850, -27563025, -56875558, 20505101, 41817457, -15870499,
    -32031399, 12657977, 25315358, -10337006, -20507826, 8604228, 16948879, -7275608,
    -14240984, 6234078, 12133070, -5402211, -10460240, 4727098, 9110571, -4171569,
    -8005934, 3708880, 7090451, -3319382, -6323305, 2988373, 5674118, -2704674,
    -5119904, 2459659, 4643015, -2246586, -4229716, 2060122, 3869191, -1896006,
    -3552830, 1750797, 3273706, -1621692, -3026200, 1506391, 2805715, -1402991,
    -2608457, 1309905, 2431277, -1225804, -2271542, 1149566, 2127035, -1080238,
    -1995881, 1017009, 1876486, -959183, -1767486, 906160, 1667707, -857422,
    -1576141, 812519, 1491909, -771059, -1414249, 732697, 1342495, -697132,
    -1276064, 664098, 1214442, -633361, -1157175, 604712, 1103864, -577966,
    -1054152, 552957, 1007723, -529539, -964293, 507579, 923611, -486959,
    -885449, 467571, 849603, -449319, -815889, 432116, 784143, -415883,
    -754214, 400549, 725965, -386048, -699274, 372320, 674028, -359312,
    -650124, 346975, 627470, -335262, -605979, 324133, 585573, -313549,
    -566181, 303475, 547737, -293878, -530179, 284730, 513452, -276003,
    -497504, 267670, 482288, -259709, -467759, 252098, 453877, -244817,
    -440604, 237846, 427905, -231169, -415747, 224768, 404100, -218630,
    -392936, 212740, 382229, -207084, -371953, 201650, 362086, -196427,
    -352607, 191405, 343495, -186572, -334732, 181919, 326301, -177439,
    -318184, 173121, 310366, -168959, -302834, 164944, 295572, -161071,
    -288569, 157332, 281812, -153721, -275289, 150233, 268991, -146862,
    -262907, 143603, 257027, -140450, -251342, 137400, 245844, -134447,
    -240525, 131588, 235377, -128819, -230392, 126136, 225565, -123535,
    -220888, 121013, 216356, -118567, -211961, 116194, 207700, -113891,
    -203566, 111655, 199555, -109483, -195662, 107373, 191882, -105323,
    -188210, 103330, 184644, -101392, -181179, 99508, 177811, -97674,
    -174536, 95889, 171352, -94152, -168255, 92460, 165241, -90811,
    -162309, 89205, 159455, -87639, -156677, 86112, 153971, -84622,
    -151337, 83168, 148771, -81748, -146271, 80361, 143836, -79004,
    -141463, 77676, 139152, -76374, -136901, 75095, 134709, -73835,
    -132576, 72586, 130504, -71334, -128500, 70033, 126585, -68374,
)
T=F(37637,10000)
PL=F(31415926535,10**10)
PU=PL+F(1,10**10)


def ceilroot(q):
    assert q>=0
    return F(isqrt((q.numerator*10**32)//q.denominator)+1,10**16)


def atan_part(d,n):
    return sum(F((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(n))


def proof(c=C):
    assert PL<16*atan_part(5,12)-4*atan_part(239,11)
    assert PU>16*atan_part(5,11)-4*atan_part(239,12)
    n=len(c)
    scale=lcm(*range(1,n,2))
    # D[j,k] = -sin(pi*(j-k)/2)/(j-k), with zero diagonal.
    d=[0 if k%2==0 else (-1 if k%4==1 else 1)*(scale//k) for k in range(n)]
    y=[(j+T/2)*v+T*sum(a*d[abs(j-k)] for k,a in enumerate(c))/(scale*PL)
       for j,v in enumerate(c)]
    norm=sum(x*x for x in c)
    B=F(sum(j*x*x for j,x in enumerate(c)),norm)
    R=sum(x*z for x,z in zip(c,y))/norm
    V=sum((z-R*x)**2 for x,z in zip(c,y))/norm
    gamma=T*(PU/PL-1)/2
    assert R<1-gamma and B<=F(1,2)
    L=R-V/(1-gamma-R)-gamma
    g=2*L+1-2*R
    h=n-R+gamma
    det=g*h-T*T/4
    assert g>0 and det>0
    u=ceilroot(V)+gamma
    q=sum(abs(x)*ceilroot(F(n-j+1,(n-j)**2)) for j,x in enumerate(c))
    v=T*q/(PL*isqrt(norm))
    value=R-gamma-(h*u*u+T*u*v+g*v*v)/det
    lower=(value-F(1,2))/T
    upper=(R+gamma-B)/T
    assert F(1044,10000)<lower<=upper<F(1045,10000)
    return dict(mean=B,rayleigh=R,residual=ceilroot(V),gamma=gamma,
                gap=g,determinant=det,tail=v/T,eigen_floor=value,
                lower=lower,upper=upper)


def binom(k,p,n=300):
    return sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(k+1))


def test():
    lo=proof()["lower"]
    end=ceilroot(1/(4096*T))
    grid=F(2,3)*ceilroot(PU/(2*16384))
    floor=lo-end-grid-F(8,1000)
    assert floor>F(8,100)
    k=0
    while binom(k+1,F(8,100))<=F(1,40):
        k+=1
    null=binom(k,F(8,100))
    assert null<=F(1,40)<binom(k+1,F(8,100))
    return dict(edge=end,mesh=grid,guarantee=floor,cutoff=k,
                size=null,power=binom(k,F(4,100)))


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    proof()
    test()
    print("Rational certificate verified.")
