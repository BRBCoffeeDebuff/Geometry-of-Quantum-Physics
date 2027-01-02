# 91G · What the lower color must leave behind

[Index](README.md) · [Prior work and test design](sparecolor-protocol.md) · [Program](sparecolor.py) · [Data](sparecolor-data.csv) · [Assignment](sparecolor-mesh.csv) · [Counts](sparecolor-counts.csv) · [Power](sparecolor-power.csv) · [Replay](README.md#replay)

**A receiver that keeps enough energy for blue can also pay for red. What happens to the spare energy on red trials?** Suppose the high and low pulses have measured energies 1 and .5. Their frequencies have ratio two. Let the detector ring at a uniformly chosen fraction of either pulse and pay the full pulse energy at that instant.

A classical implementation can choose a uniform number $u$ between zero and one before learning the color. Keep $u$ energy in a store. Ring at fraction $1-u$ of the light. For the high pulse the light so far plus the store adds to one. For the low pulse, pay half and leave $.5u$ in reserve. All the individual payments agree with ideal one-photon optics. The lower color leaves a quarter unit on average. The model was told how much each color should pay.

There is a test even when the store is inaccessible before exposure. On high trials measure what the load received in excess of the light already admitted. On low trials add all remaining funds and other outflows to that same difference. The high excess cannot exceed a given threshold more often than the low total does. This comparison needs a complete energy account on just one color.

![Two ways to use a common store and a threshold that tests the recovered balance](sparecolor.png)

## What has to be measured

Use one local receiver. Prepare the same initial energy distribution before a fresh choice of color. Let $H\ge L>0$ be the separately metered total energies, in common units. For color $c$ with energy $E_c$, write $T_c$ for cumulative incident fraction at the mark and $Y_c$ for the prompt load increase. The **wave hypothesis** puts exactly $E_c T_c$ energy into the audited region by then on each launch. Calibration of a mean intensity alone does not establish this premise.

Call the initial reserve $R$. Write $W_c$ for all energy left in the region or removed by other routes, up to the same instant, excluding the credited load. Count every dump, reflected portion, remaining field, internal store and control account. Exclude light yet to arrive. There are no additional inputs. This assumes nonnegative available energy, a common reference level, and complete isolation. A verified missing physical response can be assigned $T=1,Y=0$ with a closing inventory. Incomplete readings require separate treatment.

Energy balance gives
$$
 D_c=Y_c-E_cT_c,\qquad R=D_c+W_c,\qquad W_c\ge0.
$$
The two colors can use completely different tag rules. The high trial needs only $(T_H,Y_H)$. The low trial needs $(T_L,Y_L,W_L)$. Thus define $B_L=D_L+W_L$. For every real threshold $z$,
$$
 \boxed{\Pr(D_H>z)\le\Pr(B_L>z).}
$$
Even $B_L$ must itself be nonnegative. If only an upper bound on $W_L$ is available it provides a conservative test. A lower bound on leftovers is insufficient.

### Exactly what can this test decide?

With nonnegative reconstructed low funds and physically valid time and payment ranges, these inequalities are sufficient for the **scalar balance model**. Couple high demand to low funds by drawing their increasing quantiles at the same uniform rank. The ordered tails ensure the funds always cover demand. Draw the rest of each record from its conditional law given its scalar value. The low balance is already exact, and the high surplus is the difference. Prepare the initial funds before the choice and allow the receiver to implement either record when it learns the color. It can save all earlier light until the commitment time. This uses the [standard ordered coupling theorem](sparecolor-protocol.md). It does not supply a physical means of knowing the color by the mark or characterize a prescribed microscopic dump path.

More generally, the smallest probability of an uncovered high demand across couplings is the supremum of the positive tail differences. The difference at a cut counts at least that many unavoidable failures. For supremum $p$, match the bottom $1-p$ quantile mass of demand at rank $v$ to the top funds at rank $v+p$. The cumulative inequalities guarantee this match. Couple the remaining mass arbitrarily. Atoms are handled by generalized quantiles. This gives the ordinary one-sided matching formula. The [mesh checks](sparecolor-mesh.csv) solve the assignment directly. One fixed threshold is used for the statistical test below.

## Does the same hidden coordinate have to choose both times?

Take continuous uniform $T_c$ and fixed $Y_c=E_c$. Then $D_c$ is uniform on $[0,E_c]$. From $R\ge D_H$,
$$
 \mathbb E W_L\ge(H-L)/2.
$$
This is sharp, even for arbitrarily many colors up to $H$, using the initial construction. It is a lower bound on leftover plus outflow, **not** on energy wasted as heat. With no leftover on either color the hypotheses fail as soon as $H>L$.

A second moment tells us more. On low launches put $V=1-T_L$. Elementary expansion gives
$$
 \mathbb E W_L^2-\frac{(H-L)^2}{3}
 =(1-L/H)(\mathbb E R^2-H^2/3)
  +(L/H)\mathbb E(R-HV)^2 .
$$
Each term is nonnegative since $R$ dominates a uniform demand up to $H$. For distinct colors equality forces the minimum reserve law, exhaustive use on high, and **the same tag fraction $1-R/H$ on both colors**. This conclusion refers to the same initial reserve, without measuring both possible responses on a single launch. If the two colors are identical, equality only constrains the measured low response directly.

For $H=1,L=.5$, take $R$ uniform and fold the low coordinate to $V=2\min(R,1-R)$. This is still uniform and the low reserve suffices. It gives the same mean leftover .25 but second moment $1/6$ instead of $1/12$. At 300000 simulated trials per setting the folded result was .16659 with standard error .00049. A larger reserve also increases the second moment. The extra contribution cannot be attributed to a different timing rule without the reserve calibration.

## Can ordinary optics fail this inequality?

Prepare a single photon of energy approximately $\hbar\omega_c$ spread equally over a train of resolvable temporal modes. Choose narrow enough bands and sufficiently separated colors that the instrument can distinguish them within a mode to the required accuracy. Sort or absorb each arriving mode independently. In the ideal limit one uniformly chosen mode deposits its full energy. With no usable initial reserve and no energy escaping the event, $W_L=0$. The low reconstructed balance is at most .5. High demand exceeds .75 for the first quarter of the pulse in the continuous idealization. The one-sided gap is .25 at this threshold. The optimal population threshold .5 gives a gap .5 and is more sensitive to calibration near the low endpoint.

Here the classical per-launch prefix law has failed. A whole classical packet arriving at a random time can also fail it. If an empty initial receiver is already certified, a single early high payment above available energy is the shorter comparison. This two-color version tests unknown starting funds. A real powered calorimeter with controller work and thermal lag needs a much more extensive inventory. Neither ordinary timing electronics nor a pulse-height trace by itself provides it.

### Fixed experiment and negative controls

Use 1000 independent launches per color with the same clocks and supply meters. Score the high event if measured $D_H-.02>.75$, and the low alarm if measured $B_L+.02>.75$. Use zero for unresolved high and one for unresolved low. Assume the .02 energy allowances cover timing, finite bandwidth, pulse shape, spectral calibration, storage and calorimetric errors jointly per reconstructed score. Allow a further .02 combined upward probability bias. Reject only if the high frequency minus the low alarm frequency exceeds
$$
 .02+\sqrt{\log(200)/1000}=.09278954\ldots
$$
or at least 93 excess records. This is a single one-sided .005 Hoeffding test. All other settings are sensitivities. The original plan fixed the threshold and counts. The 128-bin example is illustrative.

For a 128-bin clock assigning the end of the absorption bin, 29 of 128 bins qualify with nominal readings. With single-input probability .98, efficiency .95 and independent dark probability .0002, count only clean single detections favorably, and treat all other gates adversely. The [binomial forecast](sparecolor-power.csv) gives rejection probability .99944, falling to .2513 at efficiency .90. The [one-port counts](sparecolor-counts.csv) give zero, one and two captured quanta for input probabilities .015, .98 and .005 before dark contamination. Two arrivals within the one integrating window may merge. Require full reset between trains. There is no two-port coincidence observable in this proposal.

An informed loader that supplies only the smaller reserve on low trials, a missing low outflow and unrecorded help on high trials all produce apparent excess near .23 under the guarded cut. Each violates a different physical assumption. Record preparation timestamps, settings and failures before inference. No excess cannot establish a common action.

Run **python3 -B LocalExchange/sparecolor.py** in the [replay environment](README.md#replay), seed 91007. Assignment problems at 8 through 256 points recover the finite tail discrepancy and the minimum squared leftover with tolerance $10^{-8}$. At the held-out .63 ratio the 256-point minimum is .04563316 versus .04563333 continuous. Independent draws for the two colors give the [records](sparecolor-data.csv). The 20000 repetitions per forecast check the exact binomial sum independently.

**Decision.** Two frequencies and even exact deposit values can be imitated by one store. The construction assumes the color is already available when a response is due. This is a physical issue when two wave histories first differ only in phase across several time bins.
