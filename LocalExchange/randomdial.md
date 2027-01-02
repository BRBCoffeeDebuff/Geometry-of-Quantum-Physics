# 74H · A warning when two positive readings disagree

[Index](README.md) · [Prior work and test design](randomdial-protocol.md) · [Program](randomdial.py) · [Data](randomdial-data.csv) · [Integration](randomdial-quadrature.csv) · [Grid](randomdial-grid.csv) · [Bounds](randomdial-bounds.csv) · [Controls](randomdial-controls.csv) · [First failure](randomdial-failed.csv) · [Launches](randomdial-launches.csv) · [Power](randomdial-power.csv) · [Trials](randomdial-trials.csv) · [Replay](README.md#replay)

**How do we test whether all nonempty readings have the same size if nobody tells us the size?** Compare two of them. Ask three questions. Did the first amount turn a reference pointer? Did the second? Did their difference? A turn sometimes fails to register. But if the first two amounts are both positive **and different**, all three tests can light together.

Keep the [random selection](twochords.md) of the left deposit, the right deposit or their sum, with a separate choice for each launch. This is important because two half-portions and their sum make two different positive sizes. A full delivery to one port has only one positive size. Count a warning if all three reference probes light. Keep every pair in the denominator.

![A setting drawn from a continuous interval makes response rise monotonically. A common active amount in one port gives no pair warnings. Splits give a positive rate for every nonzero size shown.](randomdial.png)

Choosing a fresh strength on a continuous interval makes large turns easier to see. At a fixed setting a giant turn can put a pointer almost exactly back at its starting point. That was enough to defeat every finite menu in [74G](twochords.md). The new comparison works in ideal arithmetic without knowing the gain, the active amount or a ceiling. Its assumptions about storage, random settings and independent samples do real work.

## A concrete prediction

In 25% of launches nothing arrives. In the rest, let the total give a base phase of $2\pi$. At a fixed strength of one it can be invisible. With the randomized probes, compare whole pulses with a variant in which 10% of **all** launches give equal halves. In the second case expect about **66 pair warnings per 65,536 pairs** in the ideal instrument. Whole pulses produce none. If only splitting matters, two separate port probes on one launch give a more sensitive test. They miss variations in amount when every pulse remains whole.

| Preparation | Pair warning rate | Both port references fire |
|---|---:|---:|
| All active pulses whole, one size | 0 | 0 |
| 10% of launches split equally | .001014 | .003843 |
| Every active pulse split equally | .004074 | .028823 |
| Two whole sizes, $2\pi$ and $\pi$ | .002037 | 0 |
| Nearly equal large split from 74G | .037250 | .187500 |

These are probe outcomes. There are no inferred coincidences between photon counters. A conventional quantum experiment would require nondestructive access to two stored observables and their difference. A classical store with the same energy law and independent probes gives the same table.

## The measurement law

Let $X$ be the energy selected from one launch, multiplied by a common positive gain $\beta$ in radians per energy. Take an independent copy $Y$ from another launch, with new selector. On the stored readings perform three reference experiments with phases $s_1 X,s_2 Y,s_3(X-Y)$, respectively. The difference is taken between **selected readings from different launches**. Each reference starts with equal arms. It signals at the difference output with probability $|(1-e^{isx})/2|^2$. In the quantum model use commuting controls diagonal in the stored amounts and independent reference qubits. Conditional on joint spectral values the three probabilities multiply. A common phase error, direct disturbance of the store, or reuse of the same reading invalidates that step.

Independently choose each $s$ on $[0,1]$ with density $3(1-s)^2$, for example the minimum of three independent uniform variables. The averaged response is even, with
$$
 D(x)=\int_0^1 3(1-s)^2\sin^2(sx/2)\,ds
 =\frac12-\frac{3(x-\sin x)}{x^3},\qquad D(0)=0 .
$$
The expression follows by integrating twice by parts. The small-$x$ behavior is $x^2/40+O(x^4)$. For $x>0$ its derivative is $3[2x+x\cos x-3\sin x]/x^4$. The bracket and its first two derivatives vanish at zero and its third derivative is $x\sin x>0$ up to $\pi$. For $x\ge\pi$ the bracket is at least $x-3>0$. Thus $D$ increases strictly toward $1/2$ and never repeats on the positive axis. See the [prior work](randomdial-protocol.md) for known spectral filters, Ramsey measurements and the trigonometric inequality.

### Exact result

Let $m=\mathbb E D(X)$ and
$$
 Q=\mathbb E\left[D(X)D(Y)D(X-Y)\right].
$$
If $m=0$, all deposits vanish. Otherwise $Q=0$ **if and only if** the joint distribution is supported on the blank and exclusive deliveries of one common positive amount.

Indeed the integrand is nonnegative and vanishes exactly when one argument $X,Y$ is zero or the two are equal. If the distribution conditional on a positive value were not a point mass, two disjoint intervals would have positive probability. Independence would give positive probability of selecting one value from each, a contradiction. Conversely a common positive pooled amount forbids a triple signal. The independent choice of left, right and total then forces exclusive delivery by addition. The test says nothing about which side is selected next.

### What a small warning probability bounds

Two useful deductions do not assume a finite number of possible inputs. For $h>0$,
$$
 \Pr(X,Y\ge h,\ |X-Y|\ge h)\le Q/D(h)^3 .
$$
If $p_h=\Pr(X\ge h)>0$, averaging over $Y$ conditioned on $Y\ge h$ therefore gives at least one center $y\ge h$ with mass outside its radius-$h$ window **and** above threshold at most $Q/[p_h D(h)^3]$. One can lower-bound $p_h$ by $(m-D(h))/(1/2-D(h))$ when positive. Tiny signals remain unconstrained.

For a more direct bound write $U=\beta L,V=\beta R$ for the two port energies in base phase units. If both are at least $h$, at least one of $U$ and $U+V$ differs from any fixed $Y$ by at least $h/2$. Each choice has probability $1/3$, and both readings are at least $h$. Hence
$$
 \Pr(\min(U,V)\ge h)\le\frac{3Q}{mD(h)D(h/2)}.                       \tag{1}
$$
Alternatively read the two ports of one launch with independent random strengths. The double-signal probability $J=\mathbb E[D(U)D(V)]$ satisfies
$$
 \Pr(\min(U,V)\ge h)\le J/D(h)^2 .                                  \tag{2}
$$
A pair test can detect both size variation and sharing. Test (2) is cheaper and substantially sharper for actual sharing. To use either bound at a specified energy in joules requires a lower gain calibration. Probabilities of rare events do not bound the mean energy those events carry.

### Calibration and the finite dial

Suppose each strength is rounded to the nearest multiple of $1/N$. Since the derivative of the unmixed output probability with respect to strength is bounded by $|x|/2$, the ideal and rounded pair warning rates differ by at most
$$
 \frac{\mathbb E[X+Y+|X-Y|]}{4N}\le\frac{\mathbb E X}{N}.
$$
This requires an upper bound on the **mean in phase units**, weaker than a per-pulse ceiling. At $\mathbb E X\le\pi$, $N=131072$ leaves less than .0000240 absolute rate error for rounding. Other errors need their own budget. Alternatively, for an actual continuous distribution within total variation $\delta$ of the intended law at each independent probe the error is at most $3\delta$. A purely discrete dial has total variation one against a density. A probability histogram with arbitrary fine bins alone cannot establish the needed continuous control.

For every $N$, equal halves of $2\pi N$ apiece give exactly zero signal on a rational grid of step $1/N$, even as their ideal analog pair rate approaches .03125. Merely using a high precision digital pseudorandom generator cannot establish the unbounded theorem. [Numerical comparison](randomdial-grid.csv) includes both a fixed physical input and this moving counterexample.

## Registered statistical test

Use disjoint independent pairs. Assume the total absolute bias in the warning probability is at most .00005, covering drift, accidental reference signals, finite settings, storage and gain mismatches, missed gates and timing errors. This is an assumed calibration target. Test with known blank, equal and unequal inputs and vary storage time, reverse the reference order and verify common gain. The absolute error guarantee must apply to the tested inputs. A 20% gain error on one side of a whole source gives a false warning probability .000768. Reusing a reading or erasing the store can drive the split rate to zero.

For the primary $n=65,536$ pairs, reject the whole common-amount family at **11 or more** warnings. Under the worst allowed null the exact binomial upper tail is .00060232. Under the split alternative reduced by the bias allowance the probability of rejection exceeds .999. At the descriptive $n=4096$ comparison, four warnings suffice and power is .55642. The worst-bias simulations gave 19 rejections in 20,000 large whole runs and 20,000 in 20,000 large split runs.

If no warning is observed, the 99.9% upper bound on the ideal rate is $1-.001^{1/n}+.00005=.00015540$ at the large sample size. With an **independent hard** lower bound $m\ge.18$, (1) then limits the fraction with both ports at least $\pi$ to .2271. A separate experiment with zero direct double signals on 65,536 launches at the same bias and confidence gives .004044 by (2). These are separate designs, not a simultaneous claim. Only the pair rejection above was confirmatory. A lower bound on $m$ from finite data would need its own confidence allocation.

## Reproduction and failures

Run `python3 -B LocalExchange/randomdial.py` in a disposable copy with seed 74008. The [first implementation failed](randomdial-failed.csv) its predeclared check. The lookup arrays for the second random draw were overwritten by sampled values from the first. This changed the second distribution. The all-split estimate .005318 missed .004074 by more than the .000722 tolerance. The program replays this failure separately. Restoring the original lookup arrays with the same seed and tolerance gave .003967 in 262,144 direct pairs. All corrected cases met five standard errors plus .0001. The direct calculation simulates reference arms, random settings and individual launches. Count experiments use independently calculated probabilities. Quadrature error on the test set through phase 121 fell from .187 at order 8 to below $10^{-9}$ at order 64 and finer. The tests include 1,500 independent random laws for (1)–(2). No observations were taken from hardware.

**Decision.** Keep the short comparison of two positive readings. It avoids tuning to a known size, but the independent pairs and undisturbed repeated reads are extra physical requirements. It does not explain the production of a fixed amount. The next question is whether a single stored launch suffices and how to separate the active probability from an unknown scale.
