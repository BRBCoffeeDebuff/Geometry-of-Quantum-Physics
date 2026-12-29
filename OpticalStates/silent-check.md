# 36M · A four-flag experiment and two failures of finite precision

[Guide](silent.md) · [Derivation](silent-proof.md) · [Precommitment](silent-protocol.md) · [Replay instructions](README.md#replay)

## One calibrated benchmark

Send one excitation into each of two inputs of a balanced mixer. Set the photons to the same temporal, spectral and polarization mode or make them distinguishable by a controlled internal label. Count neither their numbers nor their label at the output. Divert power fraction $r=.25$ from **each** output into a tap with vacuum on the unused input. Use four on/off receivers. A success means both tap counters click and both main counters stay quiet. Retain every scheduled launch. Use identical independent efficiency $\eta=.95$ and dark probability $d=.0001$ per receiver per window, with no dead time within the binary response model.

Given $n$ photons in one outgoing arm the chance of the required two bits is
$$
b_n=(1-d)(1-\eta+\eta r)^n-(1-d)^2(1-\eta)^n.
$$
This subtracts two quiet probabilities. In the usual [Hong–Ou–Mandel setting](https://doi.org/10.1103/PhysRevLett.59.2044), identical inputs exit together. The two ways of reaching different outputs have opposite signs. For distinguishable inputs independent routing gives a half chance of splitting. Thus
$$
p_{\rm same}=b_2b_0=.00000801405,\qquad
p_{\rm distinct}=(b_2b_0+b_1^2)/2=.02820268.
$$
For partially overlapping pure wave packets the split weight is $(1-|\langle f,g\rangle|^2)/2$. The benchmark is deliberately ordinary two-photon interference. It is not a prediction beyond quantum mechanics.

[Primary test](silent-test.csv) uses a blinded choice between the two calibrated settings. Above .01410535 successes per launch choose distinguishable and below choose identical. For 12,454 independent launches with no additional setting selection, Hoeffding gives at most .01 directional risk under each point, allowing .0005 adverse absolute probability bias beyond the modeled efficiency and dark gates. No secondary variants are confirmatory. A result inconsistent with both points warrants a separate apparatus check.

Use independent source characterization including vacuum and extra-pair contamination. Bound path imbalance, temporal overlap, polarization leakage, tap powers and mode-dependent detection. Calibrate backgrounds with separate blocked windows. Include true herald rate if using heralds, and keep missed and ambiguous launches within the bias allowance. Fix a window long enough to catch both alternatives and space trials beyond recovery. Independently bound efficiency drift, dead time and correlations between counters. A .01 change in squared overlap alone costs about .000282 in success probability. Nominal detector specifications cannot establish the .0005 budget. Allocate additional risk for estimated calibration limits. No experimental data or secured calibration are claimed.

## A candidate with no physical threshold law

Use the [signed single-port example](screen-check.md) against a vacuum port at a balanced mixer. With ideal detection the probability of both weak taps clicking and neither main arm clicking is
$$
J(r)=\sum_{n\ge2}h_n r^n(1-2^{1-n})=r^2(-.005+.195r).
$$
All units must reach the taps and both taps must be populated. Thus the candidate fails already for $0<r<1/39$. At $r=.02$ the impossible value is $-4.4\times10^{-7}$. At .25 the same test appears acceptable. These are mathematical controls. Negative values are never realized.

[Unobserved losses](silent-loss.csv) change this to
$$
J_\eta(r)=(\eta r)^2[-.005+.39(1-\eta)+.195\eta r]
$$
when $d=0$, by expanding $F(1-\eta+\eta r)-2F(1-\eta+\eta r/2)+F(1-\eta)$ for $F(x)=\sum_n h_n x^n$. At 98% efficiency no positive tap fraction reveals this sign. It would be invalid to infer a state of the incident field from apparent consistency of just this test after loss. Dark counts can also dominate as $r$ decreases.

## Auxiliary preparation cost

Take a source with probabilities .6 at $k$ and .4 at $k+1$. Require quiet on a discarded fraction $1-t$, divide the retained arm equally into $k$, then test the first $k-1$ arms with taps of fraction $r$. Ask for the same tap-click and main-quiet pair on each. The [enumeration](silent-source.csv) reports unconditioned success as well as all three conditional categories of the remaining arm. The leading desired contribution is $.6 t^k(k!/k^k)r^{k-1}$. It calls for one photon per arm. Multiple occupancy in a test arm survives at nonzero $r$.

* At $t=r=.01$, starting at two gives about .9901 conditional single fraction at success probability $3.03\times10^{-7}$. Starting at three gives .98576 at $1.35\times10^{-11}$.
* At $t=r=.0001$ and $k=2$, replacing .001 weight at level two by vacuum hardly affects the single fraction. The first-mark requirement excludes vacuum even before taking a limit. Moving it to level **one** instead makes the conditional vacuum fraction .94348. For $k=1$ the wrong lower level is vacuum itself. Thus a small contaminant does not have a universal effect. Its location matters.

## Independent checks

Run [silent.py](silent.py) and [silent_plot.py](silent_plot.py) as in [Replay](README.md#replay). Deterministic integration and exact finite combinatorics in floating point. No random seeds.

1. [Two calculations](silent-data.csv) use direct routing followed by independent threshold responses and, separately, integration of the blank screen. For the latter, integrate the two tap settings against unit complex Gaussians with the main arms held quiet. The original signal sees their sum divided by $\sqrt2$ times $\sqrt r$. Ignoring both taps, one or neither therefore gives radial arguments $rx,rx/2,0$ with $x$ exponentially distributed. Apply inclusion–exclusion to their three averages. A phase-averaged coherent wave uses $e^{-1}I_0(2\sqrt{rx})$ in the first integral. The independent number series stops at 17 with remaining probability below $10^{-15}$. Two and three excitations test the order of the leading term.
2. [Laguerre quadrature](silent-mesh.csv) refines from 1 through 32 nodes. Absolute differences below $10^{-8}$ on converged tests do not ensure small *relative* errors in an event of order $r^2$. At $10^{-5}$ the signed example loses about $9.36\times10^{-7}$ in the rescaled coefficient. A deliberately wrong minus sign on the last intersection yields a spurious order-one failure.
3. For the auxiliary source, enumerate assignments of every retained photon to each labeled output, then apply the binomial tap law. For the laboratory comparison compute both the direct assignment probabilities and subtraction of blank frequencies. The latter check is within $10^{-12}$. All tabulated rates include the rejected launches in their denominator unless explicitly reported as conditional.
