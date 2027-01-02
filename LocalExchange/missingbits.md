# 68Q · Two analyzers and one hidden coin

[Index](README.md) · [Prior work and test design](missingbits-protocol.md) · [Program](missingbits.py) · [Data](missingbits-data.csv) · [Flows](missingbits-grid.csv) · [Paths](missingbits-paths.csv) · [Rates](missingbits-rates.csv) · [Trials](missingbits-trials.csv) · [Replay](README.md#replay)

**Two fixed analyzers cannot settle the question, however many times we alternate them.** Start with a known yes from the first one. At each switch write down whether the answer repeats. An ordinary random procedure gives exactly the ideal quantum statistics. Pick a chance of repeating once at the start. Keep using that same coin throughout this run. A change of answer flips the last recorded bit.

This is an equivalence for these particular outcome records. It gives no account of the coin's physical origin, the energy paid for a mark, or an interference experiment in which the histories are brought back together.

![An ideal coin mixture has a ceiling of three eighths for exactly two repeats. Some incomplete records count against that ceiling](missingbits.png)

## A test with missing entries

Measure Q,P,Q,P after a P yes. The four answer bits follow the initial 1. For example, **?0?1** has exactly two repeats whatever the two missing outcomes were. In going from 1 to 0 in two steps, there must be one change and one repeat. The same holds from 0 to 1. Count a trial if **every** filling of its blanks gives exactly two repeats. Give all other trials zero, even if all four answers are absent.

For a repeat probability $x$, the chance of exactly two repeats is $6x^2(1-x)^2\le3/8$. Erasing answers can never make an unbalanced word count. This remains true if the eraser sees all four answers first and knows the hidden angle. Every launched trial has to stay in the denominator. An eraser keeping only the balanced words could give an apparent 100% rate among retained records.

As a broken control, program an external switch to pick two of the four repeat positions uniformly in advance and force that pattern by resetting the output at each stage. It uses memory. Suppose each answer independently reaches the log with probability $r$. Among the six equally likely complete strings, there are six uniquely recorded full patterns, twelve one-erasure cases and four two-erasure cases that force the count, counting multiplicity across true words. Hence the controller's mean score is
$$
 r^4+2r^3(1-r)+\tfrac23 r^2(1-r)^2 .
$$
At $r=.90$ this is .8073, versus .6561 if only complete balanced records score. The complete word event is the same in both designs. Keep **all** attempts in either case.

**Primary proposal.** On 82 independent four-step trials reject the fixed ideal pair if the forced score averages above .59115. Bound absolute unconditional score bias from wrong bits, preparation, instrument drift or incorrect attempt counts by .01 using independent calibrations. Hoeffding gives false rejection and miss against the stated controller below .000941 each. Using only complete records would require 203 trials with the same midpoint design and risk bound. No multiplicity correction is needed for the single chosen test. Power is specific to this controller. A failure can reflect an instrument or readout problem. It is not evidence against quantum mechanics.

## Why a coin suffices

The reduction is [known](missingbits-protocol.md). In finite dimension diagonalize $PQP$ on the initial P space, with eigenvectors $v_j$ and eigenvalues $x_j$. For $0<x_j<1$ put
$$
 w_j=(Qv_j-x_jv_j)/\sqrt{x_j(1-x_j)}.
$$
These vectors are orthonormal in the complement of P by $Q^2=Q$. In the plane $(v_j,w_j)$, P selects $v_j$ and Q selects $\sqrt{x_j}v_j+\sqrt{1-x_j}w_j$. Endpoints zero and one give deterministic changes and repeats. Both projections and their complements preserve these blocks. In a plane, successive projections repeat the previous answer with probability $x_j$ whichever answer that was. All paths from distinct planes are orthogonal. Coherences between planes cannot affect the probability of a given recorded word.

For an input $\rho=P\rho P$ of trace one choose the coin $x_j$ with weight $\langle v_j,\rho v_j\rangle$. For a **particular** answer string $a$ of length $n$ containing $k(a)$ repeats,
$$
 D(a)=\int_0^1 x^{k(a)}(1-x)^{n-k(a)}\,d\mu(x).
$$
There is no binomial coefficient for one word. Direct classical wave projection gives the same power in each path, assuming orthogonal routing with no recombination. An observed click sequence additionally needs a sampling mechanism. Conversely any finitely supported coin mixture is realized by one orthogonal plane per atom, with the indicated initial weights. At a fixed $n$ every probability-law mixture has an equivalent finite one by convexity in the first $n$ moments. A single finite apparatus for **all** lengths requires a finite-support measure. Any finite apparatus has one. This is stronger than just requiring invariance under permutations of repeat positions. The programmed two-repeat ensemble is permutation invariant and violates the mixture bound.

## Exact population criterion when answers can be erased

Let $D_{\rm obs}(y)$ describe probabilities of strings in $\{0,1,?\}^n$, conditioned only on a launch. Denote by $y\preceq a$ agreement with the full answer string at every observed position. Erasure does not alter the past or future physical trajectory. The joint model exists exactly when, for every real score $g$ on observed words,
$$
 \sum_y g(y)D_{\rm obs}(y)\le
 \max_{0\le x\le1}\sum_a x^{k(a)}(1-x)^{n-k(a)}
                  \max_{y\preceq a}g(y).
$$
Necessity follows by allowing the eraser to maximize the score separately for each full string. For sufficiency, consider the compact set obtained by choosing one coin and one deterministic allowed erasure for each complete word. It is a finite union of continuous images of $[0,1]$. Its convex hull is compact in the finite probability simplex. The right side is the maximum of the linear score over that hull. A point outside has a strictly separating score, proving the converse. A randomized eraser depending on the coin can also be averaged conditional on the full word, giving the same observed distribution. This is ordinary finite-dimensional convex separation. A data-dependent search over many scores would need held-out data or a simultaneous test.

This conservative criterion allows whole-record censoring. A causal broken sensor that terminates a path can only be modeled this way when the observations made before termination remain consistent with an ideal continuation. Substituting a new state and reporting later answers requires separate dynamics.

## Checks and decision

The [program](missingbits.py) enumerates 16 full and 81 possibly incomplete records. A separate [linear program](missingbits-grid.csv) routes mass to allowed erasures and confirms the extremal score on successively refined coin grids and at $x=.5$. [Matrix projections](missingbits-paths.csv) check paths up to ten steps, coherent input, changing basis and endpoint modes at $10^{-9}$. Seed 68017 drives 200,000 direct coin sequences with selective erasure and [40,000 simulated experiments per case](missingbits-trials.csv). Grouped scores agree within five standard errors. No apparatus data were used.

**Decision.** Stop lengthening the same pair of analyzers to escape this classical representation. A third setting can test whether a visit to the first subspace preserves a single set of fixed internal angles or can also change which angle the next visit sees.
