# 38B · Finite signals, cancellation and an unresolved binary test

[Plain account](partner.md) · [Proof](partner-proof.md) · [Protocol](partner-protocol.md) · [Versions](README.md#replay)

~~~sh
python3 -B OpticalStates/partner.py
python3 -B OpticalStates/partner_plot.py
~~~

## Independent checks

* [Exact past and energy](partner-data.csv). For the chosen polynomial the first reading pair in complex notation is
$$
h(t)=\frac{t^p}{\sqrt\pi\,p}\left[1-\frac{4t}{p+1}+\frac{(25/4+\eta^2)t^2}{(p+1)(p+2)}\right].
$$
Check $h(1-)=0$ independently by quadrature of the original moment after setting $u=s^8$. For the future integral use $u=e^{-s}$ and Gaussian quadrature, removing the zero moment algebraically at small $x$. For future energy integrate also in log time, $-34<\log x<20$. Both omitted tails decay exponentially in this variable. Energies are numerical estimates. At $c=.95$ the past costs .11140519 energy units and the future .01918107. Raising the requirement to .99 lifts the future energy to .12413 in this family. At zero winding the second drive vanishes. Reversing the winding reverses the companion and preserves the cost.
* [Independent forward test](partner-inverse.csv). Reinsert the computed future into the causal integral, splitting at the cut. On the new segment set the fractional elapsed time to $s^8/(s^8+(1-s)^8)$ to resolve the endpoints. Residuals at five times and five scores are below $10^{-9}$. [Two real drives](partner-drives.csv) show the primary pair through time 4. The displayed paired magnitude is the target. It is the extremal **combination** of the records that vanishes, not the individual fields.
* [Near the switch](partner-edge.csv). A constant offset $\delta$ has the predicted limit $x|V(1+x)|^2\to C^2\delta^2/|p|^2$. The unit offset tests the same leading coefficient as the unit flat past. At $x=10^{-18}$ the absolute asymptotic discrepancy is below $10^{-8}$. This checks a limit at a finite argument separately from exact identities. No sampled grid proves divergence.
* [Finite runs](partner-grid.csv). Use constant cells with four-node integration of their input, discrete integral balance and a causal linear convolution using the exactly integrated complex power on each lag cell. Sample the squared output at cell ends through $8R$. Refine 32, 128 and 512 cells per unit separately at each $R$. At $R=32$ and 512 cells the early amount differs from the continuum value by .00000443. Unmatched action from the deadline to $R$ is approximately $1.22\times10^{-9}$. From $R$ through $8R$ it is .00021117. Removing the companion yields .00869178 measured after the cut. Hard truncation at 32 instead leaves an unbalanced integral of magnitude .02461. Hard truncation is excluded from total-action estimates.
* For the balanced **cell drive** let $M_1=\int s|V_R(s)|ds$. Subtracting $t^{p-1}$ in the causal integral at $t>8R$ bounds the remaining squared-output integral by $|p-1|^2 M_1^2/[2\pi(6R)^2]$. At the finest $R=32$ case this is .00001438. This controls the unobserved tail separately from numerical integration error. All runs are deterministic.

## Measurement and decision

Synthesize the two fields separately with a common phase and timing reference. Record the two axes of each filter output and form the sum of the first complex output and $i$ times the second. Integrate its squared magnitude after the cut. For the matched rotating filter the pair approaches zero excess as the closure is delayed. This is signal processing with an exact classical prediction. With coherent probes and measured mean quadratures use independent ensembles to calibrate field means and noise. Individual noisy homodyne traces do not directly measure the squared means. The test assumes neither a photon counter nor an absolute physical action step.

**Primary binary design failed.** [Fixed readout](partner-test.csv) divides the first input's early action by the independent unit tent action. The immediate and delayed predictions are .02320960 and .01710617 on that ruler. Their separation .00610343 is below twice the allowed .005 bias. No number of repeated indicators can guarantee the proposed decision. The midpoint is retained only for audit. Direct analog discrimination would require combined half-widths below .00610343 on the same normalized scale, or equal half-widths strictly below .00305171 each. No such precision is asserted. In unnormalized units the difference is .00538654.

Use separate calibrations of initial amplitude, winding, time origin, filter bandwidth, phase sign, memory tail, offsets, zero integrated field and receiver delay. Near the switch a small persistent offset changes the exact continuation requirement discontinuously. Check both drive integrals independently and retain all launches including missing and saturated readings. Unresolved systematics prevent attribution. Additional scores, closure lengths and controls are diagnostics.
