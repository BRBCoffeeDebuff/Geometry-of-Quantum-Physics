# Optimal one-delay tests on a bounded meter

[Reader](oneclock.md) · [Screen](oneclock-protocol.md) · [Checks](oneclock-check.md)

## 1. The controlled quantity

Let $X=H_M/E$ relative to a sharp empty initial meter, where $E>0$ is the input budget. For the prepared ensemble assume the final spectral probability $\mu$ of $X$ lies in $[0,1]$. A sufficient condition is [46I's closed account](splitloss-proof.md) with no other supply and all final contributions nonnegative. Spectra and correlations with the support are otherwise arbitrary. Each launch is fresh, with the same law. No selection on lamp or exit is used.

After capture, apply a controlled $e^{i\theta X}$ to one arm of a balanced two-state reference. With the convention $e^{-i H_M \Delta t/b}$ this is a relative delay of magnitude $\theta b/E$, with arms chosen for the stated sign. If $E=b\omega$ the magnitude is $\theta/\omega$. The control is relative to the calibrated energy zero. It requires coherent access while the deposit remains isolated. Pure common free evolution of both alternatives cannot implement it. This is a special case of [Ramsey heat statistics and 37I](oneclock-protocol.md).

Read the reference along the equatorial state $(|0\rangle+e^{i\phi}|1\rangle)/\sqrt2$. The probability of that outcome is
$$
 p_{\theta,\phi}=\tfrac12(1+\Re[e^{-i\phi}\chi(\theta)]),\qquad
 \chi(\theta)=\int e^{i\theta x}\,d\mu(x).
$$
This follows by taking the partial trace over the apparatus. Entanglement with the support is allowed. A classical random phase plate in one arm of a balanced interferometer obeys the same intensity formula. A phase shift on a discarded mode alone leaves the other arm without a common coherent reference and cannot reveal this characteristic function.

At $\theta=2\pi,\phi=\pi$ the response is $\int\sin^2(\pi x)d\mu$. It vanishes exactly for endpoint support. More generally
$$
 \Pr(\delta\le X\le 1-\delta)\le p_{2\pi,\pi}/\sin^2(\pi\delta)
$$
for $0<\delta\le1/2$. Equality is possible by placing interior weight at either boundary of the interval and the rest at endpoints. At $\theta=\pi,\phi=\pi/2$ the excess $2p-1=\int\sin(\pi x)d\mu$ also detects all interior values and rises linearly near zero. At $\theta=\pi,\phi=\pi$, $p$ equals the full-deposit probability under the endpoint promise. It measures a smooth weighted average otherwise.

## 2. Largest guaranteed probability difference

Null laws have support in $\{0,1\}$. Alternative laws put at least $\alpha$ mass in $[\delta,1-\delta]$, $0<\alpha\le1$. Keep the same $0\le\theta\le2\pi$ for all launches. Consider the infimum of the alternative probability minus the supremum under the null. Flipping the decision is allowed. For each setting, the maximum difference over binary measurements with one controlled invocation and initially independent reference is
$$
 G(\theta)=\alpha\sin(\delta\theta/2)\sin((1-\delta)\theta/2).
$$
Indeed the centered readout $\phi=\theta/2$ gives equal endpoint probabilities $p_0=\cos^2(\theta/4)$, and everywhere else the probability increases toward the center. The smallest interior excess equals $G/\alpha$ by subtraction of two cosines.

For optimality compare the symmetric endpoint law with the law retaining fraction $1-\alpha$ of those endpoints and moving fraction $\alpha$ equally to the two nearest interior edges. Their characteristic functions differ by $2G e^{i\theta/2}$. The reference output states have identical diagonals. For a pure probe, possibly with an ancillary system, write it as $|0\rangle u+|1\rangle v$ with $\|u\|^2+\|v\|^2=1$. The trace distance of the two outputs is $2G\|u\|\|v\|\le G$, by diagonalizing the off-diagonal difference on the two arm vectors. Purification or convexity covers mixed inputs. Thus no probability difference can be larger on this pair. This argument allows reading the reference and its ancilla only.

When $0<\delta<1/2$ the unique maximizing $\theta$ lies between $\pi$ and $2\pi$, solving
$$
 \delta\cot(\delta\theta/2)+(1-\delta)\cot((1-\delta)\theta/2)=0 .
$$
The left side decreases strictly and changes sign between these endpoints. For $\delta=1/2$ the maximum is at $2\pi$. At $\delta=1/4$ the product is $\sin u\sin3u=3\sin^2u-4\sin^4u$ with $u=\theta/8$, giving $\theta=8\arcsin\sqrt{3/8}$ and $G=9\alpha/16$.

## 3. Best asymptotic error exponent with classical feedback

Allow arbitrary delay and reference settings chosen from previous observed data, but at most one controlled invocation per launch with $0\le\theta\le2\pi$, fresh uncorrelated systems and no coherent memory across launches. Define $q=\alpha\sin^2(\pi\delta)$. Under the full-turn test a single response rules out the ideal null and the worst miss probability after $n$ launches is $(1-q)^n$.

For a lower bound on any such design take the point law at zero and the alternative with mass $1-\alpha$ there and $\alpha$ at $\delta$. The reference output under zero is the original probe. For its purification, the squared overlap with the phase-rotated probe is
$$
 |1-w+w e^{i\theta\delta}|^2
 =1-4w(1-w)\sin^2(\theta\delta/2)\ge1-\sin^2(\pi\delta),
$$
where $w$ is the occupied reference arm probability. After mixing the two cases, the expectation of this alternative in the original probe is at least $1-q$. For any readout the classical affinity $\sum_j\sqrt{p_j p'_j}$ is at least $\sqrt{1-q}$. For example apply Cauchy–Schwarz to each positive measurement effect between the original and rotated probe, then the triangle inequality. For the mixture use the Euclidean norm of the two weighted square roots in each term and the vector triangle inequality.

Grouping outcomes by common prior histories multiplies the conditional lower bounds, giving affinity at least $(1-q)^{n/2}$ even with feedback. Total variation is at most $\sqrt{1-(1-q)^n}$ by Cauchy–Schwarz. The worst of the two directional errors is therefore at least
$$
 \tfrac12(1-\sqrt{1-(1-q)^n})\ \ge\ (1-q)^n/4 .
$$
The minimax error exponent at fixed $\alpha,\delta$ is exactly $-\log(1-q)$ if $q<1$. For $q=1$ one trial suffices. At directional tolerance $\epsilon$ the lower and upper launch counts for $0<q<1$ are the ceilings of $\log[1/(4\epsilon(1-\epsilon))]$ and $\log(1/\epsilon)$ respectively divided **before rounding** by the exponent. This leaves a finite-sample gap. No comparison to unrestricted calorimetry or multi-query coherent strategies is implied.

## 4. Boundaries of the inference

* An arbitrarily sharp continuous law near zero can approximate silence. No finite error proves exact atoms. A full turn treats every integer as an endpoint if the energy budget fails. On the half-turn sine test equal weight at .5 and 1.5 cancels. At two turns .5 gives perfect silence.
* For an unknown distribution of incoming frequencies, a common fixed delay represents different fractions of a cycle. A known fractional frequency error $\beta$ gives a full-turn phase error at most $2\pi\beta$ on a full deposit. An uncontrolled supply permits larger errors. Timing a different stage of capture in each arm changes the experiment.
* A gate that reads the flag and applies a full cycle irrespective of the meter passes the endpoint test trivially. Independent spectroscopy and validation at interior energies matter. If an initially unknown state or the apparatus has access to the clock choice, the common distribution premise can fail.
* The sharp support assumption buys the single delay. [37I](local-proof.md) uses broader controls for a different question that includes wrong labels, multiple pads and unbounded spectra. Ordinary phase-overlap geometry gives the present comparison without any change to quantum mechanics.
