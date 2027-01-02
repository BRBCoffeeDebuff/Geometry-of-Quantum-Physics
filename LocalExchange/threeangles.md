# 85O · Three angles and one recorded bit

[Index](README.md) · [Prior work and test design](threeangles-protocol.md) · [Program](threeangles.py) · [Data](threeangles-data.csv) · [Integer certificate](threeangles-witness.csv) · [Replay](README.md#replay)

**One recorded bit can use three different rotation angles.** Imagine a small pointer initially at no. The early mode steers the pointer through an angle that depends on photon number. We read the pointer once. We never look up how many photons there were. That last detail preserves interference needed for the late decision.

At the halfway target of [85N](softalarm.md), three angles suffice to come within **0.000000027** of the best late phase contrast allowed by any quantum receiver under those timing assumptions. Two distinct early yes probabilities, even with an arbitrary assignment to the number levels, cannot get within .017 of that optimum. These are mathematical guarantees for this example. They do not estimate the accuracy of laboratory rotations.

![A three-angle early probe and the gap between lower and upper bounds as more sectors are checked](threeangles.png)

## Instructions and precise claim

Use $\eta=3/5$, mean background $\mu=1/4$ per returned mode, the pair of phase patterns in [85M](earlyink.md), and a common early alarm with contrast .096 against vacuum. Its normalized early score is $s=1/2$. For occupation $j$ rotate the amplitudes of a bit from $(1,0)$ to $(\cos\theta_j,\sin\theta_j)$, with $\sin^2\theta_j=e_j$ and $\theta_j\in[0,\pi/2]$.

| Occupation $j$ of the first half | Early yes probability |
|---|---:|
| 0 | $671/4000=.16775$ |
| 1 | $357/800=.44625$ |
| 2 or more | $1$ |

For this background the normalized coefficients of the early score are $-1,.6$ and a remaining positive sum .4. The table gives $-.16775+.6(.44625)+.4=.5$. A coherent controlled rotation can be implemented abstractly with one default rotation and conditional corrections on the vacuum and one-photon subspaces. A resolving measurement followed by classical control changes the instrument. The [related experiments](threeangles-protocol.md) motivate the operation without establishing this apparatus.

Let $V$ be the full optimum for the later plus-versus-minus test. The following intervals include all photon sectors, including the infinite tail.

$$
 .384566163223 < D_{\rm three}\le V < .384566189943,\qquad
 .3616561 < D_{\rm simple}< .3616565.
$$

$D_{\rm three}$ and $D_{\rm simple}$ optimize the second readout after their respective square-root probes, with the early answer available. The simple probe uses $.25$ on vacuum and $.75$ on every occupied level. The three-level restriction pertains to the early bit alone. The permitted final measurement is still quite general.

## Why every two-level response loses

Write $e_j$ for the probability of early yes on a definite number $j$, allowing arbitrary retained memory and even off-diagonal entries in the effect. Suppose there are at most two distinct values. For a positive early score $e_0$ must be the lower value since the other coefficients are positive and sum to one. If $e_1=e_0$ the score is at most .4. Hence at the target $e_1$ is the upper value and $e_1-e_0\ge s$.

The one-total-photon contribution to phase contrast is at most
$w_1(\sqrt{e_0e_1}+\sqrt{(1-e_0)(1-e_1)})$ by the joint-effect bound in [85M](earlyink.md). Cauchy–Schwarz applied to differences and sums of the square roots bounds the parenthesis by $\sqrt{1-(e_1-e_0)^2}$. Leave all other sectors unrestricted. For every $s>.4$ this gives

$$
 D_{\rm two}\le .4-.24576\left(1-\sqrt{1-s^2}\right).
$$

At one half the right side is below .36708. The restriction is on the **effective diagonal probabilities** of the bit. A mixture of different two-setting devices can already give more than two such probabilities. This result does not count gates, spectral eigenvalues of an arbitrary effect or the dimension of the final reader.

## Exact certificate

From the repository root run

~~~sh
python3 -S -B LocalExchange/threeangles.py --check
~~~

This reads the [saved integer triangles](threeangles-witness.csv) with the Python standard library only. No optimizer, array library or floating-point eigenvalue enters the inequalities. The normal replay also generates candidates using numerical diagonalization. The checker rejects a deliberately corrupted diagonal. The [cutoff table](threeangles-data.csv) reports rounded values for orientation.

Here is what the checker proves. In the $m$-photon block remove the positive common multiplier $w_m$ of [85M](earlyink.md), leaving the tridiagonal $X$. Write $C_j={m\choose j}$ and $S=\operatorname{diag}\sqrt{C_j}$. Then $A=SXS$ has integer entries $A_{j,j+1}=(m-j)C_j$ because $C_{j+1}=C_j(m-j)/(j+1)$. For a branch with diagonal effect $D$, let $D'=S^{-1}DS^{-1}$. This is rational. All stored entries are integers divided by $10^{18}$.

* For a lower witness $T$ check $0\le T\le D'$. Then $STS$ is a feasible joint yes effect in the original basis, contributing $w_m\operatorname{tr}(TA)$. The late rule is obtained by division on the branch support as in [85N](softalarm.md).
* For an upper witness $Z$ check $Z\ge0$ and $Z\ge A$. Hence any such $T$ gives $\operatorname{tr}TA\le\operatorname{tr}ZD'$. This last expression is linear in the early probabilities, also for a competing receiver. Check positivity by exact rational Schur elimination, requiring a zero remaining row at a zero pivot.
* Sum the bounds over both early answers and total counts 1 through 14. Zero total contributes nothing. For the simple probe evaluate the upper bound directly. For the unrestricted receiver apply the supporting-line argument of 85N with slope $-9831491/10^8$ and the exact remaining early coefficient sum. Take zero for omitted late contributions in the lower construction, add twice the three-geometric tail in the upper estimate. At cutoff 14 this adds less than $2.602\times10^{-8}$. At cutoff 12 the total gap was still below $5\times10^{-7}$.

The same universal upper witness gives $V(s')\le .433723644943-.09831491s'$ for the stated temperatures and losses. This affine inequality is an upper bound, not the entire curve.

## Testable consequence

Use one common receiver on independently randomized blanks, plus and minus waves. Pin the two-level null and the phase comparison before looking at the data. For two million launches per preparation simultaneous one-sided lower limits on the early plus-versus-blank and later plus-versus-minus differences subtract .00195 each by Hoeffding at family error .001. Keep silence, losses, unresolved events and any timing failures. Use the early lower limit divided by .192 as the conservative value of $s$. Reject two-level responses only when this exceeds .4 and the lower late limit beats the worst compatible two-level ceiling. Independently propagate calibration ranges for noise, transmission, input impurity, phase matching and the early deadline. Recompute the coefficients and the .4 threshold when noise changes. If those intervals are too wide the test is inconclusive. This constrains occupation response, assuming the photon and counters. No fundamental action scale has been inferred.
