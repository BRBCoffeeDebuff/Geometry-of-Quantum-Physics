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


def witness(mix, x, y):
    """A rational feasible measurement, scored directly on both windows."""
    alpha = F(mix)
    diag = [F(0)] * 5
    score, advantage = F(0), F(0)
    rows = []
    for g in range(4):
        a, b, c, d = map(F, x if g == 0 else y)
        v = [a, c, c, c, d]
        if g:
            v[g] = b
        weight = (alpha if g == 0 else (1-alpha)/3)/2
        for bit in range(2):
            rows.append((weight, g, bit, v[:]))
            diag = [q + weight*t*t for q, t in zip(diag, v)]
            v[0], v[-1] = v[-1], v[0]
    # Divide every weight by the largest diagonal and fill each missing
    # diagonal with a single-date output. All off-diagonals are removed
    # on normalization by the five phase roots in the note.
    scale = max(diag)
    for j, q in enumerate(diag):
        v = [F(i == j) for i in range(5)]
        rows.append((scale-q, j % 4, int(j == 4), v))
    filled = [F(0)] * 5
    for weight, g, bit, v in rows:
        w = weight/scale
        assert w >= 0
        filled = [q + w*t*t for q, t in zip(filled, v)]
        advantage += w*(-1)**bit*(v[0]**2-v[4]**2)/2
        for start in (0, 1):
            guess = start + (g-start) % 4
            score += w*(v[guess]**2/4 + sum(v[start:start+4])**2/16)
    assert filled == [1]*5
    return advantage, 3-score


def primal():
    t, loss = witness(".7796452623590943",
        ("1.3755595373822143",".28757451064118283",".28757451064118283",".3283838594036394"),
        ("1.159541791615576","3.235475396475725","1.0649666381085243",".8096065918067493"))
    bit, perfect = witness(".8481448747100083",
        ("1.4142135623730951",".2526188504824115",".2526188504824115","0"),
        ("1.4142135623730951","3.958532778097731","1.22808901142093","0"))
    assert bit == 1
    return t/2-4*loss, perfect


if __name__ == "__main__":
    # Slightly increase both diagonal prices to allow for rounding.
    upper = cycle(F("-.093204981594"), F("-.018693996046"), False)
    lower = -cycle(F("-.116028623325"), F("-.100447314527"), True)/4
    assert upper < F(".257508049") and lower > F(".13334979755")
    w, d = primal()
    assert F(".25750804866") < w <= upper < F(".25750804868")
    assert lower <= d < F(".13334979756")
    print("65A. .25750804866 < W_max < .25750804868")
    print("65A. .13334979755 < perfect-bit minimum < .13334979756")
    assert deadline(F("1.49"), 26) == 26
    for L, lo in [(8,"1.43898155673"), (25,"1.48971622826"), (26,"1.49039712548")]:
        # Strict upper, inclusive lower. One step in the last printed decimal.
        assert deadline(F(lo), L) == L
        assert deadline(F(lo) + F(1,10**11), L) is None
        print("65C. L =", L, "ceiling in [", lo, ",", F(lo)+F(1,10**11), ")")
