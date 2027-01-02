# 88S · What the distant choice cannot reveal

[Index](README.md) · [Prior work and test design](masksteer-protocol.md) · [Program](masksteer.py) · [Data](masksteer-data.csv) · [Resolution](masksteer-resolution.csv) · [Trajectory checks](masksteer-trials.csv) · [Replay](README.md#replay)

**A receiver that uses a hidden number should not be able to send a message to itself about a distant choice of measurement.** Suppose it asks a yes-or-no question about seven of ten paths. Rotate that group through all ten positions. Any definite path is included seven times. A uniform wave puts 70% of its squared amplitude in every group. If the receiver works by comparing that gain with a threshold, the threshold must fall below .7 exactly 70% of the time, even when we sort the data by a pre-existing local record.

This conditional argument needs neither the numerical threshold nor probabilities for the distant labels. It needs a definite path response, a comparison using the same threshold law across groups and a rule for how distant preparations act locally. It can fail if any of those premises changes.

![An early or late tag reveals information between grid points despite perfect agreement at every grid point](masksteer.png)

## Physical assumptions

Use a pair with the usual equal-amplitude ray $d^{-1/2}\sum_{j=0}^{d-1}|j,j\rangle$. Alice chooses between a path measurement and the discrete Fourier basis. Grant the normalized rays obtained at Bob by contraction. A path label $J$ gives a definite path at Bob. Each Fourier label gives equal squared modulus $1/d$ on every path. The rule transferring a conditional ray to a local detector is an assumption. No distribution of Alice's outcomes is specified. All outcomes in this ideal proof have a label.

Bob has a local side record $D$, fixed before choosing his group, such as a previous detection, time bin or complete earlier history. Bob chooses $k$ consecutive paths cyclically with starting position $s$. Call the group $S_s$. For the path setting the answer is membership of $J$ in the group. For the Fourier setting it is $Y=1\{U<k/d\}$ with $0\le U<1$. For each remote setting the joint law of the underlying label, relevant threshold and side record is independent of Bob's group choice. Statistical equivalence of these laws across the local settings suffices. They can differ between remote settings. We have not assumed a uniform threshold or independence from the tag.

Require no signalling from Alice to Bob for the **whole** local record $(Y,D)$ at each Bob setting. A difference in silence, delay or failure rate counts as a difference. In ordinary quantum mechanics tracing over Alice gives $I/d$ for either basis. With a separate independent local memory the usual group probability is $k/d$. With a general receiver, equality across Alice's choices still follows, while deterministic group membership requires calibration.

## The counting argument

For each side event $D\in A$, let $\mu(A)$ be its common probability. For each starting position, no signalling requires
$$
 \Pr_F(U<k/d,D\in A)=\sum_{j\in S_s}\Pr_Z(J=j,D\in A).
$$
Average these equations over $s$. Each possible label occurs $k$ times, regardless of its probability or correlation with the tag. Therefore
$$
 \Pr_F(U<k/d,D\in A)=(k/d)\mu(A).
$$
This is a sum of equalities, needing no postulate of fair physical coins to prove it. An experiment can interleave positions privately. The averaged equality is necessary. For example biased path weights can still violate a particular mask equality. Singleton masks force equal path weights conditional on the tag as well.

If one joint law of $(U,D)$ applies across dimensions with dense tested fractions, monotonicity and approximation from below extend the identity to all cuts. Half intervals determine the measure, so the threshold is uniform and independent of the whole accessible record. With only a single dimension the conclusion applies at its cuts. With a separate model per dimension the limiting inference is unjustified. Transfer to an isolated binary detector needs an independent reason for reusing the same law.

For a second observed label $D=1\{V<q\}$ the [88R reuse rule](tworecords.md) makes the left side for $D=1$ exceed the right side by $r[\min(p,q)-pq]$, $p=k/d$. The two individual rates can look perfect. For $p=q=.7,r=.1$ the difference in the unconditional probability of opposite labels is .042. This would permit signalling if applied literally to remote preparations. **Reject that extension.** A controller separately supplied with the remote label and setting has an ordinary communication channel.

## How much can hide between tested cuts?

For a finite tag alphabet write $G_D(t)=\Pr_F(U<t\mid D)$. At cut $p=k/d$, the total variation distance of the Fourier pair $(Y,D)$ from the averaged path pair is
$$
 \delta_k=\mathbb E|G_D(k/d)-k/d|.
$$
The two responses for $Y=0,1$ have opposite signed errors, which cancels the usual half in total variation. If the tag itself has matching marginals, any calibrated upper bound on this full discrepancy constrains the expression. Calibration or mask imperfections add their own total variation allowances.

The average integral of the CDF error obeys
$$
 \mathbb E\int_0^1 |G_D(t)-t|\,dt\ \le\ \frac{1}{2d}+\frac{1}{d}\sum_{k=1}^{d-1}\delta_k .
$$
For each value of the tag, spread the mass of each cell uniformly over that cell. Moving any starting point to a uniform point in its cell costs at most half the cell width on average. Equivalently, the integral of the absolute difference between two coupled step indicators equals their separation. The resulting CDF is the linear interpolant at the tested endpoints, whose integrated error is at most the trapezoidal sum of endpoint errors. Average over tags. Atoms of mass $1/d$ at the left edges attain the resolution term with all grid errors zero.

**A counterexample even with an exactly uniform marginal.** Let $D$ report whether $U$ lies in the early or late half of its cell. All node checks pass. At each midpoint the conditional probability shifts by $1/(2d)$ and the integrated conditional error is $1/(4d)$. Exact independence of the continuous threshold does not follow. Also, if the apparatus changes the threshold distribution with the mask, it can simply assign enough mass below $k/d$ to equal any fixed path distribution's mass on that mask. Checking the dependence on physical path labels is essential.

## Checks and what an experiment could report

Run **python3 -B LocalExchange/masksteer.py**, seed 88302. Independent complex contractions, cyclic mask averages with arbitrary correlated path and tag weights, and linear programs on the joint bin masses gave errors below $10^{-11}$ in the tested cases. [Resolution checks](masksteer-resolution.csv) include an irrational cut. The [paired Monte Carlo](masksteer-trials.csv) couples the random numbers for variance reduction, with 500,000 samples per case. At ten paths the .042 difference was .042984 with paired standard error .000915. The deliberately biased path weights check the averaged identity only. They are not claimed to satisfy no signalling for each mask.

The two-path implementation is simpler. Set $p=q=.5$, and use a local companion source for the earlier label. Randomize Alice's choice independently after heralding. Compare **Bob's own two records** across Alice's settings after the records have been sealed. No selection on Alice's outcomes. At $r=.1$ the extension gives .05 difference in ideal disagreement and .02591 in opposite isolated clicks under the [88R detection assumptions](tworecords.md). Using the same forced all-gate score and 200,000 trials gives a .00608 statistical allowance. Require a certified systematic allowance and reject equality only if the absolute contrast exceeds both allowances added together. Check isolation, basis timing, loss, record delays, pair purity and Alice's unlabelled fraction. If a fraction $u$ of either preparation lacks the prescribed conditional ray, allow up to $u$ in that arm's predicted event probability. A remote test is unnecessary to see the mathematical conflict. Any apparent signal demands a search for setting leakage and a failure of the apparatus assumptions first.

The averaging trick helps locate the failed premise. The supplied Hilbert-space geometry and conditional rays still carry explanatory weight. Can one fixed small geometry suffice to control the continuum of angles?
