# Path order and phase order are distinct

[Reader version](fourcopies.md) · [Prior results](fourcopies-protocol.md) · [Tests](fourcopies-check.md)

## Event algebra

Let $p(S)$ be the unconditional frequency in the population model of a fixed event for the open path set $S$. Let $p_\emptyset$ include all-blocked background. Write
$$
 J(A,B)=p(A\cup B)-p(A)-p(B)+p_\emptyset
$$
for disjoint sets. The usual zero third difference on every disjoint triple is exactly $J(A,B\cup C)=J(A,B)+J(A,C)$. Thus by induction
$$
 p(S)=p_\emptyset+\sum_{i\in S}[p(\{i\})-p_\emptyset]
       +\sum_{i<j\ \in S}J(\{i\},\{j\}).
$$
This is [Sorkin's prior sum rule](fourcopies-protocol.md). Hold source, blockers and undisturbed paths fixed. Make the separate assumptions that blocked phases do not matter, single-path terms and background are phase independent, and each pair term is a continuous periodic function $g_{ij}$ of its phase difference. Nothing yet limits its harmonic order.

For example take positive weights $a_i$ summing to one. For every subset and every integer $k\ge1$ put
$$
 p_k(S)=\left|\sum_{i\in S} a_i e^{ik\phi_i}\right|^2.
$$
All values are between zero and one. The complementary event has probability $1-p_k(S)$. Even an exclusive refinement is possible. Prepare the normalized path vector with entries $\sqrt{a_i}$, redirect blocked terms to independent dumps, multiply open entries by the indicated phases and undo the preparation mixer. Squaring every output gives normalized probabilities including dumps. A fixed background and efficiency change the selected rate by an affine map, preserving the sum rule. The pair contribution is $2a_i a_j\cos k(\phi_i-\phi_j)$.

With $\phi_i=\theta_i+xu_i$ and $0\le u_i\le B$, $k=3$ permits frequency differences as large as $3B$. This refutes a deduction from path order and the dial labels. Realizing it with three physical passes would change the actual delay. With a calibrated single-pass wave this is a hypothetical alternative dependence of the record on its phase. It is **not** an ordinary single-photon violation of a known impulse support.

## A sufficient extra experiment in the ideal limit

Fix a reference and one target contribution. In a weak-arm geometry prepare four interchangeable target paths, each matching the weak path when tested separately against the reference. Two receive phase $t+\alpha$, two $t-\alpha$, $\cos\alpha=1/4$. With the reference on and off, compare their **joint pair term** to that of the single path at $t$. Postulate equality at every $t$. This is weaker than requiring equality of every rate. The addition of wave arrows motivates the test, but a record may retain path information and fail it.

By bi-additivity the resulting condition is
$$
 2g(t+\alpha)+2g(t-\alpha)=g(t).
$$
With $g_k$ the complex Fourier coefficients, $(4\cos k\alpha-1)g_k=0$. The angle is irrational in units of $\pi$. Otherwise $e^{i\alpha}$ would be a root of unity and its sum with its inverse, $1/2$, a rational algebraic integer. Only integers qualify. Thus $\cos k\alpha=\cos\alpha$ forces $k=\pm1$. Fourier uniqueness and continuity give $g(t)=a\cos t+b\sin t$. As a control two copies with tilt $\pi/3$ give $2\cos(k\pi/3)=1$, admitting $k=5$.

If each pair in a **finite** device obeys the substitution law, its unconditional probability is a constant plus real first harmonics of phase differences. With the calibrated linear phases above and fixed other controls it has spectral radius at most $B$. Consequently the angular bound of [44X](lastwave-proof.md) applies to this event via $2p-1$. The proof of [44Z](fewteeth-proof.md) then only needs the calibrated event extrema and this spectral bound. This implication assumes no prior squared-amplitude **event law**. It does assume interchangeable copies and actual detector invariance. It leaves the coefficients, the statistics of multiple events and the amount received unspecified. A weak-arm check alone cannot justify the law at inaccessible intensities.

## Why the exact result is fragile

For any $k\ge2$, $g(t)=\cos(kt)/9$ has root mean square distance $1/9$ from $\cos t/9$ under uniform phase, and distance $1/(9\sqrt2)$ from the entire first-harmonic subspace. The maximum replacement error is $|4\cos k\alpha-1|/9$. Irrational rotations return arbitrarily close to their start, so arbitrarily large $k$ make this error arbitrarily small. For instance, subdividing the circle into $M$ arcs and using $M+1$ rotations gives a positive difference index $q$ within $2\pi/M$ of a full number of turns. Take $k=1+q$. No bound tending to zero with the single replacement tolerance can control even the mean squared discrepancy without additional information.
