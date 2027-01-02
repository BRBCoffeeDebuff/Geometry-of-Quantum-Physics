# 87T · Different winners, identical meters

[Index](README.md) · [Prior work and test design](sameall-protocol.md) · [Program](sameall.py) · [Data](sameall-data.csv) · [Sign certificates](sameall-trials.csv) · [Pairs](sameall-pairs.csv) · [Replay](README.md#replay)

**Even perfect first-turn meters cannot always tell us which branch won the hidden comparison.** Three branches suffice. Keep the gains at (.30,.30,.40). Put share .20 in the first branch, about .35263302 in the second and the rest in the third. Now swap the first two shares. The branch with the smallest adjustment changes. At a particular share in the interval proved below, all four power readings agree exactly.

| At duration 4 | Center | Port 1 | Port 2 | Port 3 |
|---|---:|---:|---:|---:|
| First preparation, winner 1 | .49551211 | .16811886 | .16811886 | .16825018 |
| Swapped preparation, winner 2 | .49551211 | .16811886 | .16811886 | .16825018 |

The table is rounded. The slightly largest deposit is in port 3 in the numerical example. This is a finite sweep. The winner labels the lowest initial score, not a meter reading.

![A crossing of two deposits away from a tie and failures of this bracket for a longer sweep](sameall.png)

## Exact counterexample

Use the [prescribed star](../PhaseRouting/README.md) with one central launch. Let $X=(.20,x,.80-x)$, $.35\le x\le .51$. Throughout this interval the three scores $X_i/p_i$ are $2/3$, at least $7/6$, and at least $.725$ respectively. The first winner is strict. Swapping the first two shares changes the winner to 2. Since links and those gains are equal, the angle-free generator transforms by the same permutation. First-turn intensities are independent of offsets. The center and third readings are therefore identical after the swap and the other two are interchanged.

Write $D(x)=q_1-q_2$. For $T=4$ the [integer residual check](sameall-trials.csv) gives

$$
 D(.35263301)<-9.0\times10^{-11},\qquad
 D(.35263304)>1.5\times10^{-10}.
$$

Each sign has an error allowance below $9\times10^{-23}$ on the unrounded rational approximation. Continuity gives an exact root between these rational inputs. At the root even the two **labeled** readings agree after interchange. This breaks universal winner recovery from the entire first deposit vector, its sum, source loss and center remainder. There is no contradiction with [local recovery almost everywhere](resolveall.md). A constructed coincidence alone gives no positive probability under a density.

## Why a crossing is plausible even without the computation

There is an independent small-duration proof. In the interaction picture for the diagonal, the path with one hop gives the amplitude

$$
 -i T B\,\mathbb E e^{-iT H_i(S)},\qquad
 B=.40/(2\sqrt3),\quad H_i(s)=\int_0^s h_{00}(u)du+d_i(1-s),
$$

where $S$ has density $2\sin^2(\pi s)$ on the unit interval. The time ordering allows only odd numbers of hops ending on a leaf. The three-hop coefficient at order $T^3$ is common to both leaves because all phases equal one at $T=0$. It cancels from their probability difference through order four. Reality of the generator makes probabilities even in $T$. The convergent series thus gives

$$
 q_1-q_2=-B^2 T^4(\operatorname{Var}H_1-\operatorname{Var}H_2)+O(T^6).
$$

The integrated part of $h_{00}-.5$ is even around the midpoint. Its covariance with $S$ vanishes. Hence the variance difference is

$$
 \left(\tfrac1{12}-\tfrac1{2\pi^2}\right)
 (d_1-d_2)(d_1+d_2-1).
$$

Here $d_1=.4$ and $d_2=x/(x+.3)$. The leading sign changes at $x=.45$, strictly inside the interval. Therefore all sufficiently short positive sweeps admit an ambiguity of this kind. This proof alone gives no specified cutoff. The separate sign certificate establishes examples at durations 1 and 4. The wide bracket fails at 8, 16 and 32. Failure of that bracket does not prove uniqueness.

## How to audit the signs

Run **python3 -B LocalExchange/sameall.py**, which includes a conventional [direct solver](resolveall.py) and a separate certificate. The latter uses integer and rational arithmetic through the sign decision. The decimal display and numerical root finder only help locate and illustrate the bracket.

1. Use coordinates $(c_0,\sqrt3 c_1,\sqrt3 c_2,\sqrt3 c_3)$, where $c$ is the physical column. The generator has off-diagonal coefficients $v/3$ and $v$, $v=.2(1+\cos(\pi(2s-1)))$. Its exact flow is isometric in the norm with squared weights $1,1/3,1/3,1/3$. This norm is bounded by the sum of absolute real and imaginary components.
2. Subdivide into 16 equal segments with local coordinate $u\in[0,1]$. Approximate the real matrix in the equation $P'=-i H P$ including $T/16$. Bound $\pi$ using Machin's identity and alternating arctangent sums. For the degree-46 cosine use remainder $4^{48}/48!$, angle error below $10^{-42}$ and coefficient floors. With scale $B_0=10^{42}$, the sum of absolute coefficient rounding losses in the cosine is bounded by $47\cdot24/B_0$. The program adds the final matrix rounding costs as well.
3. Form a degree-25 trial polynomial by a rounded recurrence, joining endpoints exactly. Recompute **all** coefficients of $P'+i H_{\rm approx}P$, including the discarded tail. Sum their absolute real and imaginary parts. Add the uniform matrix error times the coefficient mass of $P$. These dominate the integral of the true residual on the segment. Variation of constants and exact isometry allow summing the bounds with no amplification. If the result is $E$, each physical probability has error at most $E(2+E)$, and a difference costs twice this.
4. The trial file retains the exact rational approximate differences. The floating integrator differed by less than $8\times10^{-13}$ in individual intensities on all certificate inputs. At $T=1$ the narrower verified root interval is (.44399795,.44399798).

## What an apparatus could test

Prepare both shares on a programmable analog device. Check the sign change by scanning $x$ and calibrate the equal links, gain equality, share commands, center and all three meters independently. At $T=4$ the endpoint differences are about −.00002169 and +.00166413. The smaller magnitude narrowly exceeds twice the assumed $10^{-5}$ single-channel budget. With simultaneous hard bounds a measured difference greater than .00002 in magnitude certifies its sign. The left endpoint is **not guaranteed** to clear that threshold under all allowed errors. Reducing the budget to .000005 per channel would guarantee it for ideal endpoint values. Two complete launches suffice for the two signs with certified symmetry. Use swapped trials to check the symmetry separately. Record gaps and saturation. A finite experiment cannot certify equality at an isolated real input.

Changing the first gains to .31 and .29 breaks the symmetry. The $T=4$ candidate pair then differs by .000324 in the center. At $T=1$ the difference is only .00000268, below the stated resolution. The wave model and quantum occupation expectations give identical results. A fixed action quantum and a detector click remain unexplained. The next test needs finite resolution and a distribution of preparations.
