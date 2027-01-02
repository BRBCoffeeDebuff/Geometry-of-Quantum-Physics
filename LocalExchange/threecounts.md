# 78Q · Count the extra reports

[Index](README.md) · [Prior work and test design](threecounts-protocol.md) · [Program](threecounts.py) · [Data](threecounts-data.csv) · [Weights](threecounts-weights.csv) · [Wave examples](threecounts-witness.csv) · [Partitions](threecounts-mesh.csv) · [Samples](threecounts-samples.csv) · [Sensitivity](threecounts-stress.csv) · [Trials](threecounts-trials.csv) · [Replay](README.md#replay)

**Keep the number of extra reports.** A good launch gets zero errors. A blank or a double gets one. A triple gets two. That small change rescues the [failed wiring experiment](reroute.md). It tests a family of wave models in which the receivers can share a clock and see an unknown common angle.

![A triple costs two errors. If some triples look like doubles the lower bound on errors steadily falls.](threecounts.png)

In the ideal photon calculation a missed photon is the only error. With 95% efficiency this means five errors per hundred launches. The wave family must average at least $100/7$, about **14.29**. The figure allows one additional error per hundred in the adverse direction on each side. This is a mathematical comparison with simulated controls. No instrument has established the independence or optical accuracy assumed here.

## What to record

Use [78P's selected wiring](reroute-wiring.csv), the rows marked private_A. Record every setting, all four flags in a common fixed gate and any faults. A supported output is one with nonzero probability in the ideal state. Count their marks $n$. A guard is a port predicted dark in that setting. Measure it too. The launch cost is
$$
 L=\max\{|n-1|,\ \mathbf 1_{\text{any guard mark}}\}.
$$
Thus a guard never conceals an error. A valid mark plus a guard costs one. Three supported marks plus a guard cost two. No mark needs a special weight because of its name. At setting 5 just two outputs are supported, so three supported marks are geometrically impossible.

For the photon use a single excitation in $(0,1,-1,0)/\sqrt2$ with the seven specified bases after permutation. Uniform efficiency $\eta$ gives probabilities $\eta|u\psi|^2$, a blank with probability $1-\eta$ and no ideal multiple flags, hence $\mathbb E L=1-\eta$.

For the competing wave model use the [78O phase assumptions](twoplates.md#the-two-preparations) with one private plate at A. Every supported name must give the same waveform at its two appearances up to a scalar phase. The physical apparatus, including any visible side channels, must satisfy this for all admitted modes. A common fresh uniform angle rotates the whole source waveform. A second fresh independent uniform angle rotates every mode arriving at A, which receives 13 and 28 in their respective settings. Conditional on any prior hidden state, neither rotation is known to the receivers before the wave arrives. Synchronized phase-sensitive local readers of arbitrary resolution are allowed.

## Why two errors are necessary and sufficient

Condition on all prior variables and sample common bits for the two private paths. This is valid because the private rotation makes their actual flags independent of the other ports and their two marginals equal. For remaining paths, the *means* still agree between the two appearances by the common rotation. Assign positive signs to settings 4, 5, 7 and negative signs to 1, 2, 3, 8. All remaining paths cross from one side to the other. If $b_{13},b_{28}$ are the fixed private bits, the signed sum is
$$
 \sum_v s_v(\mathbb E n_v-1)=1-2b_{13}-2b_{28}.
$$
Whatever those bits, this is odd and has magnitude at least one. The triangle inequality bounds that magnitude by $\sum_v\mathbb E|n_v-1|$. Before each gate select a setting uniformly after commitment. On removing the conditioning,
$$
 \boxed{\mathbb E L\ge1/7}.
$$
This proof needs no simultaneous assignment of the unrotated bits.

Suppose instead a triple at setting $v$ costs $c_v$ between one and two, with other costs unchanged. Let $c_*$ be the smallest of the six relevant costs. Every launch costs at least $(c_*/2)|n-1|$. The exact lower bound is then **$c_*/14$**. Here are matching examples in the wave family.

| Where to put the triple | Always answering | Half of launches at each end |
|---|---|---|
| 1 | 13 | 15, 17, 24, 25, 48, 78 |
| 2 | 28 | 15, 17, 24, 25, 34, 37 |
| 3 | 13, 25 | 34, 37, 48, 78 |
| 4 | 48 | 15, 17, 24, 25, 34, 37 |
| 7 | 17, 25 | 34, 37, 48, 78 |
| 8 | 15, 28 | 34, 37, 48, 78 |

On each row all other names stay silent. The two half-rate paths at the indicated setting answer **together**. Everywhere else the half-rate paths, if present, are complementary. Thus there is exactly one valid answer at six settings. At the remaining one there is a triple half the time and one answer otherwise. Put the triple wherever it costs least. This works for the allowed family by selecting small fixed phase signs in the [78P harmonic construction](reroute.md) for that row. The [witness file](threecounts-witness.csv) supplies the actual signs. These are alternative apparatus imperfections. They need not all occur in the same apparatus. The construction uses distinguishable input powers, and neither private path is ever a half-rate path.

Giving even **one** of these six settings the original triple cost of one halves the guarantee. This explains why a meter that only knows whether a launch was good is vulnerable. A recorder that keeps only the first flag can turn the explicit one-or-three cases into a perfect sole rate.

## The whole photon distribution

Above $6/7$ efficiency the uniform-loss photon mean cost is below the bound, so matching all records is impossible. At $6/7$ the [fourteen cards of 78H](lostone.md) still apply. Permuting a path changes its address at both ends. Each occurrence of name $e$ is on $12|u_e\psi|^2$ cards. Two cards leave each setting blank. A shared random card and local power lookup implement this distribution even with the private phase. The program verifies every flag pattern again in the new wiring. Extra common blanking achieves every smaller efficiency. Hence the **complete-law threshold is exactly $6/7$** within this family. Zero plates fail, since [78N](sharedclock.md) copies the full law at unit efficiency after any such permutation. One is minimal for this version. The original wiring with B private instead has threshold $8/9$.

## A prospective decision with memory allowed

Fix 2,048 scheduled launches. Reject the specified classical family if **the sum of costs is at most 192**. Require independent calibration of photon efficiency .95, purity and gate timing. Bound the conditional probability per gate of any adverse change of the entire record by .005 on either side. This covers dark events, spurious coincident light, dead time, incomplete reset and any misregistration within the budget. A fault can change the cost by two. Thus the conditional mean cost is at least $1/7-.01$ in the wave model and at most .06 for the photon reference.

Here is the calculation. Normalize to $Y=L/2\in[0,1]$. Put $a=1/14-.005$, $b=.03$ and $N=2048$ launches. For $\lambda<0$, convexity gives
$$
 \mathbb E[e^{\lambda Y}\mid\mathrm{past}]\le
 1+(e^\lambda-1)\mathbb E[Y\mid\mathrm{past}]
 \le 1-a+a e^\lambda .
$$
Iterate and optimize the exponential Markov bound to get $\exp[-N D(x\|a)]$ for a downward deviation of the average to $x<a$, where $D(x\|a)=x\log(x/a)+(1-x)\log[(1-x)/(1-a)]$. Reverse direction using $\lambda>0$ and $b$ for the photon tail. The threshold uses $x=192/(2N)$ and the photon failure event starts at $193/(2N)$. Bound on false rejection **.000919**, protected power **at least .99985**. With .001 joint calibration risk, the prospective total allocated since 77S is .038. Other costs, faults and sample sizes are sensitivity checks only. A low cost challenges the stated wave family. It does not distinguish a new geometric theory from quantum mechanics.

Several tolerances matter.

* Check the four separate readouts with independently programmed simultaneous test pulses and every relevant guard combination. If a triple is reduced to a double with probability at most $r$ conditional on that input and the prior state, use $c_*=2-r$ before other faults. If all three merge to a single report instead, the guarantee can disappear. The [sensitivity table](threecounts-stress.csv) recalculates thresholds for hypothetical calibrations. The 192 cutoff requires the original budget.
* Verify optical routing, losses, and admitted pulse shapes, as well as angular independence and privacy. If the joint choice law differs from the stipulated one in total variation by at most $\epsilon$ conditionally on past and hidden variables, the additional mean cost error is at most $2\epsilon$ by the bounded range. This is a sufficient tolerance, often demanding. A finite grid and a continuous angle have total variation distance one, irrespective of the number of grid points. A power scan or averaged fringe cannot certify these assumptions.

## Reproduction and interpretation

Run **python3 LocalExchange/threecounts.py** with the [recorded environment](README.md#replay), seed 78017. Independent linear programs allowing arbitrary joint unrotated flags agree in exact rational checks on all 64 patterns of double costs and on five uniform weights. The six optical realizations, the common-only control and the card model agree with direct propagation to below $10^{-9}$ on 16, 256 and 1,024 angular cells. In 50,000 independent launches per setting per case the largest flag probability discrepancy was .00592. Endpoint Bernoulli comparisons in the trials file are checks under that additional distribution, separate from the conditional bounds.

The geometric insight is a cancellation. Oppositely signed settings remove dependence on how the shared angle coordinates local readings. The residual odd count survives because a private rotation supplies two reusable bits. The apparatus still has to guarantee that independence and pure scalar action on every mode. This leaves open whether a **physical time delay** could play the role of an ideal phase rotation for a pulse spanning several frequencies.
