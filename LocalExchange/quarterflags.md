# 90C · A quarter turn and two counters

[Index](README.md) · [Prior work and test design](quarterflags-protocol.md) · [Program](quarterflags.py) · [Data](quarterflags-data.csv) · [Photon laws](quarterflags-optics.csv) · [Samples](quarterflags-records.csv) · [Threshold mixture](quarterflags-imitation.csv) · [Fields](quarterflags-checks.csv) · [Grid](quarterflags-grid.csv) · [Controls](quarterflags-controls.csv) · [Contamination](quarterflags-stress.csv) · [Second analysis](quarterflags-audit.csv) · [Replay](README.md#replay)

Put two fields into a balanced beam splitter. One output can be dark simply because the fields cancel there. A classical device can even alternate which side goes dark without ever lighting both. [Experiments have shown this problem](quarterflags-protocol.md).

Now toss a fair coin, independently of the source, to insert either no phase change or a quarter-turn in one input. Keep every trigger, even if neither counter fires. A classical field that cancels perfectly at one setting must give equal powers at the other. With a photon in each input, the same phase plate multiplies the whole state by one unobservable phase. Indistinguishable photons can still emerge together every time.

**Whether that distinction survives counting depends on what the counters do.** Matched Poisson counters give a sharp bound from the empty trials. Allowing abrupt thresholds requires a dimmer as well. Let the two sensitivities vary together in an uncontrolled way and there is a classical imitation of the entire table.

![A classical lower bound using empty trials at exact phase settings, and the power comparison that protects a dimmer test against sharp thresholds](quarterflags.png)

## Three tests on the same records

Use the zero-shift interferometer of [90B](shiftflags.md) on the whole common band. At full transmission measure the probabilities $U$ of neither counter firing and $C$ of both firing. At common intensity transmission $t=0.16$ measure each port's firing probability $S_A,S_B$ including double clicks, and write $S=(S_A+S_B)/2$. All are averages over the two fair, independently selected phase settings. No conditioning on successful detection.

| Conditional classical response | Necessary consequence |
|---|---|
| Matched independent Poisson channels, exact quarter-turn | $C\ge(1-\sqrt U)^2/2$ |
| Same monotone firing curve at both ports, independent responses given the field and curve | $C\ge8 S^2/9$ |
| Different fixed monotone curves with independent responses given the field | $C\ge S_A S_B/2$ |

The second row permits a shared curve changing from trial to trial. The third permits two distinct curves held fixed. Each law must apply to both phase settings and both powers. The last two rows require sufficiently low transmission as derived below. These tests concern a common local optical apparatus. None is a Bell test.

## One quarter-turn

For arbitrary classical complex fields $A,B$ in the same mode space, include calibrated common attenuation in their norms. The output powers in a gate are
$$
I_\pm(\theta)=a\pm\operatorname{Re}(e^{i\theta}\langle A,B\rangle),
\qquad a=(\|A\|^2+\|B\|^2)/2 .
$$
Cauchy–Schwarz gives $|\langle A,B\rangle|\le a$. The two quadratures sampled at $0,\pi/2$ have squared sum at most $a^2$. If the separation is in error by at most $\Delta\le\pi/2$, the squared sum is at most $(1+\sin\Delta)a^2$ by the largest eigenvalue of the two projection directions' Gram matrix. The total output power is independent of the phase.

For Poisson counts use powers in mean detected counts. Equal independent dark backgrounds can be included by increasing $a$ at both outputs. Given $a$ and imbalance $x$, the no-tag probability is $u=e^{-2a}$ and the both-tag probability is
$$
1+e^{-2a}-2e^{-a}\cosh x .
$$
For $|x|\le a$ the series of $\cosh$ gives $\cosh x\le1+(x/a)^2(\cosh a-1)$, with the zero case taken by continuity. Average the two choices. Their mean coincidence probability is at least $(1-\sin\Delta)(1-e^{-a})^2/2$. Since $(1-\sqrt u)^2$ is convex, arbitrary intensity and phase mixtures independent of the settings obey
$$
C\ge (1-\sin\Delta)(1-\sqrt U)^2/2 .
$$
At zero error the bound is sharp, using two equal fields aligned for the first setting at fixed intensity and no background. One setting or a half-turn instead allows zero coincidences at any prescribed $U$ between zero and one in the limiting sense. Announcing the random setting to the source also defeats the argument.

## Removing the Poisson law

Let $u\ge v$ now be the two **absolute fractional imbalances** in one trial, with $u^2+v^2\le1+\sin\Delta$. Set $m=\sqrt{(1+\sin\Delta)/2}$. The brightest attenuated output is no brighter than either full output at the less imbalanced setting provided
$$
t\le\frac{1-m}{1+m}.
$$
Indeed $v+t u=[(1+t)(u+v)-(1-t)(u-v)]/2\le(1+t)m\le1-t$. This gives $t(1+u)\le1-v$. At $\Delta=0.02$ radians the ceiling is 0.16676 rounded down. With an exact turn it is $3-2\sqrt2$. The latter is sharp for any positive guarantee based on dim singles alone. Equal fields phased at $45^\circ$ have $u=v=1/\sqrt2$. Above the ceiling put a threshold strictly between the weaker full power and the stronger dim power. Both full coincidences vanish while a dim counter always fires.

For the matched monotone law $f$, put $q=f(a(1-v))$ and $h=f(a(1-u))\le q$. At full power the phase-averaged coincidence is at least $(q^2+qh)/2$. At low power three of the four firing probabilities are at most $q$, and the one at the weakest port is at most $h$. Therefore conditionally
$$
C_{\rm cond}\ge(q^2+qh)/2\ge (8/9)\big((3q+h)/4\big)^2\ge(8/9)S_{\rm cond}^2 .
$$
The middle difference is $h(3q-h)/18$. Averaging and using convexity proves the second row. At an exact quarter-turn the factor is attained for $u=1,v=0$ with response zero at zero power and constant positive response above zero.

For different fixed functions $f_A,f_B$, let $X=ta(1+u)$. All dim powers are at most $X$. At one of the full settings both powers are at least $X$. Thus $2C\ge\mathbb E[f_A(X)f_B(X)]\ge\mathbb E[f_A(X)]\mathbb E[f_B(X)]\ge S_A S_B$. The middle inequality follows by multiplying the two nonnegative-order differences on independent copies of $X$ and taking expectations. This is the [known positive association argument for counters](quarterflags-protocol.md) applied to a bounding intensity made possible by the two-phase comparison.

## The full-table counterexample

If each detector has its **own fluctuating threshold**, the two fluctuations can be anticorrelated in advance. Illuminate both outputs with power 1 at either phase, for example by using orthogonal input fields. Power at the dim setting is then 0.16. A threshold of 0.08 always fires, one of 0.5 fires only at full power, and one of 2 never fires. Pick a pair of thresholds from [this seven-row distribution](quarterflags-imitation.csv) before the setting choice.

For each nonempty record $j$ give weight equal to its dim probability to a pair producing $j$ at both powers. Give the difference of its full and dim probabilities to a pair giving $j$ only at full power. Those differences are positive in the prediction below. Assign the full empty probability to the always-silent pair. This reproduces both phase-resolved tables exactly, with no communication and monotone individual responses. The common-curve and fixed-curve assumptions therefore do real work.

## Conventional prediction and trial budget

Use one photon per input in a common wave packet. The balanced transformation sends $a^\dagger b^\dagger$ to $((c^\dagger)^2-(e^\dagger)^2)/2$. With independent per-photon detection probability $z=0.70t$ and independent per-counter dark probability $b=0.0001$ during the gate, the four probabilities follow from
$$
U=(1-b)^2(1-z)^2,\quad C=b[1-(1-b)(1-z)^2],\quad
P(A\text{ only})=P(B\text{ only})=(1-U-C)/2.
$$
At full transmission $U=0.0899820$ and $C=0.0000910$. At 16% transmission $S=0.1058174$. For squared overlap $w$ there is probability $(1-w)/2$ of one photon per output. For those trials replace the two bunched-port response laws by independent single-photon responses. Completely distinguishable photons give full $C=0.2450665$. Vacuum and one extra photon are separate mixtures in the [diagnostics](quarterflags-stress.csv). At 2% extra $(2,1)$ inputs the primary matched-threshold comparison is already inconclusive for the stated forecast.

Use 100,000 independent trials per power with fresh fair phase choices. Preassign one gate per independent source trigger. Leave enough time for recovery. Keep separate A, B, double and empty counts, including all lost trials. Check phase secrecy and dispersion, common attenuation and mixer balance, dark rates, number contamination, timing overlap and detector cross-talk independently. A missed gate is coded as empty with its possible bias included. The model allows intensity-dependent saturation within a gate. Correlated readiness, a changing gate or a detector that resolves the control can break the inequalities. Require a calibrated upper bound on the actual transmission and 0.0005 systematic allowance per reported probability. A small power error does not imply a small click error for a discontinuous threshold.

**Primary rule.** Use the simultaneous radius $\sqrt{\log(8/0.01)/(2n)}+0.0005$ from two-sided Hoeffding bounds for $U,C,S_A,S_B$. Insert upper endpoints for $U,C$ and lower endpoints for both singles. Reject a row only if the resulting upper bound on $C$ lies strictly below its lower requirement. This one region covers all three comparisons at 99%. The simulated full run gave 9 doubles and 9,021 empty trials. The upper coincidence bound was 0.00638 rounded up. The lower requirements were 0.23286, 0.00886 and 0.00498 rounded down. **The third comparison failed to resolve the question with this rule.**

**Secondary calculation after seeing the simulation.** For independent identically distributed triggers, use exact binomial inversion for the four required one-sided bounds. Allocate 0.005 error to each analysis, repeating Hoeffding with the reduced allocation. [Both results](quarterflags-audit.csv) are retained. For the exact analysis use $0.005/4$ per endpoint and the same bias. The coincidence upper limit is 0.000723, below even the distinct-curve lower requirement of 0.00527. These conclusions describe simulated data only. Specify the analysis before collecting physical observations.

Run **python3 -B LocalExchange/quarterflags.py** in the [pinned environment](README.md#replay), seed 90003. Direct creation-operator evolution and the analytic four-cell law agreed at $10^{-9}$. Independent field propagation checked 450 random mixtures including three modes and distinct smooth response curves. Phase scans from 64 through 4,096 points contain the exact critical angle. Binomial tails independently check the inverted limits. Repetitions and grids check calculations, not experimental significance.

A quarter-turn gives a concise geometric reason why classical cancellation cannot persist at both choices. The fixed-input photon prediction is shorter still. The seven-threshold imitation leaves a question about real detector physics. None of these results explains which member of a photon pair makes a mark or why action has a fixed unit.
