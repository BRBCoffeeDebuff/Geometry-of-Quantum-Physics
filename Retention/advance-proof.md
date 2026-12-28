# 31E · A worst-case time bound for a local energy test

[Explanation](advance.md) · [Prior work and frozen protocol](advance-protocol.md) · [Reproducible calculation](advance.py)

## What is actually controlled

Let $\omega>0$ be the calibrated input angular frequency and $\kappa>0$ the common conversion from angular frequency to energy. Define $E_*=\kappa\omega$. At an agreed time, isolate both pads, preserve an energy-degenerate record of which site fired, and disable all further heating, discharge and reset during the interrogation. Denote an individual pad's energy above its ground reference by D, a nonnegative self-adjoint operator. Where there is exactly one mark choose the marked pad. Perform an independent two-branch experiment on its state. Hold all spectators to **identical** evolution on both alternatives. In the relative description the branch operators are

$$
e^{-i\omega t} I,\qquad e^{-iDt/\kappa}.
$$

The second is a controlled additional evolution. It requires access to the full desired generator with calibrated strength and zero. A free wait common to both branches cancels. The phase of the unitary matters, including any vacuum offset. If coupling to an unobserved system also differs on the two alternatives, this premise has changed. The reference, reversible control and phase readout have physical costs outside the quoted interrogation time.

Start the clock in an equal superposition, recombine with a balanced unitary and measure the difference exit. The alarm effect at time t is the squared difference of the two operators divided by four,

$$
M(t)=\tfrac12[I-\cos((D/E_*-1)\omega t)] .
$$

By spectral calculus, an energy ratio $v=D/E_*$ contributes $\sin^2((v-1)\omega t/2)$, integrated against its spectral distribution. Correlations with other systems and coherences in the energy basis require no correction. This is the [known interferometric energy check](advance-protocol.md), applied to the post-capture pad. The classical analogue with a calibrated frequency proportional to stored energy has the same difference power. A linear classical oscillator of fixed frequency **independent of its energy** need not behave that way.

No numerical value of $\kappa$ has to be dialed into the apparatus. Its use as a common conversion is a hypothesis. With unequal conversions the comparison tests frequencies instead of a common energy unit. A successful comparison also does not distinguish payment by a battery from payment by the pulse. Controlling the whole box with a conserved total gives the same phase for $(1,0)$ and $(.985,.015)$ in units of $E_*$, independent of how the sum was divided.

## An established sharp deadline

Choose $0<\delta<1$. Draw t independently in $[0,T]$, and set $u=t/T$. For a probability law $\mu$ on $[0,1]$ let $f(x)=\int\cos(xu)\,d\mu(u)$. The mean alarm at v is $(1-f((v-1)\omega T))/2$. To guarantee probability at least one half whenever $|v-1|\ge\delta$, require $f(x)\le0$ for every $x\ge\delta\omega T$. The positive deviations alone cover this entire ray when there is no upper limit on the pad spectrum.

