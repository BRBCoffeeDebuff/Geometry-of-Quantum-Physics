# 85X · Two groups and the center can test the whole array

[Index](README.md) · [Prior work and test design](twogroups-protocol.md) · [Program](twogroups.py) · [Data](twogroups-data.csv) · [Curves](twogroups-curve.csv) · [Paired tests](twogroups-trials.csv) · [Replay](README.md#replay)

Split the outputs into two randomly chosen groups. Add up **actions** in each group and keep the center reading. Use exactly the same grouping on one more independent launch. Then draw a new grouping for the next pair. From these readings we can estimate the sharing of the entire array and test a simplified version of the [many-port inequality](manymeters.md).

For the three-port model at duration eight the resulting population floor is .01179 using the simulated moments. Individually resolving every mean gives .03001. A simpler first attempt gave zero. Both positive numbers are much smaller than the simulated sharing score .62145.

![A straight lower bound on the curved requirement and the loss in reducing individual readings to groups.](twogroups.png)

## Four measured quantities

Let $L,H$ be the sums in the two groups. Assign each port by a separate fair coin, independently of all physical variables. Keep trials with an empty group. Define $V=L+H=1-q_0$ and $Z=L-H$. Record the first launch and a second launch with primes. Write $a_i=\mathbb E q_i$ and use

$$
 A=\mathbb E V,\qquad C=\mathbb E[V(1-V)],\qquad
 R=\mathbb E[ZZ']=\sum_i a_i^2,\qquad
 S=\mathbb E[4LH]=\sum_{i\ne j}\mathbb E[q_iq_j].
$$

Averaging the products of independent random signs kills every off-diagonal term in $Z^2$ and $ZZ'$. The identity $4LH=V^2-Z^2$ then gives $S$. For $R$ the two launches must also be statistically independent given the grouping, with the same underlying law. These are [known random projection identities](twogroups-protocol.md). A coherent recombination of amplitudes can create extra cross terms and is not the sum required here.

## A formula requiring no fitted curve

Use the sensitivity bound $K$ from [85W](manymeters.md), $n=2m-2$, $\rho=\sqrt{(n-1)/(2m)}$ and
$$
 b_*=\frac{\cos^{n-1}(1/(2K\rho))}
 {4K\rho\,\mathrm{Beta}(1/2,n/2)}
$$
when $1/K\le\pi\rho$. Use zero for this simplified test if the ramp extends beyond that range. Define
$$
 U=\frac{A+\sqrt{(m-1)(mR-A^2)}}{m}.
$$
Then
$$
 S+C\ \ge\ b_*\,\big[A-(2U-1)_+\big].
$$

**Why the curve is concave.** Let $h(t)=\sin^2(\pi\,\mathrm{clip}(t,0,1)/2)$. In 85W the mean $a$ and required product $B(a)$ are averages of $h$ and $h(1-h)$ at $t=b+Ks$. In the unsaturated range differentiate both in $b$ and divide. This gives
$$
 B'(a)=\frac{\int (1-2h(t))h'(t)f((t-b)/K)\,dt}
 {\int h'(t)f((t-b)/K)\,dt}.
$$
The latitude density $f$ is log concave on its interval, zero outside. As $b$ increases the normalized weights in the denominator move right in likelihood-ratio order. On the overlap the ratio of a later to an earlier density is increasing by concavity of $\log f$. Outside, only the earlier weight can extend to the left and only the later to the right. Common multiplication by $h'$ preserves this ordering. The normalized weights therefore cross at most once from smaller to larger. The average of the decreasing function $1-2h$ cannot increase. Thus $B$ is concave, symmetric about $1/2$ and zero at its endpoints. For $K=0$ concavity follows directly from $B(a)=a(1-a)$.

Chords give $B(a)\ge 2B(1/2)\min(a,1-a)$. On the balanced ramp the latitude density is at least $f(1/(2K))$. Integrating $\cos^2(\pi Ks)/4$ across the ramp gives $1/(8K)$, so $2B(1/2)\ge b_*$. At most one $a_i$ exceeds half. Their folded sum is $A-(2\max a_i-1)_+$. Finally $R\ge M^2+(A-M)^2/(m-1)$ at $M=\max a_i$, giving $M\le U$. This proves the rule. The weaker chord estimate $\sum\min(a_i,1-a_i)\ge A-R$ also holds but fails to give a positive corrected floor in the first two rows below.

## Tests

| Ports and duration | All means | Two groups | Simulated $S$ |
|---|---:|---:|---:|
| 3 at 8 | .03001 | .01179 | .62145 |
| 3 at 32 | .00685 | .00268 | .37784 |
| 3 at 128 | .00325 | .00208 | .10546 |
| 4 at 32 | .02139 | .01140 | .40506 |
| 8 at 32 | .02893 | .01179 | .54577 |

[The simulation](twogroups.py) reuses the validated [85W propagator](manymeters.py). It compares exact enumeration of all groupings with independent random pairs drawn from its 1,024 weighted grid cells. At duration eight, 65,536 pairs with seed 85024 gave $R=.31542$ with standard error .00142 and $S=.62102$ with standard error .00142. The exact grid values were .31489 and .62145. Sampling errors describe the resampling experiment only.

[Broken controls](twogroups-trials.csv) show that changing grouping for the second launch sends the expected cross product to zero, and reusing the same launch measures $\mathbb E\sum_i q_i^2$ instead. Always putting every output in the same group gives zero apparent sharing. A single connected port correctly gives a zero floor. An exclusive random output with exactly the same per-port means as the first row has the same cross-run statistic, yet $S=C=0$ and violates the required gross floor .04166. The latter example separates agreement of the means from a continuous transfer mechanism.

## Finite-sample comparison

Preselect the three-port duration-eight test with a calibrated upper sensitivity. Use $N$ independent pairs. For simultaneous 99% coverage take $\epsilon=\sqrt{\log(800)/(2N)}$. Subtract $\epsilon$ from the observed $A$, and add $2\epsilon,\epsilon/4,\epsilon$ to $R,C,S$ respectively, by their ranges. Add separate calibration margins, bound estimates by physical ranges and use conservative values for missing events. With $A_L$ the resulting lower bound and $R_U$ the upper bound, use $U(A_L,R_U)$ if $R_U<A_L^2$ and $\sqrt{R_U}$ otherwise. This follows by replacing $A-M$ in the sum-of-squares inequality by $(A_L-M)_+$. If $mR_U<A_L^2$, check data consistency first. Reject only if the upper $S+C$ falls below the conservative right side.

At one million pairs $\epsilon<.00183$. With .001 additional error per statistic, estimates near the matched exclusive example still have $U<.5$, a required sum above .041 and an upper observed sum below .005. This is an illustrative precision calculation. The required independence, calibration and fair grouping are genuine experimental costs. The next question is whether a fixed partition alone can provide a useful test when the entire score need not be recovered.
