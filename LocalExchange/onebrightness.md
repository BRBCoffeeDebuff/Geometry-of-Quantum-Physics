# 66R · One brightness can hide the difference at every angle

[Index](README.md) · [Prior work and test design](onebrightness-protocol.md) · [Program](onebrightness.py) · [Data](onebrightness-data.csv) · [Scan](onebrightness-scan.csv) · [Sectors](onebrightness-sectors.csv) · [Trials](onebrightness-trials.csv) · [Replay](README.md#replay)

Imagine turning a polarizer through every angle. Plot the fraction of sole marks at A against $\cos^2\theta$. Even **perfect agreement at every angle** can be manufactured by two independent quantum receivers illuminated by an ordinary coherent wave.

Here is the catch. In the constructed example the receiver sometimes becomes *less* likely to light as more photons arrive. At the 70/30 split it leaves both lamps blank about 64% of the time. Doubling the mean input, with the same receiver, changes the fraction among sole marks to **68.91%**. No useful matched receiver of this kind can give the exact angular curve at two different brightnesses.

![A tuned detector with a decreasing response beyond two photons and the signed score at two input means](onebrightness.png)

## What one scan can hide

Keep [66Q's assumptions and score](splitodds.md). Put $x=pL$, $y=L-x$ and fix $L>0$. A nontrivial blank function $B$ is entire, bounded by $e^{2|z|}$, and strictly between zero and one for positive real arguments. Exact angular agreement on an open interval gives the entire identity

$$
 y[1-B(x)]B(y)=x[1-B(y)]B(x).
$$

At $x=0$ it forces $B(0)=1$. Thus perfect agreement already excludes dark events. The following classification uses arbitrary bounded diagonal binary measurements.

**Necessity.** Rewriting gives $y B(y)=[x+(y-x)B(y)] B(x)$. If $B(x)$ vanishes, $B(y)$ vanishes too, since $B(0)$ and $B(L)$ are positive. The bracket then equals $x\ne0$, so the multiplicities agree. By [Hadamard factorization](onebrightness-protocol.md), two entire functions of at most exponential type with identical zeros including multiplicities have ratio equal to the exponential of an affine function. Use the same genus-one factors in each product. The ratio $B(x)/B(L-x)$ is positive for real $0<x<L$ and equals one at the midpoint. Hence it is $e^{k(L-2x)}$ for real $k$. Substitution gives

$$
 B(x)=1-kx\int_0^1 e^{k(L-2x)t}\,dt .
$$

This formula includes the removable midpoint. $k=0$ gives no marks, and $k<0$ would give $B(x)>1$ on positive inputs. The one-photon response $1-b_1=(e^{kL}-1)/L$ fixes the only remaining parameter.

**Sufficiency.** Multiplying by $e^x$ and comparing coefficients gives $b_0=1$ and

$$
 1-b_n=kn\int_0^1 e^{kLt}(1-2kt)^{n-1}\,dt,\qquad n\ge1.
$$

These candidates qualify exactly when every coefficient is a probability. Any such sequence defines the diagonal mark effect and its complement. The formula for $B$ indeed satisfies $B(x)=e^{k(L-2x)}B(L-x)$ by direct substitution, and the required identity follows. In particular, for $0<k\le1/2$ and $kL\le\log2$, the integral expression for the mark is nonnegative and at most

$$
 e^{kL}[1-(1-2k)^n]/2\le1.
$$

This gives a whole family, without requiring this sufficient range to be sharp. Take $k=.4,L=1$. The mark probabilities for one, two, three photons are .491825, .564029, .563191. Choosing $k=-.1$ or $.9$ at this brightness already fails at one photon. An apparatus could measure number and then report a randomized bit. That presupposes the very number measurement we wish ultimately to explain.

**Two consequences.** For any valid nontrivial member,

$$
 1-B(x)=\frac{x(1-e^{k(L-2x)})}{2x-L}
       =\frac12+\frac{L}{4x}+O(x^{-2})\quad (x\to+\infty).
$$

The limit of $4x[1/2-B(x)]$ recovers the unique possible tuned brightness. Thus two distinct angular scans cannot both be exact. Also the mark probability tends to one half **from above**. A sequence of nondecreasing number responses would have nondecreasing Poisson averages, by adding an independent Poisson count. So every useful exact mimic under these assumptions must abandon monotonicity. The large intensities here are a proof device using analytic continuation. They need not be measured.

## Experiment and independent checks

A passive splitter receives one coherent pulse plus vacuum. Read both binary outputs, including none and both. Match the ordinary counter's per-photon efficiency to $e^{.4}-1$. The numbers are unconditional except the indicated fraction. A zero signed score means the sole marks have the splitter weights when they occur.

| Receiver and mean | Neither | A alone | B alone | Both | A among singles | Score |
|---|---:|---:|---:|---:|---:|---:|
| Tuned, 1 | .64479 | .22508 | .09646 | .03367 | .70000 | 0 |
| Ordinary, 1 | .61151 | .25131 | .09722 | .03996 | .72105 | .00734 |
| Tuned, 2 | .46223 | .30712 | .13858 | .09207 | .68908 | −.00487 |
| Ordinary, 2 | .37394 | .37052 | .12836 | .12718 | .74271 | .02130 |

Numerical integration of the number responses followed by Poisson averaging through 45 agrees with the closed formula within $10^{-11}$. For means at most two the omitted probability is bounded by $2^{46}/46!$ using the factorial moment. A separate total-number calculation splits binomially and agrees to the same tolerance at 70/30. The balanced control is exact by symmetry.

The seeded two-million-launch comparison at total two gives −.00455255, crossing the registered .004 cutoff. Under the zero-score hypothesis and at most .001 adverse bias, the two-sided false rejection bound is $2e^{-36}$. The predicted .004868 shift is less than .005, so worst-case power is unresolved despite this simulated rejection. Calibrate the input power, dark probability, mismatch, number measurement, randomization and lost trials independently. No experimental claim follows.

The example exchanges an angular law for a tailored count response. It simplifies the logical test of what a curve proves. It adds assumptions as a physical explanation. A third output allows two local powers to vary separately at fixed total.
