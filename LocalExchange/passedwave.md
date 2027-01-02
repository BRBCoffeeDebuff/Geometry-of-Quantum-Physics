# 88Y · How much can the returned wave tell a second reader?

[Index](README.md) · [Prior work and test design](passedwave-protocol.md) · [Program](passedwave.py) · [Data](passedwave-data.csv) · [Cases](passedwave-trials.csv) · [Broken controls](passedwave-broken.csv) · [Replay](README.md#replay)

**If a second reader can always tell which amount the first reader saw, the wave between them must carry the answer.** Suppose there are two amounts, occurring 70% and 30% of the time. Two independent launches disagree 42% of the time. On those pairs the outgoing signals must be perfectly distinguishable if the second reader is perfect. Their average squared overlap can be at most 58%.

![Limits for two reported sizes and examples of two ways to fool the experiment](passedwave.png)

At the other extreme, identical pure outgoing signals carry no answer. If a second reader always agrees exactly anyway, every first reading was the same. This gives a way to **infer constancy**. The value can still be anything, including zero. The tests in [88X](smoothsplit.md) by themselves cannot do this. Attach an independent positive random amount to an exclusive launch, pass it whole to one of two absorbers and keep the other silent. Every phase comparison of the sum can hold.

## A real change in the experiment

Two ordinary absorbers cannot both consume the same pulse in full. Use a nondestructive first reading or return the wave after a reversible transfer. A physical return costs energy and must preserve the quantity being tested. For example, compare an intermediate estimate of action with the amount finally absorbed, both expressed in energy divided by a calibrated angular frequency for a single narrow tone. Independently check the initial energy, return efficiency and work supplied to the readout. The theorem is about these reports. Without the calibration, the first meter could always print the same number.

Let $X$ be the first real report with distribution $\mu$. A blank can be assigned zero. Keep a separate failure flag for an unreadable first report, assigning a fixed placeholder to $X$ and counting failure as an error in the repeat test. Conditional on $X=x$, the full outgoing signal is in state $\rho_x$. The second reader obtains $Y$ via a fixed measurement of **only** that signal. There is no shared information, reference correlated with the report, extra timing line or retained partner at the second reader. All such resources must be included in the compared signal if they are available. The choice of a comparison or repeat is independent of the first device.

Write $\rho=\int \rho_x\,d\mu(x)$. A two-copy comparison on independent launches measures $P=\mathrm{Tr}(\rho^2)$, the expectation of the operator that interchanges the two signals. In a verified one-photon sector per input, ideal balanced two-photon interference gives coincidence probability $(1-P)/2$. This requires matched modes, independent identical sources and an appropriate readout. Ordinary visibility with lost launches or multiphoton inputs is insufficient. General joint states require a calibrated swap measurement on the whole relevant space.

## Result at finite resolution

Fix $r\ge0$ in report units. Let $\delta$ be the probability of a failed repeat, including a missing answer or $|X-Y|>r$. Let $X'$ be an independent first report. Then
$$
 D=\Pr(|X-X'|>2r)\ \le\ 1-P+2\delta-\delta^2 .
$$
This includes real reports with atoms or continuous parts, arbitrary signal dimension on a separable Hilbert space, mixed states and overlapping acceptance regions. In particular some interval of radius $2r$ carries at least $P-2\delta+\delta^2$ of the first readings, by averaging over the center $X'$. At $P=1$ and $\delta=r=0$ there is a single value almost surely. This algebra also applies if the tolerance is enlarged for independently bounded measurement errors. Exactly $2r$ separation does not qualify. A midpoint can correctly report both.

For exact discrete decoding, [Montanaro's Theorem 1](passedwave-protocol.md) gives the same bound without the subtraction of $\delta^2$ via squared fidelity. The correction cannot be improved as a function of $\delta$ alone in this additive form. Take a constant pure signal and always answer one. Put probability $1-\delta$ on one and the rest on a diffuse law away from one. At zero tolerance, $D=2\delta-\delta^2$. At finite tolerance, spread the remaining probability over $m$ other points spaced more than $2r$ apart and farther than $2r$ from one. The shortfall is $\delta^2/m$. No joint sharpness claim for arbitrary fixed $P<1$ is needed.

## Proof by reading the same table two ways

First take countably many second answers $y$. Let $k_y(x)=\Pr(Y=y\mid X=x)$, including failure symbols, and set $z_y(x)=\sqrt{k_y(x)}$. Define the nonnegative kernel
$$
 H(x,x')=\sum_y z_y(x)z_y(x').
$$
For the actual pair of conditional signals,
$$
 \mathrm{Tr}(\rho_x\rho_{x'})\ \le\ H(x,x')^2 .
$$
Indeed, if $E_y$ are the measurement effects, insert $\sum E_y=I$ between the two positive square roots. The Hilbert–Schmidt norm of $\sqrt{\rho_x}\sqrt{\rho_{x'}}$ is bounded by the sum of trace norms of the terms. Factoring each $E_y$ into two square roots and using Cauchy–Schwarz bounds each by $z_y(x)z_y(x')$. The same proof with the trace norm on the left works for squared fidelity.

**Exact finite-table ceiling.** For joint frequencies interpreted as population probabilities $J_{iy}$, take the entrywise square root $R_{iy}=\sqrt{J_{iy}}$. Then $P\le\|RR^T\|_F^2$. Equality is possible for every table in the unrestricted channel model. On label $i$ send the unit vector with components $\sqrt{k_y(i)}$, then measure in that basis. Omit rows of zero probability. This uses the familiar positive-amplitude encoding. The full table can give a much stronger bound. With symmetric .02 errors on two sizes drawn 70/30 it yields .612928 versus .6196 from the scalar test. No guarantee is made that these signals also conserve a specified physical energy.

**Allow incompatible answers only where necessary.** Use the product measure $\mu\otimes\mu$ for all norms below. Let $B$ mean that the two first reports are farther than $2r$ apart. The contribution to $P$ from outside $B$ is at most $1-D$. On $B$, use the triangle inequality in the space of square integrable functions,
$$
 \|1_B H\|_2\ \le\ \sum_y \|1_B(z_y\otimes z_y)\|_2 .
$$
For an answer of marginal probability $p_y$ let $s_y$ be the fraction of its probability coming from $|x-y|\le r$, with $s_y=0$ for a missing answer. Ignore zero-mass answers. Under two independent draws from that conditional distribution, both reports lie inside this interval with probability $s_y^2$. They cannot then be in $B$. Each norm on the right is therefore at most $p_y\sqrt{1-s_y^2}$. Jensen's inequality gives a sum at most $\sqrt{1-(1-\delta)^2}$, since $\sum p_y s_y\ge1-\delta$. Squaring and adding the compatible contribution proves the result. The countable series converges in norm by comparison with $\sum p_y=1$.

For a continuous answer round it to a lattice with error at most $h>0$ and increase the tolerance to $r+h$. Repeat failures cannot increase. The events with separation greater than $2r+2h$ increase to the stated event as $h$ decreases to zero. This avoids assuming conditional densities for a noiseless continuous readout.

## How to try to falsify it

Randomly interleave independent pairs sent to the comparison and individual pulses sent to the repeat reader. Use disjoint pairs of first reports to estimate $D$. Log blanks, misses, dark records and timestamps. Establish the repeat radius before the run. Calibrate mode coverage by injecting mismatched waves, randomizing pairings, blocking auxiliary paths, changing electronic delays and checking the swap contrast on equal and orthogonal references. A source correlated across copies can force perfect interference on the chosen pairs with single-copy purity .58. A hidden cable can make $Y=X$ even with identical optical signals. Both controls in the plot violate a required premise.

For one predeclared radius take 50,000 independent trials for each of $D$, repeat failure and a binary antisymmetric outcome $a=(1-P)/2$. Use $h=\sqrt{\log(60)/100000}=.00640$ for three one-sided intervals with total error at most .05. Including independent worst-case calibration bounds, reject the complete signal and independence model if
$$
 D_{\rm low}>2a_{\rm high}+2\delta_{\rm high}-\delta_{\rm high}^2,
$$
clipping probabilities to $[0,1]$. For $D=.42$, $P=.99$ and $\delta=.02$ the nominal excess is .3704. A null at finite resolution leaves small amount changes possible. Screening additional radii requires new error allocation. A large discrepancy challenges the apparatus model before it challenges quantum theory.

Run **python3 -B LocalExchange/passedwave.py**. Seed 88308. Direct two-copy permutation matrices, mixed and pure signal generation, general positive measurements and the table construction were compared on 600 held-out cases. All checks passed $10^{-9}$. The near-saturator at .10 error produced .1899 against .1900. The plotted errors are population values. No physical trials were run.

**Decision.** The phase argument alone leaves the amount arbitrary. Exact repeatability together with pure independent outgoing signals forces one report. This explanation borrows the quantum measurement model and an independent return experiment. A classical message that is truly constant and the sole input to a second reader gives the same zero-error conclusion. Neither result sets an action scale.
