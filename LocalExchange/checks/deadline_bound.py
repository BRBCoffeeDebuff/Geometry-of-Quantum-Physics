"""Notes 65A and 65C. Exact rational tests, standard library only."""
from fractions import Fraction as F


def first_failure(a):
    """Return the zero-based index of the first nonpositive LDL pivot, else None."""
    rows, pivots = [], []
    for i in range(len(a)):
        r = []
        for j in range(i + 1):
            v = F(a[i][j]) - sum(r[k]*pivots[k]*(rows[j][k] if j < i else r[k])
                                 for k in range(j))
            if j < i:
                r.append(v/pivots[j])
            elif v <= 0:
                return i
            else:
                pivots.append(v)
                rows.append(r)
    return None


def deadline(limit, L):
    # At dimension L+1 the leading blocks cover every earlier deadline.
    return first_failure([[(limit - int(i % 4 == 0) if i == j else 0)
                           - F(max(4-abs(i-j), 0), 16)
                           for j in range(L+1)] for i in range(L+1)])


def cycle(a, b, perfect):
    # Bit 0. Reflection of the date axis exchanges the bit guesses.
    for g in range(4):
        z = [[F(0) for _ in range(5)] for _ in range(5)]
        for k in range(5):
            z[k][k] += a if k in (0,4) else b
        for start in (0,1):
            for i in range(start, start+4):
                z[i][i] += F(3,2) - int(i % 4 == g)
                for j in range(start, start+4):
                    z[i][j] -= F(1,4)
        if perfect:
            z = [row[:-1] for row in z[:-1]]
        else:
            z[4][4] += F(1,2)
        assert first_failure(z) is None
    return 2*a + 3*b + (0 if perfect else F(1,2))


if __name__ == "__main__":
    # Slightly increase both diagonal prices to allow for rounding.
    upper = cycle(F("-.093204981594"), F("-.018693996046"), False)
    lower = -cycle(F("-.116028623325"), F("-.100447314527"), True)/4
    assert upper < F(".257508049") and lower > F(".13334979755")
    print("65A. W <=", upper, "and perfect-bit deficit >=", lower)
    assert deadline(F("1.49"), 26) == 26
    for L, lo in [(8,"1.43898155673"), (25,"1.48971622826"), (26,"1.49039712548")]:
        # Strict upper, inclusive lower. One step in the last printed decimal.
        assert deadline(F(lo), L) == L
        assert deadline(F(lo) + F(1,10**11), L) is None
        print("65C. L =", L, "ceiling in [", lo, ",", F(lo)+F(1,10**11), ")")
