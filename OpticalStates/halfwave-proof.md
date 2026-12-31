# A two-sided phase construction and two impossibility results

[Reader](halfwave.md) · [Checks](halfwave-check.md) · [Literature and protocol](halfwave-protocol.md)

## Measurement model

Use a circle of pure input states
$$|\psi_\theta\rangle=\sum_{n\in\mathbb Z} c_n e^{in\theta}|n\rangle,\qquad
\sum|c_n|^2=1,\quad B=\sum |n|\,|c_n|^2.$$
Here $n$ denotes an angular order, the generator of **opposite phase shifts**, not a signed energy. A concrete optical embedding uses number occupations $(n,0)$ for $n\ge0$ and $(0,-n)$ for negative orders. Excess signal energy there is $\hbar\omega B$. Arbitrary superpositions across total photon numbers and a phase-sensitive measurement are supplied. In other representations the norm need not measure photon number.

Identify $|n\rangle$ with $e^{-in\phi}$ in $L^2(d\phi/2\pi)$ and measure $\phi$. This is a unitary Fourier identification followed by a position measurement, with conditional density $|f(\theta-\phi)|^2$ relative to uniform measure for $f(t)=\sum c_n e^{int}$. Save $\phi$ before disclosure of $\theta\bmod\pi$. Pick the closer endpoint. Zero error follows if $f$ vanishes outside the central semicircle. Endpoints have zero probability.

## A finite-mean counterexample

Set $f(t)=2\max(\cos t,0)$. Its squared norm is one. The two first coefficients are $c_{\pm1}=1/2$. Other odd orders vanish and
$$c_{2j}=\frac{2(-1)^j}{\pi(1-4j^2)}.$$
Integration, or Parseval on the weak derivative, gives $\sum n^2|c_n|^2=1$. Telescoping with $(2j-1)^{-2}-(2j+1)^{-2}=8j/(4j^2-1)^2$ yields
$$B=\tfrac12+\frac2{\pi^2}=0.7026423673\ldots.$$
In the [harmonic boundary geometry](clock-proof.md) this equals $1/(2\pi)$ times the minimum disk integral of squared gradients of real and imaginary parts. The circle variable is the controllable phase, equal to a time shift in carrier radians, with opposite advances in the two paths. The filling need not be a physical region.

A truncation to $|n|\le K$ then normalization has error no greater than the omitted mass. Its projection on the exact successful wave has squared norm equal to the retained mass. The omitted tail is $O(K^{-3})$. No truncation has exactly zero error on the continuum.

## Why no one-sided encoding works exactly

Allow a general measurement, including continuous records, and arbitrary classical decoding using the disclosed axis. Decompose the state into orthogonal angular components including any multiplicities. On their countable span a measurement admits an isometry into an outcome space of vector-valued amplitudes followed by reading the outcome. For example use a positive weighted sum of the basis-state outcome laws as a dominating measure and factor the positive matrix of Radon–Nikodym densities at each outcome. Positivity of every finite submatrix holds simultaneously almost everywhere. Its measurable Gram factors give the isometry by measurement normalization.

Thus at almost every outcome $y$ the amplitude $g_y(\theta)=\sum_n g_{y,n}e^{in\theta}$ is square integrable in $\theta$, with $\int\|g_{y,n}\|^2\,dy=|c_n|^2$. This follows by Parseval and Tonelli, with $dy$ denoting the dominating measure. Perfect mean success on a uniform circle requires $g_y$ to vanish on the rejected endpoint of almost every pair, a set of measure at least half the circle. If angular orders are bounded below, multiplication by a common phase reduces every component to Hardy $H^2$. A nonzero such function cannot vanish on positive boundary measure. For example, strip off any zero at the origin. Jensen's formula bounds the circular mean of its log modulus below, the positive part is uniformly integrable in mean by the $H^2$ bound, and Fatou would force infinite negative part at a boundary zero set of positive measure. Apply this to scalar components. Bounded-above orders follow by reflection. This contradicts normalization. Purifying a mixed input only enlarges receiver resources and leaves a one-sided generator one-sided.

## A charged reference changes the conclusion

If all received optical modes, including the reference, share a uniformly randomized global phase, the ensemble is a mixture of orthogonal total-number sectors. For a single traversal of opposite phase shifts with generator $N_+-N_-$, total count $k$ allows orders only in $[-k,k]$. With fixed source and phase encoding the sector weights do not depend on $\theta$. A perfect mean score would require perfection in every occupied sector, impossible even if the sector is supplied to the receiver. This argument needs no maximum count and no bound on the mean. For the particular embedding above, the two endpoints agree within each sector up to $(-1)^k$, so the twirled sign is exactly a fair guess. Different physical encodings, repeated passes or a supplied external reference change these premises.