This is exactly [Logan's problem A](https://arxiv.org/abs/1904.11328), §1.1, Eq. (1.1). It gives the optimal law and deadline

$$
T_{\min}=\frac{\pi}{\omega\delta},\qquad
d\mu(u)=\frac{\pi}{2}\sin(\pi u)\,du,\qquad
f(x)=\frac{\cos^2(x/2)}{1-x^2/\pi^2}.
$$

Integrating the product of the sine and cosine gives the last expression. At $\pi$ take the continuous value zero. The function is nonpositive thereafter. For $\delta=.01$ the maximum and mean times are 50 and 25 input periods. At discrepancy $1.5\delta$, $f=-.4$ and the alarm probability is .70. A uniform choice over the same interval fails, for example near $x=5\pi/2$, where $\sin x/x$ is positive.

**A short lower-bound proof.** Suppose $f\le0$ on $[c,\infty)$ with $c<\pi$. The cosine transform of a compact probability measure is analytic and $f(0)=1$. Choose $c<a<\pi$ with $f(a)<0$. For integer m form

$$
S_m=\sum_{|j|<m}(1-|j|/m)f((2j+1)a)
=\int\cos(au)\,\frac{1}{m}\left(\frac{\sin(mau)}{\sin(au)}\right)^2\,d\mu(u).
$$

This is the squared geometric sum, with continuous values at zero. Each term on the left is nonpositive by evenness, and the j = 0 term gives $S_m\le f(a)<0$. On the right the only possible negative region has $\pi/2\le au\le a<\pi$ where the sine in the denominator is bounded away from zero. Its negative part is bounded by a constant times $1/m$. Contradiction. This proves necessity within the stated experiment, without needing the stronger known uniqueness assertion. It says nothing about multi-query filters, a known cutoff, different observables or a lower bound on a particle's flight time.

## From all the records to a statement about the marked pad

Let F mean exactly one flag and A the binary alarm when F holds. Assign score 1 to $F^c$ and $2A$ to F. Let J project onto F and $|D/E_*-1|<.01$ for the designated marked pad. Then

$$
P(J)\ \ge\ 1-E[Z].
$$

Indeed every spectral component outside J contributes at least one to the expected score and all others contribute nonnegatively. This is a population claim under the quantum law, with no input purity or upper energy bound, no monitoring of escape paths and no identification of a particular true launch. If the [independent input test and spectral energy balance](pad-proof.md#state-at-the-boundary) hold too, Q denotes total energy exactly $E_*$ at isolation. Q and J then commute, so $P(QJ)\ge P(Q)-E[Z]$. Passing both would give probability above .49167914 of a single energy overall and more than 99% of it on the marked pad. This weaker joint claim is the one requiring the input model and control of work. The stand-alone J bound has a different meaning.

For a continuous ideal timing law, an **exactly zero population mean** would imply one mark on every launch and a spectral point at the target, because the integrated alarm is strictly positive at every nonzero error. Tiny departures give arbitrarily small alarm rates. No finite run of quiet observations establishes a point mass. A change of temperature, uncontrolled dephasing or phase bias can produce alarms without an energy defect.

## Aliases and controls

A single delay T misses every deviation $2k\delta$. Two incommensurate times have no common exact nonzero error with zero alarm, but they do admit simultaneous near returns. In fact no finite menu of times works uniformly on an unbounded spectrum. For m times partition the unit m-cube into $K^m$ equal boxes. Among $K^m+1$ successive integer multiples of the vector $\omega(t_1,\ldots,t_m)/(2\pi)$ modulo one, two share a box. Their positive difference is an integer deviation from the target giving alarm at most $\pi^2/K^2$ for **every** setting. Either an exact return repeats or such deviations grow without bound. This is ordinary phase recurrence. It does not invalidate the ideal continuous distribution. It does rule out quietly replacing it by an arbitrary finite grid.

[Alias table](advance-alias.csv) includes a zero on a 16-point midpoint menu at 64 error units, and near silence with times $T,T/\sqrt2$ at 1,154 error units. A controller whose calibrated distribution differs in total variation by b adds at most $2b$ score bias, regardless of energy. A finite discrete distribution and a continuous one have total variation one. Merely small errors in programmed time do not give this guarantee. [Control calculations](advance-controls.csv) also show that a gain $1/.985$ in the branch evolution hides the entire .015 diversion. A .1% gain error on a correct pad produces an alarm probability .00731, exceeding the stated mean bias budget after the factor two. In the absence of independent checks this is a mathematical proposal.

## Forecast and verification

Use the [31D instrument forecast](escape-proof.md) at a = 1 on fresh gates, with the escape meter replaced by this test. A .95 single and .05 vacuum mixture, occupied flag probability .995, vacuum flag probability .001, and full collection on 99% of occupied branches are specified for power alone. Keep all silent and double flags. For target payments the local alarm never fires. For a single marked empty pad it fires with probability .500050005. Replacing every successful paid level by .985 adds the .70 alarm contribution on those same marked branches. The [full table](advance-model.csv) gives mean scores .0651393 and 1.373946 respectively. For a controlled total including all outputs both instead give .0556905. An external supply, an unmeasured output, a crossed site and very rare bright launches are included. The total with external work in this diagnostic means the post-capture box energy above the empty reference.

Use 16,384 independent receiver launches. Retain setting, flags, timestamps, faults, clock output and any indication of imperfect coherence. Bound the adverse score effect of all imperfections by .004 per mean. Verify with isolated known loads, empty-pad phase, a deliberately offset reference and independent checks on spectator invariance, preparation stability, mode degeneracies, reference isolation, recovery and selection. No filtering on a successful fringe. Reject $E[Z]\ge .130$ at observed mean below .095. [Hoeffding tails](advance-test.csv) for width two give size below .000382 and power above .99582 at the forecast. Thus passing supports $P(J)>.87$. The optional 30Z union size is below .004190 before calibration errors. Along with the previous alternative designs from 30V to 31D the total nominal size remains below .00675. Hardware feasibility of coherent control over a dissipative pad has not been established.

Run advance.py and advance_plot.py per [replay](README.md#replay). [Numerical integration](advance-data.csv) uses unit-normalized Gauss–Legendre integration with a sine-weighted density and direct two-branch propagation. Orders 256 and 512 change the result by less than $3.4\times10^{-14}$. Final deviation below $2.2\times10^{-14}$ includes held-out 1.37% and 4.3% cases. [Coherent joint matrices](advance-joint.csv) test 96 superpositions in random bases at fixed total energy, seed 3105002. The local calculation agrees with the spectral mixture within $6\times10^{-16}$ and the global alarm is below $2\times10^{-31}$. [Simulated launches](advance-sample.csv) draw the delay by inverse cumulative probability, seed 3105001. Eight sample means at 16,384 and 131,072 gates meet joint 99% Hoeffding radii .03002 and .01062. Neither counts nor simulation regions are hardware evidence.
