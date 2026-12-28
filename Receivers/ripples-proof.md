# 32P · The two signs in the same sea

[What to measure](ripples.md) · [Prior work and frozen test](ripples-protocol.md) · [Charge convention](leviton-proof.md)

## Currents on the circle

Write $|F_q\rangle$ for the reference with all integers $j<q$ occupied. Count energy relative to $F_0$ in units $\hbar\Omega$. Use canonical fermions and define

$$
J_m=\sum_j c_j^\dagger c_{j+m},\quad b_m=J_m/\sqrt m \quad(m>0).
$$

$J_m$ lowers the energy by $m$, preserves net charge and kills every $F_q$. The conjugate raises. The sums act finitely on each finite excitation. For example $[J_m,J_m^\dagger]$ telescopes as $\sum_j(n_j-n_{j+m})=m$, with the lower end full and upper end empty. In the mixed commutator with $J_n^\dagger$, $n\ne m$, the two sums of off-diagonal shifts cancel after relabeling, since any far-end off-diagonal move vanishes. Two lowering currents commute by the same reasoning. Thus the $b_m$ are independent canonical oscillators. No finite matrix can have this exact commutator on every state.

Within fixed charge the occupation basis of the fermions at energy $g$ above $F_q$ is labeled by partitions of $g$. List occupied levels from the top down and subtract the reference positions $q-1,q-2,\ldots$. Pauli ordering gives a nonincreasing list of eventually zero nonnegative integers summing to $g$. Every such list works. The normalized products of raising currents have orthonormality by the commutators, and exactly this dimension at each grade. Hence they are complete. Since adding the first $q$ half-integer energies costs $q^2/2$ (likewise for removing $|q|$), the energy is

$$
H/(\hbar\Omega)=q^2/2+\sum_{m>0}m b_m^\dagger b_m.
$$

The charge term survives even when no oscillator is occupied. This is standard finite-size bosonization.

## A direct fermion derivation for the two drives

Fix real $0\le r<1$ and phases so the overlap with $F_1$ is positive. By [32O](leviton-proof.md), A is one electron above $F_0$. Conjugating the phase of A gives one vacancy below level zero with geometric orbital on $-1,-2,\ldots$. Translating the entire result by two levels gives B, because multiplication by $z^2$ shifts the basis. In formulas,

$$
|A\rangle=\sqrt{1-r^2}\sum_{n\ge0}r^n c_n^\dagger|F_0\rangle,\quad
|B\rangle=\sqrt{1-r^2}\sum_{n\ge0}r^n c_{1-n}|F_2\rangle.
$$

The operators include the exchange signs. B leaves a vacancy in the original sea only at $n\ge2$, of total probability $r^4$. The commutators $[J_m,c_n^\dagger]=c_{n-m}^\dagger$ and $[J_m,c_{1-n}]=-c_{1-n+m}$ kill terms with $n<m$ on these references. Relabeling the surviving terms gives

$$
b_m|A\rangle=\frac{r^m}{\sqrt m}|A\rangle,\qquad
b_m|B\rangle=-\frac{r^m}{\sqrt m}|B\rangle.
$$

The geometric tails justify termwise action for each fixed $m$. Thus they are coherent states with opposite displacements. This is the discrete specialization of the voltage rule reviewed in the [screen](ripples-protocol.md). Their inner product in this convention is $(1-r^2)^2$. Identical count probabilities do not imply identical states.

## Every count, with no fit

Applying the lowering equations to a power product with occupations $k_m$ determines its amplitude from the vacuum coefficient. With $g=\sum m k_m$ and $l=\sum k_m$ the result is

$$
\langle (k_m)|A,B\rangle=
\sqrt{1-r^2}\,\frac{(\pm1)^l r^g}{\sqrt{\prod_m m^{k_m}k_m!}}.
$$

Each $k_m$ is Poisson with mean $r^{2m}/m$, independently. The total count is Poisson with mean $\mu=-\log(1-r^2)$. Therefore

$$
\Pr(l=0)=1-r^2,\qquad \Pr(l=1)=\mu e^{-\mu}\le1/e.
$$

The maximum occurs at $\mu=1$. The mean energy of these oscillations in spacing units is $\sum r^{2m}=r^2/(1-r^2)$, restoring exactly the [previous mean](leviton-proof.md) after adding $1/2$. Grade has geometric probabilities $(1-r^2)r^{2g}$ in either fermion expansion. A count weights all modes equally while energy weights frequency. The normal-ordered neutral action, with each mode's energy divided by its own angular frequency, has eigenvalues $\hbar l$. We used the quantum oscillator algebra to get them.

More generally a smooth periodic voltage of integer winding produces a coherent displacement in this free model. To see why, factor out $z^q$, write the remaining multiplier $e^{-if}$ for a real periodic $f=\sum f_m z^m$, and lift multiplication by $f$ to the normal-ordered sum of one-body operators. Its commutator with a creation operator multiplies that orbital by $f$. The exponential thus implements the required phase on occupied orbitals, up to a state-independent phase in each sector. The generator is $f_0 q+\sum_{m>0}\sqrt m (f_m b_m^\dagger+\bar f_m b_m)$. Exponentiating with $-i$ displaces by $-i\sqrt m f_m$, the $m$th voltage coefficient divided by $\sqrt m$. Smoothness ensures square-summable displacement, so the finite Fourier exponentials converge as displacements on the vacuum. A change of winding fixes charge separately. No smooth classical phase drive produces exactly one oscillator quantum by this mechanism.

## What would a transducer do?

Assume an external electromagnetic mode $a_m$ in vacuum per frequency and $H_{\rm int}/\hbar=\sum_m g_m(a_m^\dagger b_m+b_m^\dagger a_m)$ on resonance with real rates $g_m$. A time area $\int g_m dt=\pi/2$ swaps each selected mode up to phase, leaving charge untouched. Passive loss mixes in more vacuum. Coherent input gives coherent output, so the $1/e$ ceiling holds for full or partial collection, even after averaging over classical pulse parameters. A classical wave with independent Poisson counting has the same records. A nonlinear source, thermal background, conditional selection or a coupling to the charge term is a different experiment.

## Independent check

[Code](ripples.py) constructs the one-body projector from integrated voltages, then estimates each fermion amplitude from the occupied minors $\det Q_{I,R}/\sqrt{\det Q_{R,R}}$ with reference $R$ filled through zero and target $I$. For a finite Slater determinant $Q=XX^\dagger$ of the same rank as the minors this identity follows by factoring both determinants. Here restrict the target and reference to a deep interval. For A, the occupied subspace there contains the filled negative core plus one restricted upper orbital. For B, within the block ending at 1 the projector is identity minus a single restricted hole. The latter has a small spurious occupied eigenvalue from the missing tail of the hole below the cut. As the cut deepens that eigenvalue vanishes and the minors converge to the proper amplitudes. A separate incoming cutoff approximates the entries of $Q$. No assumption that a compressed projector is exactly pure is needed.

Construct the comparison vectors by explicit hops with signs $(-1)^{\text{number crossed}}$, including the factor $1/\sqrt{m k_m}$ per repeated mode. Compare all amplitudes through grade 10, then add the known tail probability $r^{22}$ and tail grade expectation $r^{22}(11+r^2/(1-r^2))$ **only** to check the sums. See [per grade](ripples-level.csv), [tails](ripples-tail.csv) and [broken control](ripples-step.csv). The initial coarse Fourier test tried to index more frequencies than were sampled. Out-of-band terms are now explicitly dropped in that test. Extending the sea at fixed time resolution controls the dominant numerical error. The missing grade mass is separate from either cutoff.
