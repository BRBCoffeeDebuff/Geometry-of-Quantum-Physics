# 74J · One reference can reveal sharing even at high gain

[Index](README.md) · [Prior work and test design](portproduct-protocol.md) · [Program](portproduct.py) · [Data](portproduct-data.csv) · [Scan](portproduct-scan.csv) · [Bounds](portproduct-bounds.csv) · [Controls](portproduct-grid.csv) · [Integration](portproduct-quadrature.csv) · [Launches](portproduct-launches.csv) · [Power](portproduct-power.csv) · [Trials](portproduct-trials.csv) · [Replay](README.md#replay)

**Keep track of which ports we asked about.** On half the launches, look at one randomly chosen port. On the other half, use the same reference to look at both, with an independent random strength and sign on each side. All launches stay in the denominator of their respective group. Each launch gives just one binary reference result.

If a pulse arrives whole, looking at both ports should give exactly twice the rate of looking at one random port. The reason is simple. A single look has a fifty-fifty chance of missing the busy port. A joint look includes it every time. When the pulse splits, the two turns interact in the same reference and the joint rate falls below that prediction.

![Twice the single rate equals the joint rate for the whole source. The split source has a lower joint rate. Tagging the sum alone changes sign at small gain.](portproduct.png)

Revisit [74I's two difficult sources](oneprobe.md). Both average .60 energy units. One delivers one unit to one side on 60% of launches. The other sends .75 units to each side together on 40% of launches. At gain 100 their three pooled rates agreed within .000041. Here a change to the experiment and two separate averages expose the difference.

| Source | Random single port $s$ | Joint $j$ | $4s-2j$ | Two independent reference signals together |
|---|---:|---:|---:|---:|
| Whole | .149910 | .299819 | 0 | 0 |
| Split | .199786 | .200000 | .399143 | .099786 |

The independent signs and strengths on a joint launch matter. Simply remembering which subgroup the old launches belonged to does not implement every part of this test.

## One reference, two observable bounds

Assume two finite nonnegative deposits $L,R$ and stable positive phase sensitivities $\beta_L,\beta_R$, which may be unequal. Write $U=\beta_L L$, $V=\beta_R R$. The contacts can be correlated and arbitrarily bright. The coin choices are independent of the committed amounts. Assume the reference sees additive phases on the same energy coordinates in the joint and single experiments. Use [74H's bounded random magnitude](randomdial.md) with density $3(1-s)^2$ and a fair sign. If $T$ is this signed draw,
$$
 K(x)=\mathbb E\cos(Tx)=6(x-\sin x)/x^3,\qquad S(x)=1-K(x),\quad S(0)=0.
$$
Then $0<S(x)<1$ for $x>0$ and $S$ increases strictly toward 1.

The probability of the reference difference output at phase $z$ is $(1-\cos z)/2$. The first protocol chooses $TU$ or $TV$ with equal probability. The joint protocol uses $T U+T'V$ with $T'$ an independent copy. Average over controls first. Independence of the strengths gives
$$
 4s=\mathbb E[S(U)+S(V)],\qquad 2j=1-\mathbb E[K(U)K(V)].
$$
Subtracting,
$$
 \boxed{F=4s-2j=\mathbb E[S(U)S(V)]}.                              \tag{1}
$$
Equivalently $F/4$ is the double-signal probability of two independent reference probes, one per port, on the same preparation. The two arms may be computed classically or by a quantum control on the two commuting observables. This does not turn fractional classical deposits into photon-counter coincidences.

Consequently $F=0$ exactly when at most one port is positive almost surely. It permits blanks, missing action at the center, genuinely wrong destinations and arbitrary nonzero sizes. It needs neither identical port gains nor a common action unit. For thresholds $b,c>0$,
$$
 \Pr(U\ge b,V\ge c)\le\frac{F}{S(b)S(c)},\qquad
 F\le\Pr(L>0,R>0).
$$
The first is sharp up to clipping at one, by putting the shared mass at the thresholds and the rest on the axes. The second can be approached by very large simultaneous phases. For any fixed population with both gains multiplied by $\lambda$, dominated convergence gives
$$
 \lim_{\lambda\to\infty} F(\lambda)=\Pr(L>0,R>0).
$$
There is no uniform finite gain guaranteeing a desired approximation. A port phase .001 paired with 200 gives a contrast of only about $5\times10^{-8}$. A lower gain calibration converts the upper bound into an energy statement. No count of positive launches by itself sets a lower bound on the mean amount in the smaller port.

## Why the signs matter

* **Equal magnitude with random relative sign.** Average a sum turn and a difference turn using the same $T$ on both sides. The contrast becomes $\mathbb E[(1-\cos TU)(1-\cos TV)]$. It still vanishes exactly for exclusive delivery because the union of the two sets of zero angles has measure zero for any two positive amounts. It can exceed the split frequency. In the 40% example it approaches .60. Do not use (1)'s calibrated probability bounds for this protocol.
* **Sum alone.** Its integrand after averaging is $S(U)+S(V)-S(U+V)$. For small equal positive phases this is negative since $S(x)\sim x^2/20$. For large equal phases it approaches 1. Mixing two such split populations can give exactly zero. The [constructed example](portproduct-data.csv) combines the equal splits at gains .5 and 100, interpreted at fixed gain as two sizes. Its independent-sign contrast is .005438 while the sum-only score vanishes. Known characteristic-function identities for a full family of sums do not justify one arbitrary average.
* **Different transfer on a joint launch.** A whole source at gain 4 with joint gain reduced by 20% gives false positive .09041. Reference loading, stored-energy changes and gains must be calibrated independently. Shared sampling times, sign errors, reference leakage and loss of launches can also change (1).
* **Finite digital controls.** Every grid $k/N$ misses port phases of $2\pi N$ each, although the analog value approaches one. The finite-mean rounding ideas of [74H](randomdial.md) still apply. If the step is $1/N$ on each port with rounding to nearest, the score bias is bounded by $\mathbb E(U+V)/N$ from the derivative bound on each contrast. Include this or an independent bound in the error budget. Very large gain can demand finer hardware.

## Precision, experiment and simpler comparisons

Switch randomly between an equal-probability port choice and independently signed joint tags after preparation. Use the same reference arms and gates. Inject blanks, then each port alone over the operating range to test equality of single and joint couplings with an unused input. Reversing signs and checking joint addition on known simultaneous deposits is also necessary. Do not infer the assumed accuracy from the simulated data.

Require absolute biases at most .001 per rate. With $n$ independent launches per type use $e=.001+\sqrt{\log(4000)/(2n)}$. Simultaneous coverage by Hoeffding over four tails is at least .999. Reject exclusivity only if $\hat F>6e$. A lower limit $\max(0,\hat F-6e)$ on the fraction of launches with both sides positive uses the same event. Use $\hat F+6e$ for the upper limit on the contrast. A significantly negative estimate first challenges the instrument model. No claim about amount quantization follows from this test.

At 16,384 launches per type the rejection threshold is .10146. In the high-gain rival the true contrast .39914 exceeds even twice that threshold, ensuring power at least .999. The first simulated interval [.31468,.51760] therefore implies a lower bound .31468 on the frequency of genuine splits under the assumptions. The upper endpoint is for $F$, **not** for that frequency. In 20,000 ideal large runs per model every split run rejected and no whole control did. At 512 per type only 3.105% of split runs rejected. Only the large comparison was confirmatory.

With direct two-reference access the hypotheses differ by almost ten percentage points in a coincidence rate that starts at zero. With ideal zero background, just 66 launches give over .999 probability of at least one coincidence under the rival. A calibrated double-reference background would need its own binomial decision. Direct energy measurements are more informative still. This method is useful only when two-port interactions with one reference are easier than independent readout of the individual contacts.

Run `python3 -B LocalExchange/portproduct.py` in a disposable copy. Seed 74010. Independent quadrature uses both amplitudes with signed settings and checks separate and common magnitudes. At degree 16 the largest error for independent tags was .284. Degree 64 and above reached $10^{-9}$ on the tested cases. Individual amplitude simulations at 262,144 launches per case met the declared tolerances, separately from the count experiments. [Prior work](portproduct-protocol.md) establishes related parity readouts and mutual-exclusivity identities. This is a proposed diagnostic in an engineered model, with no evidence of a discrepancy with quantum mechanics.

**Decision.** Keep the product formula for sharing. It has a simpler purpose than the pooled common-size test. Before adding any new apparatus, check whether the original phase-independent reset already exposes a product of two deposits by scanning the offsets alone.
