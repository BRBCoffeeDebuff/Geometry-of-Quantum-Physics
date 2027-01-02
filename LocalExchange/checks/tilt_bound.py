"""64K. Integer counts and rational enclosures for both block tests."""
from math import comb, factorial
from fractions import Fraction as F

# One-letter trials with 3 left letters and 1 right letter.
# Index each surviving history by how many right outcomes it contains.
survive = [1]
first = 0
for j in range(1, 1025):
    nxt = [0]*(j+1)
    first *= 4
    for k, count in enumerate(survive):
        nxt[k+1] += count
        if j-4*k < 54:
            nxt[k] += 3*count
        else:
            assert count == 0 or j-4*k == 54
            first += 3*count
    survive = nxt
assert sum(survive)+first == 4**1024
ideal = F(first,4**1024)
assert F(3270706,10**7) < ideal < F(3270707,10**7)

# Positive Taylor terms lower-bound exp(x) at positive x.
ep=F(1024,1000)
x=(54-4-3*ep)/(3*(4+ep))
null=1/sum(x**k/factorial(k) for k in range(30))
assert null < F(4444121,10**8)

def rejects(p):
    return sum(comb(64,k)*p**k*(1-p)**(64-k) for k in range(11,65))

# Each rejection tail is increasing by coupling to 64 fixed uniforms.
assert rejects(F(4444121,10**8)) < F(112,10**6)
assert rejects(F(3270706,10**7)) > F(9983,10**4)
print('Wave upper bound',float(null),'photon probability',float(ideal))
print('Conditional size < .000112 and ideal power > .9983')
