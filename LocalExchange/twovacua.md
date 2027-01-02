# 70V · Why a pair can hide a fluctuating scale

[Index](README.md) · [Prior work and test design](twovacua-protocol.md) · [Program](twovacua.py) · [Data](twovacua-data.csv) · [Trials](twovacua-trials.csv) · [Replay](README.md#replay)

**Two wave sources can agree on every pair measurement and differ on every fourth moment of a nonzero real probe.** Give the second source a hidden gain that stays fixed across the whole field for each preparation. Half the time its squared gain is .25 and half the time 1.75. The average is one. But four factors of the wave see the *square* of that number. Its average is 1.5625.

For a probe whose variance is one, the fourth moment changes from 3 to 4.6875. A more stable check just counts how often the reading lies between −.5 and .5. The probability rises from .383 to .489. This difference could be ordinary gain drift.

![Two fields of identical variance differ in the number of readings near zero](twovacua.png)

## Conditional theorem and scope

This is a route through the [massless free-field result and the causal Lie product argument](twovacua-protocol.md), not a discovery of Gaussian field theory. Use 3+1 dimensions with $c=1$. Take centered Hermitian tempered fields F (all E,B components) on a common invariant polynomial domain with tempered products, positive Hilbert metric, strongly continuous covariant translations with joint spectrum in the forward cone, and an invariant unit vector $\Omega$. Assume the full ordered [70U covariance](travelfrequency.md) including absence of a zero atom. **Add** operator commutation at spacelike separation and cyclicity of $\Omega$ for field polynomials in every nonempty open region, as in Reeh–Schlieder. Assume the translation-invariant vector is unique up to multiples. No assumption on a boost matrix for the components is needed below.

All ordered vacuum moments are sums over pairings with the given two-point functions, each pair in its original order. Odd moments vanish. The proof separates the local step from the role of uniqueness.

1. For every compact test f, $\|\Box F(f)\Omega\|^2=0$ by the two-point mass shell. Here the derivatives act on f. Positivity gives a zero vector. A local polynomial killing the vacuum vanishes on the domain as a form. Indeed it annihilates the dense set of products in a spacelike separated open region applied to the vacuum. Its adjoint on the common domain must then vanish, hence so does the polynomial there. Thus $\Box F=0$ as an operator distribution. The same reasoning works for the linear Maxwell constraints.
2. For components A,B put $\psi(X,z)=[A(X+z/2),B(X-z/2)]\Omega$. Fourier transform in the mean coordinate X. Its spectrum is forward by covariance, using $U(X)=\exp(iP\cdot X)$. Subtracting and adding the two wave equations gives $p\cdot\partial_z\psi=0$ and $(\Box_z-p^2/4)\psi=0$, with signature $(+---)$. Locality confines z to the two closed cones.
3. Localize p smoothly to a compact patch with $p^0>0$. After spatial Fourier transform in z the first equation gives
$$
 \widehat\psi(p,t,q)=e^{-it\,\mathbf p\cdot q/p^0}H(p,q).
$$
This also justifies the trace at $t=z^0=0$ distributionally. Its inverse spatial transform is supported at zero by locality, so H is polynomial in q with distribution coefficients in p. The other equation reads
$$
 [|q|^2-(\mathbf p\cdot q/p^0)^2-p^2/4]H=0 .
$$
At highest degree the quadratic part times the leading polynomial is zero. Near each p there is an open set of q where the quadratic is nonzero, even for null p, by choosing q transverse. Divide there and use polynomial uniqueness against arbitrary localized p tests. Descending in degree gives $H=0$. This step would fail for a null momentum in just one spatial dimension.
4. Only $p=0$ remains. For compactly smeared commutators a simultaneous translation on the vacuum is therefore polynomial in the translation, and bounded by unitarity. It is constant. **Uniqueness** makes this vector a multiple of $\Omega$. Subtract the vacuum expectation times the identity and apply the local argument of step 1. The commutator is scalar.
5. Subtract the sum of ordered pairings from the n-point function, inductively starting at $n=3$. Exchanging two adjacent entries changes each term in the difference by the same scalar commutator times the shorter expectation or pairing sum. Thus the residual is symmetric. In its first argument the spectrum lies in one cone, in its last in the opposite cone, by inserting translations next to the vacuum. This holds also for the pair products. Symmetry confines each momentum to zero. With the other fields smeared, translating the first smear gives a bounded matrix coefficient minus a sum of such coefficients. None has a zero atom because $F(f)\Omega$ has none, by the given two-point measure and Cauchy–Schwarz. The residual vanishes.

## Remove uniqueness

On a direct sum of two free-field spaces use $F=\sqrt V F_{\rm free}$ blockwise, with the two values above and the equally weighted vacuum superposition. All ordered pairs agree exactly with the original. The two vacuum vectors are invariant. The fields are still locally cyclic on this representation. A local commutator with nonzero scalar free bracket recovers V and hence both projections by a linear polynomial, and the free field is cyclic in each block. Such a bracket exists in every open region by the nonzero derivative contact. Long-range clustering of squared readings fails. No extra propagating degree of freedom was needed.

Physically preparing independent values of V in separate trials is a further experimental assumption. A **single** global sector shared across all trials need never reveal this mixture through repetitions in one laboratory.

## Independent checks

[Direct ladder multiplication](twovacua.py) for $Q_\theta=e^{-i\theta}a+e^{i\theta}a^\dagger$ against independent pair recursion, seed 70022, gives errors below $3\times10^{-14}$ over 153 words at both five and ten levels. A returning walk of eight steps reaches at most level four. Two levels miss 104 of the eighth moment 105. Pair order matters. The $0,\pi/2$ and reverse products average to $i$ and $-i$, respectively, while two real independent standard normals give zero both ways. The latter realize the **symmetrized** moments via $Q_\theta=x\cos\theta+y\sin\theta$. Measuring a single angle cannot reveal the ordering distinction.

For the [bounded test](twovacua-trials.csv), count a hit inside the central interval on every attempt, retaining misses. With independent reference calibration limiting total probability bias to .005, reject the fixed-scale preparation at 2,160 hits in 5,000. Exact worst errors are below $1.13\times10^{-10}$ and $1.14\times10^{-13}$. The two sample sizes and 20,000 simulated batches per case pass the registered checks. The very small risks come from binomial tails, not from observing zero simulated errors. No apparatus was run.

**Simplicity.** Conventional vacuum oscillators give the pairing rule immediately. The longer proof explains the local and global premises needed to force it from pairs. It assumes Hilbert-space positivity, operator observables and a spectrum condition. It neither derives those structures from temporal distance nor fixes a numerical action scale.
