# 38Q · A converse from recognizing zero under addition

[Reader](spacing.md) · [Prior results and commitments](spacing-protocol.md) · [Finite witness](spacing-test.md) · [Checks](spacing-check.md)

## Model and statement

Let $S$ be a nonempty set of positive contributions. Zero is available. Every sum in
$$
\Gamma=\left\{\sum_{i=1}^m x_i:\ m\ge1,\ x_i\in S\right\}
$$
is allowed, including repetitions. Different copies can be prepared independently and the **same scalar** is added. This is the additive law for the generator, not a rule to add intensities of interfering waves in one mode. Use separate modes or independent systems. No periodicity is presumed.

The total is the spectral value $q$ of a nonnegative self-adjoint $G$ with a zero subspace. In a unitary controlled coupling $U=\exp(-iG\otimes A)$ the pointer starts in a pure unit vector $e$, independent of $q$. $A$ includes the coupling integral. Its spectral measure $\mu$ in $e$ lies in an interval of length $L$. Shifting that interval changes the optical phase but leaves the return probability unchanged. $qA$ is dimensionless. For a physical action $I$ one may use $q=I/I_*$ only after choosing the reference action $I_*$ and calibrating the interaction. The symbol $G$ here denotes a generator, distinct from the original two-port score difference.

The blank effect tests return to $e$. At input $q$ its probability is
$$
b(q)=|F(q)|^2,\qquad F(q)=\int e^{-iqt}\,d\mu(t).
$$
This is one *coherent* interrogation, not a classical random choice of a phase followed by a test that ignores the choice. For a general pointer effect which accepts $e$ with probability one, the effect dominates $|e\rangle\langle e|$ by positivity of its complement. Hence the zero requirement below is still necessary. A mixed ready state can be purified when the action on its purification is included. On a continuous spectrum the probability operator is $|F(G)|^2$ and the requirement on all states implies the zeros on the positive spectral support by continuity. A kernel is necessary for a genuine vacuum state.

**Theorem.** There exists such a bounded-span pointer with $b(0)=1$ and $b(q)=0$ on $\Gamma$ if and only if $S\subset d\mathbb N$ for some $d>0$. In that case let $d_*$ be the largest admissible divisor. The minimum possible $L$ is $2\pi/d_*$. This does not require different positive totals to give orthogonal pointer states.

## How many cancellations fit in a given range?

Translate the support to $[-L/2,L/2]$. Then $F(0)=1$, $F$ is entire and $|F(Re^{i\theta})|\le\exp[(LR/2)|\sin\theta|]$. Each real zero has its negative as a zero since $\mu$ is real. Jensen's formula on the circle, retaining just the required zeros, gives for every finite set $D$ of **distinct** positive required values at most $R$,
$$
2\sum_{q\in D}\log(R/q)\ \le\ \frac{1}{2\pi}\int_0^{2\pi}\log|F(Re^{i\theta})|\,d\theta
\ \le\ \frac{LR}{\pi}.
\tag{1}
$$
Take limits from larger radii for a boundary zero. This is the [finite lower bound](spacing-sums.csv) used in the plot. In particular the number of required values up to $R/2$ is at most $LR/(2\pi\log2)$.

1. If $a,b\in S$ have irrational ratio, the sums $ja+kb$ with $0\le j,k\le n$ other than zero are $(n+1)^2-1$ distinct values below $R/2$ for $R=2n(a+b)$. This contradicts (1) for large $n$.
2. For a finite subset with rational ratios, clear denominators and divide by the integer greatest common divisor to write the values as $d h_i$ with positive integers $h_i$ of gcd one. Their semigroup contains all sufficiently large integers after division by $d$. Indeed the residues generated modulo $h_1$ form the full finite group. Negative multiples can be replaced by nonnegative ones modulo $h_1$. Pick a nonnegative representative sum in each residue class, then add copies of $h_1$. Apply (1) to $q=kd$, $k_0\le k\le n$, $R=nd$. Since $\sum_{k=k_0}^n\log(n/k)=n+O_{k_0}(\log n)$ by Stirling, we obtain $L\ge2\pi/d$.
3. Rational ratios **pair by pair** are insufficient for an infinite set. Fix $a\in S$. Each finite subset containing $a$ has a largest divisor $d=a/k$ with $k$ an integer bounded by $La/(2\pi)$ from step 2. Choose a finite subset attaining the largest such $k$. Adjoining any other element cannot increase $d$ and cannot increase $k$ further. Thus that divisor works globally and is the largest $d_*$.

