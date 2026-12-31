# What a high single-count probability certifies upstream

[Reader](collectone.md) · [Screen](collectone-protocol.md) · [Checks](collectone-check.md)

## Passive collection

Let $C$ be a contraction from the incident one-particle space to the counted output space, and $T=C^\dagger C$. The receiver and ancillary inputs begin in vacuum and there are no drives, active components or conditional selection. Count **all** excitations entering the receiver. The unknown initial state is on bosonic Fock space, with an arbitrary unmeasured reference. For an energy interpretation take all modes at the same frequency. In a finite band, counting quanta need not measure total energy.

On the $n$-particle sector the probability generating operator is
$$
[I-T+sT]^{\otimes n}\big|_{\mathrm{sym}} .
$$
Indeed the single-particle isometry into counted and lost ports pulls the operator with weights $s,1$ back to $I-T+sT$. Take its tensor power before restricting to the symmetric space. Counting total number has no matrix elements between sectors of different initial number. This is the [usual counting formula](collectone-protocol.md).

By the spectral theorem, sample the commuting list of transmission values $t_1,\ldots,t_n$ of $T$ on the factors, using the input spectral law. Only symmetric functions of the list are used. Conditional on the list the count has the distribution of a sum of independent Bernoulli variables with those probabilities. This is a way to evaluate the effects of this measurement. It does not identify trajectories of distinguishable photons. It works with continuous spectra, entanglement, mixtures and unbounded number support by summing the sector probabilities.

## 1 · A threshold and a stable converse

Write $p$ for the single-count probability. For $c\in[1/2,1)$ let $P_c$ be the input probability of exactly one excitation **in the whole spectral subspace** $T>c$. Then
$$
p\le c+(1-c)P_c .
$$

When all transmissions are at most $c$, single-count probability is affine in each variable separately, hence maximized at a vertex of $[0,c]^n$. With $k$ nonzero coordinates there it is $kc(1-c)^{k-1}\le c$ for $k\ge1$. When at least two transmissions are above $c$, the first two together have probability at most $1/2$ of either specified total zero or one. For one, use $x+y-2xy=[1-(2x-1)(2y-1)]/2$. Conditioning on the remaining count preserves the bound. Only the case of exactly one high mode occupancy remains. Using one there proves the result. The coefficient is sharp by mixing a photon in a perfectly transmitted mode with a photon at the threshold.

At $c=1/2$ a stronger necessary **and** sufficient condition is useful. For each spectral list put
$$
m={\bf1}_{\{\#(t_i>1/2)=1\}}\prod_i\max(t_i,1-t_i),\qquad M=\mathbb E m .
$$
Then
$$
1-p\le1-M\le2(1-p).
$$
Indeed $m$ counts one subset of the ways to obtain one. With exactly one high value $t$, let $u$ be the probability of no weak arrival. The remaining single probability is at most $(1-t)(1-u)\le t(1-u)$, the latter a subset of the misses. Without exactly one high value $p$ conditionally is at most half. Average both inequalities. The factor two is attained by one photon of transmission half.

Thus nearly certain reception needs one excitation in the high-transmission subspace, transmission tending to one on that occupied direction and negligible combined arrival risk from all other excitations, in probability. Perfect reception requires one excitation in $\ker(I-T)$ and every other excitation in $\ker T$ almost surely. This follows from the product equaling one, including the empty product case where the high-occupancy indicator is zero. No individual basis mode or unique pulse shape is certified.

## 2 · Exact optimization and an inverse that fails

Let $h=\|T\|>0$. Over all input states the supremum is
$$
\sup p=\max_{k\ge1} kh(1-h)^{k-1}.
$$
The vertex argument on $[0,h]^n$ gives the upper bound for each $n$. Put $k$ photons in one mode with Rayleigh quotient approaching $h$ to approach the bound. Compare successive terms to maximize at $k=\lfloor1/h\rfloor$ with the neighboring positive tie when $1/h$ is an integer. At $h=1$ the first term means one, and $h=0$ gives zero. For $h>1/2$ the best choice is one. The [one-half obstruction](collectone-protocol.md) has prior optical forms. The inverse above specifies which **input spectral occupation** is constrained for this given collector.

If all eigenvalues lie in $[l,h]$ with $l\le1/2<h$, the best probability on sectors of total number at least two is at most
$$
\max(1/2,h+l-2hl)=h+l-2hl.
$$
For exactly one high value $t$ the conditional single probability is at most $tu+(1-t)(1-u)$ with $u\le1-l$. Maximize at $t=h,u=1-l$. All other cases cost at most a half. One top and one bottom excitation attain the expression for attained spectral endpoints. A small $l$ therefore weakens the inference to total number. A blind subspace can hold arbitrarily many additional excitations.

For a coherent input the collected count is Poisson with mean $\|C\alpha\|^2$. Its single probability is at most $1/e$, and likewise for every positive mixture of coherent states under the same counting rule. Classical Maxwell fields alone do not specify discrete counts. A threshold that reports only presence has probability $1-e^{-\|C\alpha\|^2}$ and completely changes the inference.

## 3 · Minimum on the time axis

Send a wave of norm one on $M$ consecutive time bins into the [one-tick interferometer](earlylate.md). Collect one output including both ends. With zero values outside the interval the missing norm is
$$
1-\|Cf\|^2=\tfrac14\sum_{r=0}^M |f_{r+1}-f_r|^2,\qquad
(Cf)_r=(f_r+f_{r+1})/2 .
$$
The Dirichlet second difference has normalized eigenvectors $\sqrt{2/(M+1)}\sin(\pi kr/(M+1))$ for $k=1,\ldots,M$. Substitute to obtain transmissions $\cos^2(\pi k/[2(M+1)])$. Thus for $M\ge2$ the least missing norm gives the exact best single-count probability even if arbitrary inputs are allowed. Since $l=1-h$, the best false imitation by two or more excitations has success $h^2+(1-h)^2$, approaching one too. Exact optimality at fixed $M$ selects the one-photon sine mode. A fixed probability tolerance cannot keep doing so as $M$ grows. The cost minimizes changes in a temporal wave. There is no shortest spacetime route in this derivation.
