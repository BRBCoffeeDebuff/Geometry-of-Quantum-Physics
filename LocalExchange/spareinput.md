# 79P · An empty input weighs a hidden transfer

[Index](README.md) · [Prior work and test design](spareinput-protocol.md) · [Program](spareinput.py) · [Data](spareinput-data.csv) · [Integration](spareinput-integration.csv) · [Samples](spareinput-trials.csv) · [Test](spareinput-test.csv) · [Replay](README.md#replay)

**One extra empty input can turn an unobserved transfer cost into two count rates.** Keep one detector. Mix two light paths at random, then repeat with a third path that carries nothing in. The first experiment presents every possible fraction to the detector with equal frequency. The second presents small fractions more often. The difference tells us how strongly the detector favors the brighter side.

Suppose the first experiment has a 50% yes rate and a yes means sending everything to that side. Then the yes rate in the three-path experiment equals the **average fraction that must change sides in the two-path experiment**. This is an inference under the receiver model. Neither counter measures a fractional photon.

![Two laws for the incident fraction. Checking the mean movement directly and through binary answers.](spareinput.png)

## A worked comparison

All four models below match the same ideal probability at **every angle** of an ordinary two-path analyzer. In each row keep the same response to the share at the monitored output when adding the spare input.

| Preparation and rule | Mean alignment $A$ | Predicted three-path yes rate | Simulated |
|---|---:|---:|---:|
| [Cosine hemisphere](../Receivers/hemisphere-proof.md), brighter side wins | 2/3 | 25% | Exact integral |
| [79J, edge source](oneknob.md) | .762760 | 28.150% | 28.235% |
| [79J, edge meter](oneknob.md) | .874019 | 30.931% | 30.847% |
| Aligned wave with linear probability, or nominal ideal photon | 1 | 33.333% | 33.309% |

The contrast is measurable in a programmable receiver. A model allowed to switch its rule when the third path opens can imitate the last entry. Randomizing this choice after preparing the wave helps guard the comparison, but it cannot by itself guarantee the meter acts identically.

## The two identities

Fix the action $N>0$ of a pure two-component classical wave. Use units of $N$ throughout. On each launch choose an independent Haar-uniform complex mixer of size 2 or 3, appending zero to the input for size 3. Read the same first port. No signal from the other ports may affect the response. Given fraction $q$ there, the monitored yes flag $X\in\{0,1\}$ has probability $f(q)$, the same measurable function for either choice. Use the **original** total, with no renormalization after a diversion. Arbitrary nonlinear and nonmonotone curves are allowed.

Let $B=E_2 X$, $H=E_3 X$. In two modes, put $U=r_3$ for the axial component of the unit Stokes vector of the input, $A=EU$, $n$ for the random analyzer axis, $z=n_3$, $t=n\cdot r=2q-1$. Record the signed slope $L=3E_2[z(2X-1)]$.

By the [uniform simplex law](spareinput-protocol.md) at fixed pure input, $q$ is uniform in the first experiment and has density $2(1-q)$ in the second. One proof is to normalize a vector of independent circular Gaussian components. Unitary invariance removes the input direction. The squared components before normalization are independent equal-scale exponentials. Hence
$$
 B-H=\int_0^1 (2q-1) f(q)\,dq .
$$
In two modes the distance in action from the initial split to the indicated all-or-nothing endpoint is $|X-q|=q-(2q-1)X$. Averaging gives
$$
 \boxed{ W=E_2|X-q|=\tfrac12-B+H .}
$$
This is the minimum direct redistribution if the action is conserved on those pads. Extra motion can cost more. It is a formal distance to a label if the receiver has no such transfer. The formula even holds conditional on a source flag that varies the response, provided each flag uses its same rule for both mixer sizes, and its frequency is unchanged.

For one common response the conditional mean of $z$ on a circle of fixed $t$ is $Ut$. Thus $L=6E[U]\int (2q-1)f(q)dq$, or
$$
 \boxed{ L=6A(B-H) .}
$$
The unknown response drops out. For $B=H$ the slope must vanish and alignment is unidentified. Otherwise $A=L/[6(B-H)]$. This does not require extending the entire angular law. If $B=1/2$, $L=1$ and $H=1/3$, then $A=1$ forces $U=1$ almost surely. If the **whole** two-mode curve is ideal too, the aligned pulse visits $q=(1+z)/2$ and the response there must be $f(q)=q$ (almost everywhere for an almost-everywhere fit). This recovers [79I's cost](justtheshares.md) using one monitored output. No additive assignment to an unperformed measurement was assumed.

A second way to realize the three-mode marginal is to use the old two-path mixer and divert a part of the monitored beam to an unused path. Draw power transmission $c$ with density $2c$ on $[0,1]$, independently. For a uniform original fraction $v$ the density of $cv$ at $q$ is $\int_q^1 2c\,dc/c=2(1-q)$. Equivalently, length squared in the first two coordinates of a uniform three-component row has this transmission law, independent of its direction. This is an alternative implementation of the same statistic.

## One decision before data

To test the joint claim of a fixed response and $0\le A\le a=.88$, record independent samples of 100,000 launches per size under stationary conditions, interleaved in random order. Pair them by preassigned index and compute with $Y_i=2X_i-1$ for mixer size $i$
$$
 S=(z-a)Y_2+aY_3,\qquad V=zY_2 .
$$
At the fixed end reject only for $\bar S>.019$ **and** $\bar V>.1$. Under the ideal null $ES=(A-a)2(B-H)$, $EV=L/3$. When $B\ge H$, the first is nonpositive. Otherwise the second is nonpositive. There is no need to estimate the sign in advance or divide by a noisy difference.

Assume independently certified absolute biases of at most .004 on either score. Keep $z$ the uniformly drawn command so calibration differences enter as bias. Independence between launches gives $\operatorname{Var} S\le1/3+2a^2$, $|S-ES|\le2+4a$, with bounds $1/3,2$ for $V$. In Bernstein's one-sided bound $\exp[-nx^2/(2(v+mx/3))]$, use the worse of deviations .015 for $S$ and .096 for $V$ with their respective variance and centered magnitude bounds $v,m$. This gives size below .00277. For nominal probability $d+e q_{\rm nominal}$ with $e\ge.96$, $ES=e(1-a)/3$, $EV=e/3$. The sum of the lower-tail bounds with the same biases is below .00202. Very small second tails round to zero in the [table](spareinput-test.csv). These are design bounds, excluding calibration runs and any failure probability of the systematic certificates.

## Apparatus and comparators

* Draw the mixer after preparation. Calibrate its complex first row with reference fields, verify the extra input is empty and test for leakage, spectrum changes, side information, source drift and recovery between launches. Even small share errors need a bound in score units for a step response. Test single-pulse purity independently of mean polarization. Use all gates, with a yes for a monitored mark even in a coincidence. Record the full pattern if additional counters are present. No heralding on transmission.
* Ordinary power at the chosen output has means $1/2,1/3$ by conservation and symmetry. A linear probability rule or a one-photon mixture of the **actual tilted states** gives $L=A$ for unit contrast. A nominal pure photon in the intended mode gives $L=1$. With a single on/off counter of efficiency $\eta$ and independent dark probability $d$, one photon gives $d+(1-d)\eta q_{\rm nominal}$. For $k$ photons occupying that same mode the no-mark probability is $(1-d)(1-\eta q_{\rm nominal})^k$. Average this over independently bounded source populations. Timing windows, dead time, other modes and multiphoton contamination must be included in the error budget or modeled separately. An ideal single photon has one mark across all ideal outputs, including the diverted path. None of the scalar classical laws here supplies the joint pattern by itself.
* Standard optics can also implement the proposed nonlinear receiver electronically. A failure excludes the stated alignment and interface together. It cannot establish a departure from quantum optics or derive a discrete unit of action.

## Independent checks and failures

Run `python3 -B LocalExchange/spareinput.py` with the [replay environment](README.md#replay), seed 79016. Direct normalized complex rows and independent random diversion each used 420,000 launches per case and setting. Sampling errors are in the [trial table](spareinput-trials.csv). A real-coordinate integral with 8 to 512 nodes per axis checks smooth profiles. The [raw comparison](spareinput-data.csv) includes the held-out nonmonotone ring of [79I](justtheshares.md).

The cost still works for the source flag control, while the slope misses its common-response prediction by about .04. A partially polarized pulse breaks the cost estimate by about .07. A meter switched on opening the spare input imitates the conventional three-path rate despite the tilted source. The next question is how much of the inference survives these failures.
