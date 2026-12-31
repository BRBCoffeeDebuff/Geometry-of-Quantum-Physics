# An exact scalar compatibility test for all 27 patterns

[Reader](onebound.md) · [Protocol](onebound-protocol.md) · [Checks](onebound-check.md)

## Hypotheses and conclusion

Supply one trusted qubit with any equatorial input. In the target device multiply its transverse vector by $V\in[0,1]$, apply the [49C channel](phaseprice-proof.md), choose the common $X$ or common $Y$ measurement on the three outputs and register each sign independently with probability $e\in[0,1]$. Retain all 27 records. The comparator measures the supplied qubit once, **before** learning the setting and with no access to its preparation label. It may process its classical result arbitrarily after the choice. All original signs and missing positions must have their right probabilities.

Put $C=1/\sqrt2$, $d=1-e$ and take the rates and contrasts from [49X](partialsigns-proof.md) in the following order.

$$
 r=(5e^3/8,\ 9e^2d/4,\ 3ed^2,\ 3e^3/8,\ d^3+3e^2d/4),\qquad
 c=(39/40,\ 5/6,\ 5/8,\ 1/8,\ 0).
$$

Define
$$g(t)=\begin{cases}
1-\sqrt{1-t^2},&0\le t\le C,\\
1-\sqrt2+t,& C\le t\le1.
\end{cases}$$

**Theorem.** The comparator succeeds if and only if
$$F(e,V)=\sum_i r_i g(Vc_i)-(1-C)\le0.$$

Necessity is the optimized [49Y inequality](fivescores-proof.md), using only four diagonal inputs. For sufficiency construct a joint measurement. All categories can be refined back to their original records by independent draws as proved in [49X](partialsigns-proof.md).

### Locating the boundary

$F$ increases strictly with $V$ for $e>0$. It also increases strictly with $e$ for $V>0$. To see the latter, use the mixed state's record probabilities. Each individual record has an effect $p(I+t M)$ with signed $t$ on the chosen axis. Erasing further signs independently makes the new $t$ the conditional mean of the old signed value. The function $t\mapsto g(|t|)$ is convex. Jensen's inequality gives monotonicity. In the completely blank outcome after a genuine reduction of positive efficiency, opposite nonzero signed values contribute with positive probability and cancel by symmetry. This makes the inequality strict.

Let $e_0$ solve $F(e_0,1)=0$. Direct substitution gives $.66<e_0<.67$. Numerically $e_0=.6655393306\ldots$. For $e\in[e_0,1]$ let $v$ solve $F(e,v)=0$. Since $F(1,.9)<-.0009$, we have $.9<v\le1$. The first two categories then have targets $t_i=v c_i>C$ and the other three have $t_i<C$. Also $F(.76,.965)>.001$, so $v<.965$ whenever $e\ge.76$. These coarse comparisons can be checked by squaring the positive radicals or with the interval test in [the check](onebound-check.md).

### Matching stronger and weaker answers

Abbreviate the first two rates by $h,p$ and set $R=h+p=e^2(18-13e)/8$. On $[.66,1]$ this is greater than $1/2$ by its derivative and endpoint values. Call the first two categories strong. Pair every weak category $j$ with a strong one. For that pair give the weak axis component $t_j$ and the strong axis component $b_j=\sqrt{1-t_j^2}$. Pair the remaining strong answers together at component $C$ on each axis. Both kinds of vectors have length one.

On the first axis the available strong components, with the probability masses they can serve, are

| Component | Available mass |
|---|---:|
| $1$ | $r_5$ |
| $b_4$ | $r_4$ |
| $b_3$ | $r_3$ |
| $C$ | $2R-1$ |

The masses total $R$. The sum of these components times their masses is precisely $h t_1+p t_2$. This follows by inserting the two branches of $g$ in $F(e,v)=0$. We must still split that total correctly **between** the two strong categories.

Allocate mass $h$ first. Taking the smallest components gives mean no larger than the overall mean, itself at most $t_1$. Taking the largest gives mean at least $t_1$, as follows.

1. If $h\ge1-R$, the remaining mass $p$ can all receive $C\le t_2$. The total identity gives the claim.
2. If $h\le r_4+r_5$, the top $h$ all receive at least $b_4\ge\sqrt{63/64}>.992>t_1$.
3. Otherwise $r_4+r_5<h<1-R$. Here $.76<e<.87$. Indeed $(r_4+r_5)/h=.6+1.2d/e+1.6(d/e)^3$ decreases and is above one at .76. Also $h+R=2.25e^2-e^3$ increases and exceeds one at .87. Thus $(r_4+r_5)/h>.77$, $v<.965$ and $b_3>.797$. The top mean exceeds $.77(.992)+.23(.797)>.965(39/40)\ge t_1$.

Interpolate between the two allocations to attain exactly $h t_1$. The remaining mass gives $p t_2$ by the total identity. This includes $p=0$ by omission of that row.

### From allocations to a positive parent

Use the allocated masses for the two strong rows against each weak column. Transpose for the reverse pairs. If the shares of the last column of the allocation table are $a_1,a_2$, fill the strong-by-strong block with $a_i a_j/(2R-1)$. Set the weak-by-weak block to zero. This gives a symmetric probability matrix with row sums $r_i$. For each block use the pair of components specified above with four equally likely sign choices. The resulting joint effects are exactly those of the [49X disk criterion](partialsigns-proof.md). Their positivity, normalization and prescribed marginals prove sufficiency at the boundary.

At any lower visibility shrink all parent Bloch components by $V/v$. At $e<e_0$ use the parent at $(e_0,1)$, shrink by $V$, and independently retain each available sign with probability $e/e_0$. This reproduces the full erasure channel, including the case $e=0$.

## Limits of the criterion

**Where attenuation occurs matters.** Here $V$ is part of the target device. If instead the identical preparation is attenuated by a known factor $a>0$ before either apparatus receives it, equality of two affine record laws on that smaller disk still forces equality on the full disk. Four diagonal probes already span the affine coordinates. The common attenuation may destroy experimental power. It does not change exact compatibility. At $a=0$ the two devices see just one state.

**An explicit counterexample to unrestricted sufficiency.** Suppose both perpendicular measurements report a sharp sign with mass .1 and a sign of contrast .65 with mass .9. The scalar test passes since $.1g(1)+.9g(.65)<1-C$. A sharp component exhausts the unit length on every block where it appears. It cannot meet another sharp one or supply any contrast to the other axis. Only .8 mass remains for weak pairs and their mean contrast per launch is at most $.8C<.9(.65)$. A joint measurement is impossible. The allocation step is essential.

This result concerns a prescribed quantum input, a particular channel and two common choices. It neither asserts locality for arbitrary unknown states nor derives the qubit disk from a geometry of spacetime.
