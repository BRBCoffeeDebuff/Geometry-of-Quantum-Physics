# From an energy split to the exact limiting correction problem

[Guide](latitude.md) · [Originality screen](latitude-protocol.md) · [Checks](latitude-check.md)

## Statement

In [48G](finitering-proof.md) let $Z_j=J_z/j$ and fix $a,b\ne0$ and message dimension bound $d$. For an arbitrary initial optical state, consider the probability law of $Z_j$ that a separate measurement on the preparation would give. If this law tends weakly to $\mu$ on $[-1,1]$, the best limiting three-path return, optimizing preparations subject to that condition, is

$$
\boxed{\int_{-1}^1 f_d(abz)\,d\mu(z)},\qquad
f_d(\alpha)=\max_{R,S\in U(d)}\frac19\|I+u\otimes R+v\otimes S\|^2 .
$$

Here $u,v$ are a universal pair of unitaries with $uv=e^{-i\alpha}vu$, meaning the norm is the supremum over representations of this relation. Each qualifying sequence has limsup at most the integral, and a sequence achieving it exists. Initial mixtures with classical information about the preparation are allowed. There is no claim that every state with that law succeeds. For a specified fraction $z$ the condition reduces to $\langle(Z_j-z)^2\rangle\to0$. It does not force a definite initial count.

By [48F](turnmemory-proof.md), return can tend to one exactly when $abz/(2\pi)$ is rational with reduced denominator at most $d$ almost everywhere under $\mu$, counting integers as denominator one. A constraint only on the limiting mean gives the upper concave envelope of $z\mapsto f_d(abz)$ at that mean. This follows from taking all probability mixtures with the given mean. The compact convex hull of the graph has this envelope as upper boundary, attained by mixtures of at most two points on a supporting line.

## 1 · Why the plane norm is the right comparator

For nonzero physical rectangle sides use ordinary Weyl shifts on one oscillator. Their norm, including the matrix coefficients above, realizes the universal one. Here is a direct argument that avoids any rationality assumption.

* On $\ell^2(\mathbb Z^2)$ take $u$ to advance the first coordinate $m$ and $v$ to advance the second with factor $e^{i\alpha m}$. For any other pair $A,B$ with the same relation, append **ordinary** independent lattice shifts to them. On vectors $A^mB^n\xi$ at sites $(m,n)$ the new actions become exactly the displayed lattice actions on site labels, with identity on $\xi$. The change of basis is unitary site by site. Using a uniform auxiliary packet on larger squares makes the ordinary shifts approach identity on that packet. The lattice norm therefore dominates the original pair's norm.
* Conversely average the oscillator pair over two scalar phases independently with uniform measure, using a direct integral. Each phased pair is unitarily equivalent to the original one by displacement conjugation. From any fixed normalized oscillator vector constant in those phases, its translates $u^mv^n$ form an orthonormal lattice by phase integration. Their closed span realizes the lattice actions above. This proves equality. At zero area $f_d(0)=1$ directly.

The function is continuous, uniformly in $d$. To change the phase by $\delta$, tensor a pair with an independent oscillator pair of sides $\sqrt{|\delta|},\operatorname{sgn}(\delta)\sqrt{|\delta|}$. Test on the old vector times vacuum. Of the three cross terms, two acquire a factor $e^{-|\delta|/4}$ and the third a factor $e^{-|\delta|/2\pm i\delta/2}$. The resulting change in the return is at most $|\delta|/3$. Reverse the roles to obtain the absolute bound. These arguments use standard rotation-algebra ideas from the [screen](latitude-protocol.md).

## 2 · Upper bound at one latitude for every input

For $U,V$ in 48G the following are **operator norm** estimates at fixed $a,b$,

$$
\|UVU^\dagger V^\dagger-e^{-iab Z_j}\|=O(j^{-1/2}),\qquad
\|[Z_j,U]\|+\|[Z_j,V]\|=O(j^{-1/2}).
$$

For the first estimate multiply the four fundamental two-by-two rotations. With generators $-ia\sigma_y/(2\sqrt j),ib\sigma_x/(2\sqrt j)$ the commutator starts with $-iab\sigma_z/(2j)$ and the remainder is $O(j^{-3/2})$ by the exponential series. Taking the $2j$-fold symmetric tensor power multiplies a norm error by at most $2j$ by telescoping unitary factors. The second estimate follows by rotating the normalized spin components. Expanding the spin-$j$ generators directly as if small would be invalid.

