# 69U · Two directions chosen to measure one fraction

[Index](README.md) · [Prior work and test design](skydraw-protocol.md) · [Program](skydraw.py) · [Data](skydraw-data.csv) · [Grid](skydraw-grid.csv) · [Phase bias](skydraw-phase.csv) · [Harmonics](skydraw-harmonics.csv) · [Trials](skydraw-trials.csv) · [Replay](README.md#replay)

**Two light paths and one counter can measure how closely a receiver follows ordinary three-component optics.** Vary both incoming directions from launch to launch. Favor pairs whose circular electric fields are similar. Set their relative phase so those fields would interfere constructively, then measure how well the receiver's own responses interfere.

Suppose independent calibration puts the mean detection efficiency at 80%. A receiver described exactly by one fixed linear operation on the three field components gives **66.67% bright reports per launch**. If the best such description captures only 80% of the squared response, this falls to **61.33%**. In the [previous comparison](rightsign.md) those two possibilities could differ by only one percentage point.

![The selected distribution favors nearby directions. Bright counts determine a single fraction, while the fixed-angle experiment leaves a range](skydraw.png)

## The experiment

Use a single frequency and fixed handedness. On each launch draw direction n uniformly on the sphere. Independently draw U uniformly in [0,1] and an azimuth around n. Take the second direction m at angle $\beta$ with
$$
\cos\beta=2\sqrt U-1.
$$
This gives density $1+n\cdot m$ relative to independent uniform directions. Both individual directions are uniform. Give the second incident polarization the phase obtained by the shortest spatial rotation from the first. Match ordinary propagation phases independently. Keep the two paths distinguishable until a balanced mixer after the coherent responses. Use one bright report per launch at most. Dark and absent trials are both nonbright. No successful subset is selected.

Record the actual direction distribution, arm calibration and loss. The mixed paths must sample the same repeatable receiver map. A change in any mode, including an environmental state, can affect the comparison. The setup is plausible in a programmable optical or wave analogue. A detector that irreversibly destroys phase before the comparison is outside the experiment.

## What the fraction means

Let $u(n)$ be any local circular unit vector and $y(n)$ the corresponding complete success amplitude. The same local phase convention must be used for both, so changing the convention multiplies both by the same scalar phase. Write $G=\mathbb E\|y\|^2>0$ under uniform illumination. Define

$$
p=1-\frac{\min_A\mathbb E\|y-Au\|^2}{G},
$$

where A is one fixed linear map from three complex electric components to the output space. It may have arbitrarily many rows. No harmonic fitting is required. The exact unconditional bright rate is
$$
B=G\left(\frac12+\frac p3\right).
$$
For $G=.8$, a true rate of .64 would mean $p=.90$. A sample proportion has uncertainty. A single coherent dipole already gives $p=1$ even with blind spots. The fraction describes a linear relation, not equal gains or three distinct outcomes. If gain is constant, exact $p=1$ gives a scaled isometry by [69R](skyport.md), with equality everywhere for continuous responses.

## A short proof

The two identities for the incident waves are
$$
\mathbb E\,uu^\dagger=I/3,\qquad
|\langle u(n),u(m)\rangle|=(1+n\cdot m)/2 .
$$
They follow by averaging the [circular projector](skyport.md) and rotating about one transverse axis. Write $C=\mathbb E\,y u^\dagger$. Completing the square in A gives $A_{\rm best}=3C$ and $pG=3\|C\|_{\rm F}^2$.

Let $c=u(n)^\dagger u(m)$. The phase adjustment multiplies the second path by $\bar c/|c|$, with irrelevant convention when c vanishes. Its conditional bright probability or power is
$$
\frac14\|y(n)+(\bar c/|c|)y(m)\|^2.
$$
The two diagonal terms average to $G/2$ because both marginals are uniform. The cross term times the sampling density $2|c|$ averages under **independent** uniform n,m to
$$
\operatorname{Re}\mathbb E_{n,m}\!\left[
\bar c\, y(n)^\dagger y(m)\right]=\|C\|_{\rm F}^2 .
$$
This proves the rate. Zeros of y cause no division by zero. The same proof covers a discrete distribution if it has $\mathbb E uu^\dagger=I/3$ and the weighted pair law has the stated marginals. That conclusion then applies to that distribution only.

Equivalently the angular harmonics in [69T](rightsign.md) are integrated against twice the first harmonic. Orthogonality retains just the first coefficient times $2/3$. [Group projection and angular power inversion](skydraw-protocol.md) are prior work. For this experiment the short three-vector calculation explains why a positive sampling probability suffices.

## Can the experiment fool us?

* [Six directions](skydraw-grid.csv) along the signed coordinate axes form an isotropic frame. Multiply the ordinary amplitude by $e^{5i z(1-z^2)}$ for $z=n_z$. Every one of these inputs sees exactly the ordinary response. The discrete answer is 1 while the full-sphere answer is **.32412**. A digital list does not imply a continuous law. The conclusion can always be restricted to the actual tested ensemble.
* [Unmatched frame](skydraw-phase.csv). An uncontrolled constant phase $\delta$ between arms on the ordinary reference gives $B=.4[1+(2/3)\cos\delta]$. A quarter-cycle error erases the entire excess. Direction-dependent phase is part of the response unless independently removed. An analyzer that silently compensates for the unknown receiver on each shot changes the test.
* [Different sampling rules and gains](skydraw-data.csv). Independent directions without the weighting do not perform this projection. A gain factor $.5+.45z$ keeps the normalized rays ideal but gives $p=.8937$ for the physical amplitudes. Thus this comparison with unequal gains differs from the equalized experiment of 69T.
* The formula is independent of any maximum angular index. Small errors in the **actual pair distribution** measured in total variation change the rate by at most that error, since the conditional probability is bounded by one. A bound on angular jitter alone gives no such result for arbitrary fine structure. For example, rounding every direction to a dense finite grid changes each by little. A continuous phase field can still agree at all grid points and differ elsewhere. With an independently calibrated angular sensitivity one can instead propagate jitter using that sensitivity.

The simulator rotates explicit complex vectors and sums the two paths before counting. For each of five models it compares 80,000 sampled pairs under three rules with an independent linear fit by quadrature at 40 and 80 polar nodes. The weighted cases agree within five standard errors. [Harmonic integration](skydraw-harmonics.csv) demonstrates aliasing at small quadrature orders and recovers the expected coefficients to $10^{-9}$ at 160 nodes for the tested orders through 203. Seed 69021. No physical measurements.

## Deciding with finite counts

The [registered null](skydraw-protocol.md) is $p\le.8$ at mean gain .8. Reject it for **3,200 or more bright reports among 5,000 independent launches**. At .0015 total favorable bias the null bright probability is at most .614834. At $p=1$ with adverse bias it is at least .665166. Exact binomial false rejection and miss risks are .000128 and .0000833 or less. This is one test. All other calculations are controls.

The absolute rate allowance must cover independent characterization of G, arm imbalance, drift, sampling distribution, phase and false positives. For example, a gain error of .001 costs up to .000667 of that budget. If the instrument cannot meet the budget, use the actual uncertainty and recompute the tails. Count calibration costs separately. A pass excludes the specified low fraction, without proving exact equality.

[Trial table](skydraw-trials.csv) includes 50,000 simulated batches per case. At 5,000 launches the fixed-90° comparison using the same midpoint threshold convention has worst-case risks near 31% and 30%. Its original 300,000-launch design also met the .001 target. These figures compare two specific designs for equalized gain. They do not establish minimum sample sizes. The variable-angle protocol needs control of a distribution of pairs.

**Decision.** Prefer the weighted pairs where coherent phase control is available. One measured probability and a mean gain replace the assumption of angular optimization for diagnosing the response. The derivation uses the geometry of ordinary circular waves and their interference. It leaves the conversion of amplitude into an individual irreversible event unresolved.
