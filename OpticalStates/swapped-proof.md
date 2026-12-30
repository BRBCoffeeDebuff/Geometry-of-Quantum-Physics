# A comparison of two empty detectors

[Explanation](swapped.md) · [Protocol and prior equations](swapped-protocol.md) · [Numerics](swapped-check.md)

## The cost of transferring the blank

Let $B,L,R,C$ be the unconditional probabilities of neither, left (including doubles), right (including doubles) and both. For any two settings,
$$
 C=B+L+R-1,\qquad \Delta C=\Delta B+\Delta(L+R).
$$
If $L=cx,\ R=c(1-x)$ for optical power fraction $x$, the changes in blank and double are identical. At $x=1$, $C=0$. More generally if the smaller marginal at the reference is at most $\ell$, $|\Delta B|\le b$ and $|\Delta(L+R)|\le r$, then $C_{\rm test}\le\ell+b+r$. This identity requires no path expansion. Estimating $B$ from the very same target records supplies no independent test of the transfer assumption. Assuming an invariant blank just for these two settings with fixed marginal sum is equivalent to the desired invariant coincidence.

A separate calibration of a response to total input in any output basis could independently motivate the premise. Even an invariant blank at every angle does not force the [45I](brightcover-proof.md) polynomial law under shutters, which also change the total. The two-photon example below violates that stronger law. Conversely independent coins with the ideal one-photon marginals give $B=1-c+c^2x(1-x)$, even though every marginal is correct.

## Conventional model with imperfections

Hold the incident two-mode state fixed. Change only a passive unitary on those modes before the two counters. Suppose the loss probabilities per photon are $a-h$ and $a+h$ with $0\le h\le a$ and $b=a+h\le1$. No optical mode dependence, saturation between launches, leakage to other paths, or detector correlations. First suppress dark flags. Independent detector dark flags of probabilities $d_1,d_2$ multiply every blank and difference by $(1-d_1)(1-d_2)$ if stable. The notation $b$ here is the larger loss.

The [usual threshold model](swapped-protocol.md) gives an unswapped no-click operator diagonal in occupations. At total number $n$ and $k$ photons on side one the eigenvalue is
$$
 w_k=(a-h)^k(a+h)^{n-k}.
$$
A fair independent physical swap gives $s_k=(w_k+w_{n-k})/2$. A passive rotation preserves each total-number sector. Thus the change of its expectation is bounded by the range of the eigenvalues within that sector. Coherences across sectors do not contribute. Any input is bounded by the supremum of these ranges without a photon-number cutoff. For equal losses the range vanishes, recovering known blank invariance.

The unswapped range is $(a+h)^n-(a-h)^n\le2hn b^{n-1}$ for $n\ge1$. The swapped range is $s_0-s_{\lfloor n/2\rfloor}$ since the sum of a geometric progression and its reversal increases away from the middle (extend by continuity at zero loss). Here is a convenient uniform bound. View $s_k$ as an even function of $h$. All start at $a^n$ with zero slope. Each of $n(n-1)$ ordered terms in its second derivative has absolute value at most $b^{n-2}$ throughout $[0,h]$. Taylor's inequality applied to **both** endpoints of the range gives
$$
 \max s_k-\min s_k \le n(n-1)b^{n-2}h^2,\quad n\ge2.
$$
The swapped ranges for zero and one vanish. If $b\le1/3$, the coefficient on the right never exceeds 2 by the ratio $(n+1)b/(n-1)$. Also $nb^{n-1}\le1$. Thus the unswapped and swapped sharp bounds are respectively **$2h$ and $2h^2$**. Steer one photon between sides for the first. For the second use one indistinguishable photon in each input. Initially $s_1=a^2-h^2$. A balanced splitter converts their creation-operator product to half the difference of the squares, giving only $(2,0)$ or $(0,2)$, hence $s_0=a^2+h^2$. This is ordinary two-photon bunching. The range bound need not be attained by passive rotation for each larger $n$.

## A single populated input

At fraction $x$, each photon in that input has effective loss $a\pm h(2x-1)$ depending on assignment. For $n$ photons in that mode average the two $n$th powers. By the even binomial expansion the largest difference is from $x=1$ to $x=1/2$. It equals
$$
 \tfrac12[(a+h)^n+(a-h)^n]-a^n
 \le \tfrac12 n(n-1)b^{n-2} h^2
$$
for $n\ge2$ by the same second derivative argument. Thus the sharp bound is $h^2$ for $b\le1/3$, attained at $n=2$. Arbitrary number mixtures and superpositions in that input obey the bound. For larger losses the plotted high-number counterexample already occurs in a single populated input. A factor of two improvement here rests on a physical source assumption.

For matched counters at efficiency $\eta$, the single-mode $n=2$ case has $L=1-(1-\eta x)^2$, $R=1-(1-\eta(1-x))^2$ and $B=(1-\eta)^2$. Thus $C=2\eta^2x(1-x)$ before dark flags. Using invariant blanks without checking the sum of the marginal probabilities would have given the wrong answer.