Suppose a sequence of pure optical and message vectors concentrates at $z$. Every fixed word in $U,V$ and adjoints preserves concentration, by the second estimate. Thus $UV-e^{-iabz}VU$ tends to zero **on all those word vectors** by the first estimate. To pass to a norm bound, write each input in the $d$ message coordinates and extract a subsequence on which $R,S$ converge and every Gram entry between optical components translated by fixed words converges. There are countably many entries, bounded by one. The limiting positive Gram form defines a Hilbert space by quotienting null vectors and completing. Left multiplication on the words gives unitaries with inverses, since it preserves the Gram form. The relation holds on the word span and therefore everywhere. The three-path expression on the original components converges to a vector expectation in this representation. It is bounded by $f_d(abz)$. This subsequence argument applies to any attempted excess, even with no bound on optical fluctuations below the macroscopic scale.

## 3 · From one latitude to arbitrary laws

For each tolerance $\epsilon>0$ and point $z$, the preceding result and continuity imply a neighborhood of $z$ and a sufficiently large size above which

$$
\langle H_j\rangle\le \langle f_d(abZ_j)\rangle+\epsilon
$$

for **all** unit vectors supported in that neighborhood and all correction matrices. Here $H_j=(I+U\otimes R+V\otimes S)^\dagger(I+U\otimes R+V\otimes S)/9$. Otherwise a sequence of shrinking neighborhoods and growing sizes would contradict §2. Cover the interval by finitely many such neighborhoods, and take continuous real cutoffs $g_l$ subordinate to them with $\sum_l g_l^2=1$. The commutators $[g_l(Z_j),H_j]$ tend to zero uniformly in $R,S$ by polynomial approximation and the second estimate. Therefore inserting the cutoffs on both sides of $H_j$ and summing costs $o(1)$. Apply the local bounds and remove the cutoffs on the right. This is a proof device. No physical determination of the split is required.

For classical outcomes and mixed states average the resulting uniform inequality. An instrument on the partner leaves the unconditional optical state unchanged. Weak convergence now gives the upper bound as $\epsilon$ tends to zero. In particular, coherently combining different macroscopic latitudes cannot beat the integral.

## 4 · Realizing the limit

Rotate the initial spin state from the north pole about $y$ through $\arccos z$. In the frame before rotation $J_y$ is unchanged, $J_x$ becomes $zJ_x+\sqrt{1-z^2}J_z$, and $J_z$ becomes $zJ_z-\sqrt{1-z^2}J_x$. Cancel the scalar phase $b\sqrt{1-z^2}\sqrt j$ on the $V$ branch. Identify $|j,j-k\rangle$ with oscillator occupation $k$. On every finite vector $J_x/\sqrt j\to Q$, $J_y/\sqrt j\to P$ by the ladder coefficients, and $(J_z-jI)/\sqrt j\to0$. The rotated imbalance approaches $z$. The two centered unitaries thus converge strongly to

$$
u=e^{-iaP},\qquad v=e^{ibz Q}.
$$

For precision, extend the centered selfadjoint generators by zero on the unused oscillator tail. The finite Hermite span is a core for $Q,P$ and their real multiples, including zero. Convergence there implies strong resolvent convergence by applying the resolvent identity to the dense range of the limiting generator minus $i$ on the core, with resolvents of norm at most one. Strong convergence of the one-parameter unitaries follows by the spectral theorem (or the [large-spin result](latitude-protocol.md)). This uses the small-fluctuation limit for **attainability only**.

For $z\ne0$, approximate the universal maximum on the oscillator and message by a finite vector, then take $j$ large. Let accuracy increase by a diagonal sequence. At zero use [48G's planar construction](finitering-proof.md). Approximate a general law by finite mixtures, keep a classical label for each prepared component and choose the corresponding correction. Another diagonal sequence gives the stated integral. Memory size counts only the coherent part, with classical storage unrestricted.

## 5 · Two equal means

At rational $\alpha/(2\pi)=p/q$ reduced, the [48E finite cells](turnerase-proof.md) apply also to matrix coefficients. Phases of cells can be absorbed in $R,S$. The conjugation gap of the clock and shift pair for $q>1$ is $4\sin^2(\pi/q)$, since the basis $u^rv^s$ diagonalizes the conjugations with phases running over all pairs of $q$th roots. [48G §2](finitering-proof.md) gives

$$
1-f_d(\alpha)\ge (2/9)\sin^2(\pi/q)[1-d/q]_+ .
$$

For $ab=\pi$ and $z=1/2$ this is $1/18$ for a qubit. At $z=0,1$ the required dimensions are one and two. A tagged equal mixture therefore approaches perfect return with exactly the same mean imbalance. A sharp fractional split and a mean meter reading carry different information. This is a limiting bound, with no finite-size error claimed for the ceiling.
