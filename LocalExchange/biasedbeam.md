# 68O · Unequal light imitates a reset

[Index](README.md) · [Prior work and test design](biasedbeam-protocol.md) · [Program](biasedbeam.py) · [Data](biasedbeam-data.csv) · [Checks](biasedbeam-check.csv) · [Grid](biasedbeam-grid.csv) · [Trials](biasedbeam-trials.csv) · [Replay](README.md#replay)

**One beam can make an ordinary projection look exactly like a reset.** Use three mutually perpendicular directions. Divide the power among them in the ratio 1 to 3 to 3. P admits the first two, Q the first and last. Starting with the light admitted by P, a quarter passes Q. All that quarter is already in the shared direction. Every bit of it passes P again.

A suitable third filter reproduces the other two readings of [68N](backfilter.md) as well. All four measurements now agree with the earlier reset example. Reusing the same source and matching the initial throughputs are both insufficient.

![Manufactured reset signature from shared illumination and the allowed error when the input purity is known](biasedbeam.png)

## Same readings with no disturbance beyond projection

Use an incident coherence matrix $D$ of trace one. After P the normalized preparation is $A=PDP/\mathrm{tr}(PD)$, and similarly $B$ after Q. P and Q label both the preparations and their ideal orthogonal filters. The experimental denominators in 68N count launches of the prepared beam. A characterization of the incident source must separately retain the preceding failures and initial throughputs. For each prepared launch write
$$
 c=\mathrm{tr}(QA),\qquad p=\mathrm{tr}(MA),\qquad
 q=\mathrm{tr}(MB),\qquad Y=\mathrm{tr}(PQAQ).
$$
Both classical wave projection and [sequential quantum measurement](biasedbeam-protocol.md) give these equations for the specified instrument. $Y$ is unconditional on passing the intermediate filter.

Take $D=\mathrm{diag}(1,3,3)/7$ and P and Q as above. Each preparation succeeds with probability $4/7$ and has nonzero weights $.25,.75$. Take $M=I-ww^\dagger$ with $w=(\sqrt{.96},\sqrt{.02},\sqrt{.02})$. The diagonal of M is $(.04,.98,.98)$. Then $p=q=.25(.04)+.75(.98)=.745$ and $c=Y=.25$. This is the smallest equal-rank failure of this kind. In rank one illumination is fixed and $Y=c^2$. Rank two needs at least three ambient dimensions for distinct filters.

Two further failures in [the table](biasedbeam-data.csv) separate coherence from weighting.

* A single pure wave with incident components $\sqrt{D_{ii}}$ works too. Let its two normalized preparations be $v,u$, with inner product .25. The normalized sum $g$ has squared overlap .625 with both. Replace $w$ by $\sqrt{.255/.625}\,g+\sqrt{1-.255/.625}\,h$ for a unit $h$ perpendicular to both. This gives the same p and q.
* Even **all commuting filters** work. In six orthogonal directions give the incident beam weights proportional to $(.25,.745,.005,.745,.005,0)$. Take P on coordinates 1,2,3, Q on 1,4,5 and M on 2,4,6. These are ordinary selections of intensities. The same four numbers result. The input flux admitted by M is much larger than that admitted by P or Q. Equal ranks do not ensure equal fluxes.

## A sufficient but demanding calibration

On the rank-$r$ preparation support require $r\,\mathrm{tr}(A^2),r\,\mathrm{tr}(B^2)\le 1+\zeta$. This is a dimensionless bound on departure from an equal mixture. It includes coherence in **any** basis. For example, for $A$ the trace distance from $P/r$ is at most
$$
 \tfrac12\sqrt{r\,\mathrm{tr}[(A-P/r)^2]}\le\tfrac12\sqrt\zeta
$$
by Cauchy–Schwarz on the singular values, the [standard dimension bound](biasedbeam-protocol.md). An expectation shifts by at most this distance times the range of its observable's eigenvalues, by subtracting the minimum and using the positive and negative parts of the density difference.

Keep the randomized score $S=[4Y+11(1-c)+9(p+q)]/33$ in expectation. On P put $X=PQP$. The terms multiplying A, aside from the constant, use the observable $4X^2-11X+9PMP$. As $0\le X\le P$, its spectrum lies in $[-7,9]$. The terms multiplying B use $9QMQ$, with spectrum in $[0,9]$. No commutation between the terms is needed. The equal-weight bound on the mean is therefore relaxed to
$$
 \mathbb E S\le 2/3+25\sqrt\zeta/66.
$$
This is sufficient, with no claim to optimality. Equal preparation spectra alone fail in the three-direction example, whose scaled purity is 1.25.

**Conditional test.** Certify $\zeta\le.0001$ for both inputs independently, for example by tomography with a complete count of the modes and error bars on their coherences. Diagonal power balance alone can miss a pure input. Require separate control of initial selection, switching and mode loss. Keep the [68N weights and failure accounting](backfilter.md#one-test-including-measurement-error). With .002 total additional unconditional score bias, reject the calibrated ideal family for a mean above $2/3+.012$ on 120,000 independent prepared launches. Hoeffding gives false rejection below .000096 and miss below .000177 for the specified reset at mean $2/3+.02$ before error. These risks are conditional on calibration, whose cost is omitted. This replaces the earlier rule if exact uniformity is unavailable. Without the purity bound the apparent rejection in our example is meaningless.

## Numerical audit and decision

[The program](biasedbeam.py) separately propagates incident eigenmodes, checks the density formulas and changes complex basis at $10^{-9}$ tolerance. [Uneven inputs](biasedbeam-check.csv) include dark, almost coincident and exactly shared directions. For a diagonal prepared beam with common share $t$, $c=Y=t$ and $p=q=.98-.94t$. The ideal score exceeds $2/3$ precisely for $t<6.64/23.92$ in this example. The [grid](biasedbeam-grid.csv) resolves this threshold with spacing .00008. [10,000 simulated experiments per case](biasedbeam-trials.csv), seed 68015, check the grouped means within five standard errors. These binomial simulations do not estimate purity.

**Decision.** The four readings alone cannot identify a reset for biased inputs. The purity requirement is expensive. Look instead for an identity that uses both exits of a single filter and cancels the unknown source.
