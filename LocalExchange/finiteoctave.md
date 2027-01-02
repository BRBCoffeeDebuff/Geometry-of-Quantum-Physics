# 69L · How many totals can one frequency hide?

[Index](README.md) · [Prior work and test design](finiteoctave-protocol.md) · [Program](finiteoctave.py) · [Data](finiteoctave-data.csv) · [Checks](finiteoctave-checks.csv) · [Width](finiteoctave-width.csv) · [Tail](finiteoctave-tail.csv) · [Trials](finiteoctave-trials.csv) · [Replay](README.md#replay)

**Two independent low notes can make more distinct totals than a high note can accommodate.** Suppose each low note carries 1 or 3 units of some conserved quantity. The pair can carry 2, 4 or 6. If the high note can carry only two values, one of those totals gives away which alternative was used. That spoils a test of their relative phase. This counting argument needs no calibration of the amount carried per cycle.

For example, let the low readings have probabilities 80% and 20%. The three totals occur with probabilities 64%, 32% and 4%. The best high alternative puts two thirds on 2 and one third on 4. Even a perfect instrument can then read the relative sign correctly only **98.9898%** of the time. A third high level could restore perfect interference. So could an unaccounted phase reference.

![The third total spoils perfect sign discrimination. With more allowed high levels the test can rapidly lose sensitivity](finiteoctave.png)

## What the instrument has to do

Use the [balanced sign test](octavesign.md). Prepare either the sum or the difference of two orthogonal alternatives with equal prior probability. One alternative H carries one excitation at angular frequency $\Omega$. The other L carries $n$ independent excitations at $\Omega/n$. Mix them coherently and guess the sign. Score every missing result as a failure. The sign is the only distinction between input states. The observer has no separate label or charge reference. Branch labels commute with the additive charge. All measurement effects commute with its total. Include any physical charge resource in the alternatives before applying this argument.

Calibrate **the occupied charge range of H** independently. Its probability law $P$ must put at least $1-\tau$ in a union A of D closed intervals of width w. Their locations are arbitrary. Each low has the same law $\mu$ and the joint charge law is a product, so its total has law $Q=\mu^{*n}$. The charge and w have the same units. Frequencies are in radians per unit time. No relation between the laws at different frequencies is prescribed. A bound on the number of distinct indications on the meter would not justify this calibration.

## A finite-resolution conclusion

Let S be unconditional success, $c=\max(0,2S-1)$ and

$$
\delta=\min\{1,(\sqrt{\tau}+\sqrt{1-c^2})^2\}.
$$

If $n\ge D$ and $\delta<2^{-D}$, some **one** interval of width w contains at least $1-\delta^{1/D}$ of the low law. At zero width this is a statement about a point mass. At finite width it says nothing about the number of values inside that interval. A confidence bound on S can replace S if calibration uncertainty is also allowed for.

**Step 1.** Use any dominating measure for P and Q and denote their square-root densities by $u,v$. Let $F=\langle u,v\rangle$. The best possible sign reader has $2S-1\le F$. Indeed, in each charge sector the difference of the two sign densities on the branch directions has off-diagonal entries $uv$ and zero diagonal. Its positive eigenvalue is $uv$. Integrating and using equal priors gives $(1+F)/2$ as the optimum for unrestricted mixing within sectors. Loss or restricted controls can lower this value. This is the ordinary quantum discrimination argument. For mixed inputs with coherent branch preparation the same upper bound follows by giving the observer a purification with a neutral ancilla.

Write $v=Fu+r$, where $\|r\|=\sqrt{1-F^2}$. Restrict to the complement of A and use the triangle inequality. Then

$$
\sqrt{Q(A^c)}\le F\sqrt{\tau}+\sqrt{1-F^2}
\le\sqrt{\tau}+\sqrt{1-c^2}.
$$

If $\tau=0$, equality in the optimum $F\le\sqrt{Q(A)}$ is possible by choosing $P=Q(\cdot\mid A)$ whenever $Q(A)>0$.

**Step 2.** Put $q_w=\sup_t\mu([t,t+w])$ and $a=\min(1/2,1-q_w)$. For finite w the maximum is attained by tightness and upper semicontinuity for closed intervals. We show

$$
Q(A^c)\ \ge\ a^D \qquad(n\ge D).
$$

Take $0<b<a$. Generate one draw by using its quantile function. With probability $2b$ choose $u_0$ uniformly in $(0,b)$ and use a fair coin to select the quantile at $u_0$ or $u_0+1-b$. Otherwise use a uniform quantile in the middle interval $(b,1-b)$. This produces the required law including any atoms. The two coin choices are more than w apart. Otherwise their closed interval would contain probability at least $1-b>q_w$.

Make the draws independently. With probability $(2b)^D$ the first D draws all use coins. Fix everything except these coins. Starting all low, flip them to high one at a time in a fixed order. The $D+1$ totals on this chain are separated by more than w. At least one lies outside A. Its conditional probability is at least $2^{-D}$. Thus the missing probability is at least $b^D$. Let b approach a. The case $a=0$ is immediate. Combining the inequalities proves the conclusion.

**Sharp case.** For $n=D$ take two low values separated by more than w, with probabilities $1-a,a$, where $0<a\le 1/2$. Cover the first D totals. The uncovered all-high configuration has probability $a^D$. The conditional choice of P from Step 1 attains the sign bound for zero tail. This also works with w positive. No claim of optimality for nonzero tail is needed.

**More low notes.** Condition instead on the number M of paired draws, distributed as $\operatorname{Bin}(n,2b)$. Every nested chain of subsets of these M coins encounters A at most D times. Under random flip order each subset at a given size is equally likely. The fractions covered at each size therefore sum to at most D. A uniform random coin assignment weights the sizes by $\operatorname{Bin}(M,1/2)$. The covered probability is at most the sum of the D largest such weights, using all weights if fewer exist. Average the remainder over M and take $b\uparrow a$. This is the bound tested in the [random checks](finiteoctave-checks.csv). For $n=D$ it reduces to $a^D$. The [protocol](finiteoctave-protocol.md) credits the underlying Bernoulli and chain arguments.

## When does this give one action?

For perfect success, zero width and zero tail, the short proof is enough. Perfect discrimination implies $P=Q$ by equality of the unit vectors u and v. If the low support contains two distinct values then the independent sum support contains at least $n+1$ values. D high levels cannot cover them when $n\ge D$. The low value is fixed and the high value equals n times it.

A **stronger hypothesis** is needed for all frequencies. Suppose every positive split is available and preserves the charge distribution exactly,
$\mu_{x+y}=\mu_x*\mu_y$.
One finite-support law at any positive $\Omega$ then suffices. Divide it into $n\ge\max(D,2)$ identical parts to force a fixed total. For any $0<x<\Omega$, independence makes both summands of that fixed total deterministic, since translating two support points by any point of the other support would yield two different totals. Divide larger arguments into equal smaller ones. The resulting fixed function $E(x)$ is additive. If nonnegative, it is monotone and agrees with $\kappa x$ first on rational multiples of $\Omega$ and then everywhere by squeezing. The constant has units of action if the charge is energy. This argument allows zero and leaves the size of $\kappa$ free.

## What breaks it?

* For $n=2,D=3$, [69K](hiddenbill.md) has an exact fluctuating example. A broad interval also hides fine structure. For unequal widths use the largest width. A sharper conclusion at the smallest width fails if one broad interval covers all sums.
* With one shared binary draw X, let every low take X and the high take $nX$. Two high levels suffice for any n. [69J](octaveswap.md) explains why independence needs its own test.
* For unrestricted support take a fixed charge step times a Poisson variable of mean proportional to frequency. Its convolution law is exact and each such distribution has finite Shannon entropy. A pure superposition realizing it even has zero von Neumann entropy. Neither fact counts occupied levels.
* An invariant D-dimensional physical space containing H suffices at zero width. A constraint on the entropy of one state, a count of detector bins or an unqualified appeal to holography does not give that space. The [hidden charge](hiddenbill.md) need not generate physical time.

## Numerical and experimental status

[Direct diagonalization](finiteoctave-data.csv) agrees with the sharp family in 35 cases. Independent convolutions and interval optimization tested 800 random laws, with exhaustive window placement on small controls. [Widening the windows](finiteoctave-width.csv) from 0 to 5 units for a dithered example increased the best two-window coverage from 35.56% to 96%. [Tail sensitivity](finiteoctave-tail.csv) matters even for a perfect sign. A high tail of .001 leaves only a 96.84% low mass guarantee at D=2. Seed 69012, numerical tolerance $10^{-9}$. These are simulated tests of the argument. Subtracting the success from one rounded two small error rates to zero. The errors column uses $a^D/[2(1+\sqrt{1-a^D})]$ to preserve them. A printed success of 1 may still be rounded. The diagonalization checks absolute accuracy only.

For the one [registered experiment](finiteoctave-trials.csv), assume two high points, no tail, two independent lows and no low atom above .8. The miss bound gives sign error at least .01010205 before bias. With absolute bias .0005 toward success the binomial probability of 40 or fewer errors in 10,000 independent trials is at most $6.94\times10^{-11}$. At .001 error plus adverse bias the probability of missing the cut is $2.27\times10^{-8}$. We simulated 50,000 batches per case and checked mean errors within five standard errors. Rare risks use the binomial formula. No other sweep is a confirmatory test. A passing result challenges the dispersed low law **conditional on** the independent support and reference checks. A common hidden source or extra levels would change the inference.

**Decision.** This replaces an octave scale comparison by a count of occupied levels. The exact argument gets shorter. Establishing that count in nature is an additional problem. The calculation uses standard quantum measurements throughout and supplies neither an absolute action scale nor a mechanism for a single detector record.
