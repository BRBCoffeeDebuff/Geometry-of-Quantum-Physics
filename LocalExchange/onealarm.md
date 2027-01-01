# 72Z · One alarm for the whole thermal state

[Index](README.md) · [Prior work and test design](onealarm-protocol.md) · [Program](onealarm.py) · [Data](onealarm-data.csv) · [Precision](onealarm-precision.csv) · [Areas](onealarm-areas.csv) · [Rare events](onealarm-rare.csv) · [Trials](onealarm-trials.csv) · [Replay](README.md#replay)

**A meter with one warning light can test a property of the whole wave.** Let an atom and the wave exchange an excitation. Ask whether the energy of the pair changed by more than the meter can resolve. Repeat with a fresh preparation and a randomly chosen interaction strength each time. If the light almost never comes on, the wave must be close to the proposed thermal state and almost independent of whatever was hidden in its preparation. This needs the equilibrium and instrument assumptions below.

How close? At one reference gap per thermal energy, the planned example gives a **99.9% upper confidence bound of .08383 in trace distance after zero alarms in 100,000 launches**. This limits the difference in probability for any event measured on the prepared state, relative to a suitable product state. It is a design calculation and simulation. No such experiment has been performed here.

![At left, the state guarantee improves as the number of quiet trials grows and eventually reaches the resolution floor. At right, rare changes can dominate the mean work.](onealarm.png)

An alarm cannot say how expensive a change was. A very costly event that almost never occurs barely affects the state bound but can dominate the mean work. This is an important limit on what the warning light tells us. The light also presupposes an instrument that already makes a record.

## Preparation and readout

Use [72Y's oscillator, arbitrary spectator R, thermal system and independently thermal two-level reference](atomcheck.md). The unknown Gibbs state is $\rho=e^{-\beta H}/Z$, H can couple the wave to R, and $\Gamma=\rho\otimes\gamma$ includes the reference. Set $s=\beta a\omega>0$ for the candidate action a, clock frequency $\omega$ and independently known inverse temperature $\beta$. Write $q=e^{-s/2}$, $g=1/(1+q^2)$, $\gamma=g\,\mathrm{diag}(1,q^2)$. Assume faithful density operators. The target oscillator has weights $\tau_s(n)\propto e^{-sn}$. Use one calibrated Jaynes–Cummings exchange per fresh preparation. Its area t is independent of the state. A sign reversal implements the adjoint. Use equal probabilities for the two signs.

Measure uncoupled total energy at the two ends with ideal spectral projections including the reference and the hidden energy. Record a noisy coarse version of $x=\beta(E_f-E_i)$. This is the **joint work** protocol. An atom that changes level need not set off an alarm. The initial measurement leaves the Gibbs state unchanged on average. A physical meter must reproduce these probabilities. Blurring the measurements in a way that alters the subsequent interaction is a different instrument.

Define $v_n=\mathbb E\sin^2(t\sqrt n)$ and $v_*=\inf_{n\ge1}v_n$. For uniform t on $[-\pi,\pi]$,
$$
 v_n=\tfrac12-\frac{\sin(2\pi\sqrt n)}{4\pi\sqrt n}
 \ \ge\ v_{\rm low}=\tfrac12-\frac1{4\pi}.
$$
The sequence oscillates. The monotonicity used in [72Y](atomcheck.md) is absent. A finite **range** of strengths works. Any fixed finite **list** fails to give a uniform guarantee over an unbounded ladder.

## Main result

Let $F(x)=1-\operatorname{sech}(x/2)$, a number between zero and one. If $v_*>0$, there is a spectator density operator $\eta$ with
$$
 D^2=\left(\tfrac12\|\rho-\tau_s\otimes\eta\|_1\right)^2
 \le A_s\,\mathbb E F(x),\qquad
 A_s=\frac{2}{g\,v_*(1-q)^2}.
$$
A certified positive lower bound can replace $v_*$. Conversely, if $v_*=0$, no bound on D tending to zero with $\mathbb E F$ holds uniformly over the specified Gibbs family. This converse concerns the ideal statistic. A fixed nonzero measurement threshold adds a resolution floor even for good pulses. No mean or variance of work is needed.

### 1. Replace the exponential average by a bounded one

In a common energy basis of the uncoupled pair, let $p_i$ denote its Gibbs probabilities. Write $M_{ji}=\mathbb E|(U_t)_{ji}|^2$. Sign symmetry makes M symmetric. For a transition $i\to j$, $x=\log(p_i/p_j)$. Since $\operatorname{sech}(x/2)=2\sqrt{p_i p_j}/(p_i+p_j)$, summing the two orientations gives
$$
 \mathbb E F(x)=\tfrac12\sum_{ij} M_{ji}(\sqrt{p_i}-\sqrt{p_j})^2
 =\tfrac12\mathbb E\|[U_t,\sqrt\Gamma]\|_2^2 .
$$
The norm here is Hilbert–Schmidt. This is the [known half-exponential work relation](onealarm-protocol.md) paired under reversal. The summands are nonnegative and the sum is finite. The identity does not use an estimate of a far negative tail.

### 2. Pair the two sides of each matrix diagonal

Set $A=\sqrt\rho$, $h_m=\sin(t\sqrt m)$ and $S_t|m\rangle=h_m|m-1\rangle$, zero at the ground. Keeping the two off-diagonal atom blocks gives
$$
 \mathbb E F(x)\ge g\,\mathbb E\|S_t A-q A S_t\|_2^2.
$$
For $m\ge1,n\ge0$ write $r_{mn}^2=\mathbb E\|h_m A_{mn}-q h_n A_{m-1,n-1}\|_2^2$ using spectator blocks with negative indices set to zero. They occur at distinct positions $(m-1,n)$. On the diagonal $r_{nn}^2=v_n\|A_{nn}-q A_{n-1,n-1}\|_2^2$. At the edge $r_{m0}^2=v_m\|A_{m0}\|_2^2$.

For $m>n\ge1$ put $u=\|A_{mn}\|_2,\ z=\|A_{m-1,n-1}\|_2$. Hermiticity pairs this comparison with its transpose. Expanding both squares and using $2|\mathbb E h_m h_n|\le v_m+v_n$ gives
$$
 r_{mn}^2+r_{nm}^2
 \ge(v_m+v_n)(u^2+q^2z^2)-4q|\mathbb E h_m h_n|u z
 \ge 2v_*(u-qz)^2.
$$
This restores the missing control even if neighboring levels have very different flip rates. For a finite truncated ladder the displayed terms with both indices at most the top level still occur. Additional boundary terms can be dropped.

On each strictly lower diagonal start with $u_0=\|A_{m0}\|_2$ and take the successive differences $u_j-q u_{j-1}$ of block norms along it. The inverse recurrence is convolution with $1,q,q^2,\ldots$, of norm at most $1/(1-q)$ on square-summable sequences. On the main diagonal use differences of the blocks themselves relative to $q^n A_{00}$. Reflecting the lower half and allowing a factor two also on the first edge gives
$$
 \left\| A-\sum_n q^n|n\rangle\langle n|\otimes A_{00}\right\|_2^2
 \le\frac{2\,\mathbb E\|S_t A-q A S_t\|_2^2}{v_*(1-q)^2}.
$$
The orthogonal projection onto $\sqrt{\tau_s}\otimes B$ only improves this approximation. Normalizing the projection and tracing out the purification gives D at most the square root of the squared projection error, as [proved in 72Y](atomcheck.md). This proves the forward bound. At exact zero, the Gibbs logarithm fixes the physical energy step of the oscillator. At small nonzero error the conclusion is about the **state**.

### 3. Show the criterion is necessary

If $v_m=0$ at a finite edge, change the physical energy of the entire upper part by a constant. Only exchanges across that edge could reveal the defect. They have probability zero, yet the Gibbs distribution differs from the target.

Otherwise take $M\to\infty$ along a sequence with $v_M\to0$. For every fixed integer j, $v_{M+j}\to0$ because $|\sqrt{M+j}-\sqrt M|\to0$ and the sine difference is bounded and tends to zero at each t. Dominated convergence suffices. Put dimensionless energy $s|n-M|$ on the oscillator. Its Gibbs probability concentrates within a fixed-width neighborhood of M to any specified accuracy, uniformly in M. The chance of any exchange tends to zero, so the bounded statistic tends to zero. The population above $M/2$ tends to one while the target probability there tends to zero. Thus the trace distance tends to one. No spectator is required.

[72Y's simultaneous approximation](atomcheck.md) gives $v_*=0$ for a finite menu. Even a countably supported area law fails because one may approximate a finite set carrying all but an arbitrarily small probability. By contrast a known independent uniform component of weight b in an otherwise arbitrary symmetric law gives $v_*\ge b\,v_{\rm low}$. The [area table](onealarm-areas.csv) includes a 20% mixture. These arguments concern an unbounded ladder. A verified cutoff allows one to inspect finitely many $v_n$ directly.

## From a warning light to a confidence limit

Let the measured value be $\hat x$. Flag $|\hat x|>.02$. Suppose $|\hat x-x|\le .005$ except with probability at most $b=.00002$, including hidden misses. Then
$$
 \mathbb E F(x)\le p_{\rm alarm}+b+F(.025).
$$
Indeed, every non-alarm outside the exceptions has $|x|\le.025$. A known missed launch can conservatively count as an alarm. False positives weaken a quiet-result bound. Neither time filtering nor conditioning on a successful exchange is allowed.

For N independent, identically distributed trials with no alarms the one-sided upper probability at confidence $1-\alpha$ is $1-\alpha^{1/N}$ by the exact probability of zero. For nonzero counts the [precision table](onealarm-precision.csv) uses one-sided binomial inversion. At $s=1$, $\alpha=.001$, $N=100{,}000$ and the uniform pulse lower bound, $A_s=42.0311$ rounded up. The zero-count upper probability is .00006908. The bound on D is .08383. At .025 total resolution, 49,409 quiet trials suffice for D at most .1. At 100,000 the maximum tolerated exception probability for this goal is about .00009072. With five alarms the bound rises to .10507. A .05 resolution floor already precludes the goal by this estimate. These are conditional confidence limits with known calibration bounds. Estimating those bounds on other data consumes a separate error budget.

## Attempts to break it

| Test in thermal units | Predicted alarm probability | What it shows |
|---|---:|---|
| Correct spacing | 0 | Ideal exchanges cost no net energy. |
| First step costs .8 extra | .15449 | A detectable mismatch in the primary pair. |
| First step costs .01 extra | 0 | Even 16.98% of trials with a genuine energy change can hide below threshold. The actual state distance here is only .00232. |
| [Hidden switch](onepush.md), $s=\log2$ | .33165 | A joint reading can see a discrepancy missed by the mean reference excitation. |
| Coherent rotation through .19 radians | .03624 | The proof needs no clock stationarity. |

For the first two models use the predeclared midpoint .0772463 on the alarm fraction. Above it reject the correct ladder in that specified comparison. The additive tolerance does not change either ideal classification outside the exceptional set. With independent trials the conservative variance bounds at 100,000 are $3.36\times10^{-8}$ and .000220 for the two wrong decisions. The 5,000 pilot fails the second .001 target. Only the first pair sets the rule. Secondary controls do not select a test.

**A large cost can remain hidden.** Put $\beta E_n=n+L\mathbf1_{n\ge m}$ with $L=e^{2m}$, $s=1$. Only the edge m can produce nonzero work. Let $Z=\sum_n e^{-\beta E_n}$. Its alarm probability is $g v_m e^{-m}(1+e^{-L})/Z$. Its mean dimensionless work is $g v_m e^{-m}L(1-e^{-L})/Z$. The first goes to zero, the second diverges. At $m=20$ the [rare-event table](onealarm-rare.csv) gives $4.73\times10^{-10}$ and $1.11\times10^8$. A thermal state can be very close in trace distance while an energy observable has a very different mean.

## Reproduction and decision

Run `python3 -B LocalExchange/onealarm.py` in the [recorded environment](README.md#replay). The [program](onealarm.py) integrates the two-time transition matrix by Gauss–Legendre quadrature at orders 8, 16, 32 and 64. Independently it diagonalizes the generator and averages the commutator by its sinc factors. A direct matrix exponential checks the rotation blocks. Dimensions 8, 16 and 32 pass the $10^{-8}$ identity and $10^{-9}$ state inequality tolerances at the highest order. [Independent launches](onealarm-trials.csv), seed 72026, use a fresh continuous-law draw as approximated by the numerical generator and bounded uniform meter errors. The sampling check passes at five standard errors plus .0001. A pseudorandom simulation cannot establish a physical lower bound at arbitrarily high occupation.

The shortest ordinary prediction uses Gibbs weights and the two-state exchange probabilities. The additional result runs that reasoning backwards to control an entire state from a coarse record. It removes a work-variance premise and an unbounded pulse range. It still needs a calibrated reference gap, the exchange matrix, isolation including actuator accounting, full equilibrium and a joint energy instrument. A bare classical wave specifies none of the binary readout probabilities. There is no new disagreement with quantum mechanics. The next question is how much of the exchange matrix itself must be assumed.
