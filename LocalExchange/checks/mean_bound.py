"""65D. Bound the entire half-line, including every slot beyond the cut."""
from fractions import Fraction as F
from deadline_bound import first_failure


def test(N, ceiling, upper):
    # N >= 32. The tail pays 1/2 and gains at most 6/16 in cut diagonals.
    assert N >= 32
    if upper:
        assert F(3,2) - F(1,2) + F(6,16) < ceiling
    a = []
    for i in range(N):
        row = [-F(max(4-abs(i-j), 0),16) for j in range(N)]
        row[i] += ceiling + F(min(i,32),64) - int(i % 4 == 0)
        if upper:
            row[i] -= sum(F(4-(j-i),16) for j in range(N,i+4))
        a.append(row)
    return first_failure(a)


for size in (64,80):
    assert test(size,F("1.39316953806"),False) is not None
    assert test(size,F("1.39316953807"),True) is None
    print(size,"sites certify 1.39316953806 <= optimal capped score < 1.39316953807")
