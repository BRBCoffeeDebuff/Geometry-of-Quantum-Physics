# 88O · The price of programming a phase with source copies

[Index](README.md) · [Prior work and test design](phasecopies-protocol.md) · [Program](phasecopies.py) · [Data](phasecopies-data.csv) · [Direct checks](phasecopies-trials.csv) · [Reuse](phasecopies-reuse.csv) · [Replay](README.md#replay)

**A wave with unknown amplitudes and a dial showing its exact power fraction are different resources.** To turn a separate probe through an angle proportional to that fraction, a simple strategy is to measure fresh copies and rotate the probe by the measured average. A joint quantum processor cannot improve its leading worst-case error, under the input assumptions below. Requiring a clean return of the original waves makes the task harder.

For a phase scale of 2 and 16 balanced source copies, the explicit coherent device changes the probe by .01539 in trace distance. One returned source copy changes by only .00098 on the same test. The distance of the whole state from the ideal product is .12452. A small change on every separate check can hide a much larger change in the correlations.

![Copy count times probe error converges to a constant while the joint return error falls more slowly](phasecopies.png)

The [literature screen](phasecopies-protocol.md) credits the prior no-programming result and sample complexity orders. Here we calculate a restricted leading coefficient and the cost of demanding the original pure program back. All predictions use ordinary quantum mechanics.

## What is supplied?

The processor gets $n$ copies of $\sqrt{1-p}|0\rangle+e^{i\phi}\sqrt p|1\rangle$. Both the gain $p$ and the common phase $\phi$ are unknown. It must apply $U_p=\mathrm{diag}(1,e^{iap})$ to an arbitrary qubit, including one with a reference. The only other resources are parameter-independent channels and ancillas. Count all outputs, so the effective operation is trace preserving. Use worst-case trace distance $D(\rho,\sigma)=\|\rho-\sigma\|_1/2$ over all inputs, references, $p$ and $\phi$. For the probe alone this gives half the diamond distance. Let $E_n(a)$ be the smallest worst error with the program discarded.

For fixed $a$,
$$
 \lim_{n\to\infty}n E_n(a)=a^2/16.
$$
For the [difference phase](twodrifts.md) with $n$ independent copies of **each** unknown program and independent unknown phases, the limit of $n$ times the error is $a^2/8$. A known share needs no extra copies. For a single unknown program with a clean joint return the optimal error instead has order $n^{-1/2}$ at fixed $a\ne0$. Zero scale is the identity in every case.

## Exact finite reduction

Average the program over a common phase rotation. This cannot increase the worst error by convexity and independence of the target from $\phi$. The result is a mixture of orthogonal symmetric states with $k$ marked positions, with weights $B_{nk}(p)=\binom nk p^k(1-p)^{n-k}$. Within each sector the state is fixed. Independent projective measurements and keeping the count therefore suffice for the reduced probe task.

For each count the processor induces some channel. On the equal superposition let $c_k$ be twice its output matrix element in row 1, column 0 with zero-based indices. Positivity implies $|c_k|\le1$. The output trace distance from the target is at least half the absolute coherence error. Conversely, any such $c_k$ can be implemented by random phases of mean $c_k$, leaving probe populations fixed. For a pure probe with reference $|0\rangle u+|1\rangle v$, with multiplier difference $\Delta$, the off-diagonal block is $\Delta|v\rangle\langle u|$ and the distance is $|\Delta|\|u\|\|v\|\le|\Delta|/2$. Mixed inputs follow by convexity. Thus
$$
 E_n(a)=\frac12\min_{|c_k|\le1}\ \max_{0\le p\le1}
 \left|\sum_{k=0}^n B_{nk}(p)c_k-e^{iap}\right|.
$$
The same reduction holds independently in both program registers. Combining their counts permits every coefficient in the bidimensional unit disks. This reduction relies on allowing the common phase to vary. It need not describe a promised phase or access to the inverse preparation.

## A speed limit on a nearly perfect phase

Take $Z(p)=\mathbb E_p c_K$ for a binomial count $K$. Its derivative is the covariance of $c_K$ with the real likelihood score $(K-np)/[p(1-p)]$. Cauchy–Schwarz gives
$$
 |Z'(p)|^2\le\frac{n}{p(1-p)}(1-|Z(p)|^2).
$$
A mean that stays close to the rim of the disk has little variation left to drive its angle. If its uniform error is $e\le1$ in multiplier units, $|Z|\ge1-e$. Comparing $p=1/2\pm h$ and integrating this speed bound gives
$$
 |\sin(ah)|\le e+h\sqrt{\frac{n(2e-e^2)}{1/4-h^2}},\qquad 0<h<1/2.
$$
This is a finite lower bound. The zero multiplier always achieves $e=1$.

For the upper bound choose $c_k=\exp(iak/n)$. The multiplier is
$$
 Z(p)=(1-p+p e^{ia/n})^n
 =e^{iap}\left(1-\frac{a^2p(1-p)}{2n}+O_a(n^{-2})\right).
$$
The Taylor expansion of the logarithm has a uniform remainder because its argument is within $|a|/n$ of one for large $n$. Therefore the optimal $e$ is $O(1/n)$. Set $h=.24n^{-1/3}$, divide the lower bound by $h$, and take a subsequence attaining the lower limit. We get $|a|\le\sqrt{8\liminf ne}$. The upper bound attains $a^2/8$ for $ne$ in the limit. Halving gives the stated channel coefficient.

With two unknowns, the product $Z(p)\overline{Z(x)}$ gives the upper bound by adding the two leading variances. On the line $x=1-p$, complement the second count. Both sets then sample the same probability and, given their sum, the split of the counts is parameter independent. The target is $e^{-ia}e^{2iap}$, so the previous lower bound with $2n$ and $2a$ matches. A numerical label for both inputs would instead allow exact programming.

## Cost of a clean return

Demand that the output include the whole original program in product with the ideal rotated probe and its reference. A coherent implementation acts on a marked source bit by putting opposite phases $-a/(2n),+a/(2n)$ on the probe basis. All $n$ such interactions give the same reduced multiplier as count and rotate. After removing the ideal symmetric probe rotation, the norm of the difference of pure vectors is at most
$$
 \frac{|a|}2\sqrt{\mathbb E_p(K/n-p)^2}\le\frac{|a|}{4\sqrt n}
$$
by $|e^{iz}-1|\le|z|$ for real $z$. This bounds the joint trace distance including a reference.

For a lower bound take two gains $1/2\pm d$, equal program phases and two equal-power probe states with initial relative angles separated by $\pi/2$ in the direction enlarged by the gate. Put $w=(1-4d^2)^n$. The squared overlap of the two input products is $w/2$. The ideal outputs have squared overlap $w(1-\sin(2|a|d))/2$. A physical channel cannot increase trace distance. By the triangle inequality the worst joint error is at least
$$
 \frac{\sqrt{1-w(1-\sin(2|a|d))/2}-\sqrt{1-w/2}}{2}.
$$
For $d=1/(4\sqrt n)$ this is of order $|a|/\sqrt n$ since $w\to e^{-1/4}$. No exact leading coefficient for joint recovery is claimed.

At balance on an equal-power probe the construction gives a single-copy change $\sin^2(a/(4n))$, joint distance $\sqrt{1-\cos^{2n}(a/(4n))}$, and probe error $(1-\cos^n(a/(2n)))/2$. These are different observables. Reusing the same program for $r$ applications to the same probe replaces $a$ by $ra$. Fresh programs instead multiply the individual coherence factors. In the first procedure the phase errors are correlated.

## Checks and a laboratory comparison

Run **python3 -B LocalExchange/phasecopies.py**. The [direct simulation](phasecopies-trials.csv) applies each controlled rotation to a joint vector through six copies, traces out subsystems and compares to independent binomial sums and formulas to $10^{-10}$. Phases 0 and 1.31 give the same errors. Pure endpoints and zero scale work exactly up to floating point. At $a=2$ and $2^{20}$ copies the lower and grid upper scaled values for $nE_n$ are .249942 and .24999994. The grid is diagnostic. The uniform upper bound follows from the expansion. The two-register grid scans the stated line only.

For a [reuse test](phasecopies-reuse.csv) at $n=16$, $a=2$, $p=.5$, use the same probe for four applications and undo its ideal total phase before the final mixer. Compare 16 source copies reused coherently against 64 copies supplied in four fresh groups. The predicted dark-port probabilities are .19834 and .05879. At matched .72 efficiency this is .14280 versus .04233 per scheduled gate, the other single clicks take the rest of .72, empty gates .28 and coincidences zero for ideal single photons. For 3,000 independent blocks per design reject equality for a reuse excess above .03161 plus bounded systematic error, one-sided .05. Verify source preparation independently, calibrate conditional phase, match losses, check for source drift, accidentals and detector recovery, and count all failures. An ordinary qubit simulator can test these conditional rotations. The interaction is a substantial resource in optics.

This result exposes the cost of replacing the source by an exact classical register. A direct measurement of the supplied qubit already gives the correct first probability $p$ in the assumed framework. The next comparison asks whether exact calibration still leaves any room to track the hidden winner.
