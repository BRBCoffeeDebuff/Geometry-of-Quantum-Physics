# 71N · Two rulers can stretch together

[Index](README.md) · [Prior work and test design](mixscales-protocol.md) · [Program](mixscales.py) · [Data](mixscales-data.csv) · [Trial pairs](mixscales-trials.csv) · [Risks](mixscales-risk.csv) · [Replay](README.md#replay)

**Two rulers can agree and still both stretch.** A mixer can check whether two fields agree on their scale. Suppose a device rotates both halves of each oscillation by the same mixing angle between two ports. It must do this in amplitudes whose squares have been calibrated to energy. A change of the units hidden inside the device would change the question.

A perfectly closed rotation that really mixes the two signals forces their phase brackets to have the same scale. This works even when the scale is itself a hidden quantum variable. But a value that changes **together** in both fields remains possible. Independent preparation of those scales would close the loophole. Independent knobs on two amplifiers do not establish that premise.

![Cross bracket of a prescribed rotation, a rescaled control and bounded tests with two readings](mixscales.png)

## What the physical switch requires

Take two equal-frequency wave modes meeting at a local mixer. Assume an exact two-mode description of the selected incoming and outgoing packets, including phase alignment. In each port use quadratures $Q_i,P_i$ with units of square root of action. Calibrate the energy as $\omega(Q_i^2+P_i^2)/4$ up to an additive baseline. All cross-port commutators vanish. On a common invariant domain suppose

$$
[Q_i,P_i]=2i A_i ,
$$

with central positive scales $A_i$. For example, in [70W](onecenter.md) a single scale multiplies every bracket of one field. Here we allow **two** commuting field families. Centrality applies to the input algebra. The conversion from its amplitudes to physical energy is extra.

Use a closed unitary Heisenberg map on the selected modes, with a domain on which the transformed products hold. Suppose it sends **both** column vectors of quadratures through the same ordinary rotation with rows $(c,s),(-s,c)$, $c=\cos\theta$, $s=\sin\theta$. The sum of the two energies is preserved. Distinct outputs commute. In particular

$$
0=[Q'_1,P'_2]/(2i)=cs(A_2-A_1).
$$

When $cs\ne0$ this forces equality as operators on the domain. In fact these two output rows and their cross commutation suffice. This is usual commutator preservation, applied before taking an expectation. Equal mean brackets alone would hide the difference. A full swap or no mixing leaves the cross check empty. We do not construct a local Hamiltonian implementing an exact wave-packet rotation in an extended field.

If the state factors on the first two moments of the scales in the sense $\langle A_1A_2\rangle=\langle A_1\rangle\langle A_2\rangle$, expanding the squared difference gives

$$
0=\mathrm{Var}(A_1)+\mathrm{Var}(A_2)+(\langle A_1\rangle-\langle A_2\rangle)^2 .
$$

Each then acts as the same scalar on the state and, by centrality, on its polynomial orbit. This is weaker than assuming independent fields. It still needs an independent reason. No calculation fixes the numerical value of that scalar.

## A failure with real consequences

Let $a,b$ be two ordinary oscillator lowering operators. Conditional on positive $v,w$, put $Q_1=\sqrt v(a+a^\dagger)$, $P_1=i\sqrt v(a^\dagger-a)$ and likewise with $w,b$ in port two. Use one common reference action unit. In this example $A_1=v,A_2=w$. An ordinary passive unitary rotating $a,b$ sends

$$
Q_1\longmapsto cQ_1+s\sqrt{v/w}\,Q_2 .
$$

The device is reversible for every pair of values. Hidden calibration changes the intended rotation. A single incoming excitation in port one now changes the two-mode energy divided by frequency by $(w-v)s^2$. At $v=.05,w=1.95$ and a balanced switch the missing balance is .95 action units. Any apparatus claiming energy conservation would have to account for it. A loss port, pump or additional mode also changes the commutator calculation.

Conversely take two sectors with $(v,w)=(.05,.05)$ and $(1.95,1.95)$, weighted equally. The ordinary passive rotation works in both with the very same coefficients and zero energy change, even though the scale varies. This direct sum is a counterexample to a compulsory constant. Sampling the sectors repeatedly is an additional experimental premise.

## A bounded check using two ordinary readings

Assume **explicitly** that at each launch the signed readings $X,Y$ in common reference units are independent centered Gaussians conditional on nonnegative variances $V,W$. Their scales may be correlated. This law holds in the oscillator example in its conditional vacuum. A classical Gaussian source with variable gains has the same statistics. The assumption about the full measurement law goes beyond the polynomial result of 70W.

Digitally compute $Z_\pm=(X\pm Y)/\sqrt2$. Form the score

$$
B=\tfrac12\big[\cos(2X)+\cos(2Y)-\cos(2Z_+)-\cos(2Z_-)\big].
$$

A Gaussian of variance v has mean cosine at argument twice the reading equal to $e^{-2v}$. Both balanced variances are $(V+W)/2$, hence

$$
\mathbb E B=\tfrac12\mathbb E (e^{-V}-e^{-W})^2 .
$$

One exact zero therefore means equal scales almost surely **within this family**. No upper support bound is needed for the equivalence. A small score cannot tightly limit a difference between very large variances. An unknown correlation between the two conditional Gaussians also invalidates the formula. Digital rotation checks a distribution. It supplies no evidence that the actual phase quadratures transform that way or that a quantum bracket has been measured.

## Checks and decision

[Matrix calculation](mixscales-data.csv) exponentiates the ordinary exchange generator at dimensions 5 and 10 per oscillator. On total occupations through two, commutators and energy changes agree within $10^{-10}$ at four settings including .37 radians. Truncation at the top occupation breaks the bracket by $nv$ in dimension n, as expected from the finite trace. We retained this negative control.

[Independent normal integration and simulation](mixscales-trials.csv) used seed 71014. In the primary comparison the two scale values above are independently redrawn or shared. Each marginal has second moment one and cross moment zero in both preparations. Independent choices give contrast .16360 and sharing gives zero. The simulated 30,000-pair means were .16089 and .00204. The fixed-scale control also gives zero. The continuous independent control gives .05851, below the rejection threshold despite unequal scales.

For 30,000 independent pairs, $B\in[-2,2]$, total bias at most .01 and rejection above .08, the one-sided Hoeffding risks $e^{-2N d^2/16}$ use margins .07 and .07360. They are [below $1.05\times10^{-8}$ and $1.51\times10^{-9}$](mixscales-risk.csv). Additional variants are diagnostics. Budget all dropouts, offsets, crosstalk and scale errors independently under the [registered protocol](mixscales-protocol.md). Rejecting this null challenges equal conditional variances under that calibration. It cannot by itself exclude standard physics.

**Assessment.** The short geometric statement is that a rotation preserving energy must also preserve the phase brackets. The conventional two-mode derivation is exactly as short. We have assumed quantum brackets, a precise energy calibration and linear mixing. The oscillator example already contains a ladder of states. Nothing here explains a universal action unit or the choice of one recorded event.