Conversely use the uniform measure on an interval of length $2\pi/d_*$. Centering it gives $F(q)=\sin(\pi q/d_*)/(\pi q/d_*)$ with the continuous value at zero. Multiplication by $t$ on $L^2(\mu)$ and $e(t)=1$ realizes it. This attains the bound. For $S=\{1\}$ at minimum span, all nonconstant Fourier coefficients vanish. Uniqueness on the circle forces the wrapped law to be uniform. There is no endpoint mass. Holes can spoil uniqueness, for example $S=\{2,3\}$ permits density $(1+\cos t)/(2\pi)$ on $[-\pi,\pi]$ since no sum equals 1. A minimal span alone therefore need not determine the pointer.

## What breaks the conclusion

* **Remove composition.** A single copy with the two possible positive values $1,\sqrt2$ can be tested by two independent symmetric binary settings added coherently, giving $F(q)=\cos(\pi q/2)\cos(\pi q/(2\sqrt2))$. The mixed sum $1+\sqrt2$ need not vanish. A finite list can always be handled this way by the [known filter construction](spacing-protocol.md). Empty on each individual test is different from empty on arbitrary sums through a single scalar.
* **Keep composition, drop the common scalar.** Couple each species to its own clock calibrated to its own unit, and require both to return. The same two incommensurate values now cause no difficulty. This uses the species labels. A coupling to $H/\omega$ with different optical frequencies already uses such calibration. Independent irrational optical frequencies do not refute an action ladder.
* **Replace bounded span by finite variance.** For a gap $\Delta>0$ choose $a=\Delta/4$ and $d\mu(t)=(3a/(2\pi))(\sin(at)/(at))^4dt$. This is [Boixo et al., example 2](spacing-protocol.md) used coherently. Its transform is proportional to the density of the sum of four uniforms on $[-a,a]$, normalized at zero. Hence it vanishes for $|q|\ge\Delta$. Its variance is $3/(4a^2)$ by differentiating the central cubic piece. It works on arbitrary gapped sums, even for continuously variable positive values. The coefficient takes arbitrarily large values with both signs. A lower-bounded physical Hamiltonian and a readout of this device require separate analysis. A finite second moment of the coefficient is not a full physical energy budget.
* **Replace exact zeros by small errors.** A uniform interval of width $L$ gives $b(q)\le4/(L\Delta)^2$ for every $q\ge\Delta$, regardless of arithmetic. For a gapless set approaching zero, continuity and $b(0)=1$ already forbid small uniform errors. No finite accuracy implies exact commensurability.
* **Finite-dimensional pointer.** If $\mu$ is purely atomic, simultaneous recurrence on a torus makes $F(na)$ arbitrarily close to one in modulus along large positive integers for any one contribution $a$. For countably many atoms truncate the measure to mass $1-\epsilon$ first. Bounded span alone does not provide finite memory. A grid of $D$ equally spaced samples of a turn repeats the vacuum answer at $D$.

## One bit, different physics

| Operation | How it recognizes zero | What happens to the wave and the resource |
|---|---|---|
| Conventional oscillator swap | Mix equal-frequency modes through $\pi/2$ with a vacuum auxiliary. Test the auxiliary vacuum. | The old input state is in the auxiliary up to a known phase. The original mode is empty. This transfers the whole occupation and assumes an oscillator and its projection. |
| Single phase pointer | Return projection after $G\otimes A$ | It commutes with $G$. When $G$ is number, no photon need leave the input. Ignoring the pointer multiplies each $q,q'$ coherence by $F(q-q')$. A uniform full turn distinguishes every integer and removes all off-diagonal number coherences, even when only one bit is reported. |
| Binary phase interrogations | Joint return for angles $2\pi/2^j$, $1\le j\le k$, with initially balanced qubits | For an integer ladder the squared product of half-angle cosines selects multiples of $2^k$. This is a modular filter. It requires $k$ preparations or a reset and $k$ readings. Its integrated spread approaches $2\pi$ while its first false return recedes. |
| [Continuous spin drive, 26K](../Fields/probe-proof.md) | A prescribed simultaneous drive with number-linear detuning can have a sinc amplitude in one full period. | The noncommuting drive escapes the static finite-dimensional recurrence. It assumes the number ladder. Occupied phases need correction. |
| [Resonant atoms, 38P](stopping-atoms.md) | Fifteen energy projections suffice given cutoff 16. | They remove one excitation upon a hit. With no cutoff this protocol never completes on vacuum. |

The phase coupling becomes nonlinear in a displaced wave amplitude, so [38P's bounded linear drive theorem](stopping-proof.md) does not prohibit it. A projection onto $e$ is still an input. The cost in $L$ is a range of conditional phases, not the physical time, the work of switching, the energy of the pointer, or the amount stored. Changing $G\to cG,\ A\to A/c$ for positive $c$ leaves the interaction identical. Even exact emptiness on all sums cannot calibrate $\hbar$, fill missing levels or choose one record.
