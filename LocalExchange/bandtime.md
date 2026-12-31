# 70F · A clock with a continuum of frequencies

[Index](README.md) · [Prior work and test design](bandtime-protocol.md) · [Program](bandtime.py) · [Data](bandtime-data.csv) · [Square](bandtime-square.csv) · [Cutoffs](bandtime-cut.csv) · [Tails](bandtime-tail.csv) · [Trials](bandtime-trials.csv) · [Replay](README.md#replay)

**A continuous band of frequencies can give a clock law too.** The [finite clock argument](clocklift.md) required a limit on the number of independent states. Replace it by a limit on how fast the observed match can oscillate. This allows an entire continuum of wavelengths. The simplest example is a wave with equal spectral weight over an interval. Its match is a squared sinc function, which needs infinitely many independent rows.

On a plane a further issue appears. Go right, up, left and down. The end state may look exactly like the start but a phase comparison around the square can reveal the order of the steps. Compact frequency support rules this out for ideal translations. Gaussian tails alone allow it.

![Identical pair matches give different results around a square for two ways of recording position](bandtime.png)

## A sufficient condition on measured distances

Let $P(x)$ be continuous pure projectors indexed by $x\in\mathbb R^d$, with
$$
\operatorname{tr} P(x)P(y)=K(y-x),\qquad
K(h)=\int e^{iq\cdot h}d\nu(q).
$$
By [Bochner's theorem](bandtime-protocol.md), the measure exists, is positive and has mass one. It is the spectrum of the **squared match**, with inverse units to the parameters. Assume, after choosing units, some finite constants $C,p>0$ give
$$
\log\int e^{r|q|}\,d\nu(q)\le C(1+r^p)\quad(r\ge0).
$$
A hard band limit and Gaussian decay both suffice. No finite dimension is assumed. A measured finite segment does not by itself establish this hypothesis.

**Conclusion.** On the closed vector span of this family, translations are implemented by a strongly continuous projective unitary action. Each one-dimensional subgroup can be chosen as $e^{-itH}$ for a self-adjoint frequency generator. If $\nu$ is compactly supported, all generators can be chosen bounded and commuting. There then exists a compactly supported probability measure $\mu$ with
$$
K(h)=\left|\int e^{-ik\cdot h}d\mu(k)\right|^2,\qquad \nu=\mu*\tilde\mu,\quad \tilde\mu(S)=\mu(-S).
$$
This is an existence statement for a given pure family. It does not identify the absolute origin of k.

## Why loops cannot change under a shared translation

1. **Extend the projectors.** In complex Hilbert–Schmidt space the vectors $P(x)$ have the Gram matrix of $q\mapsto e^{iq\cdot x}$ in $L^2(\nu)$. Those exponentials have dense linear span by uniqueness of Fourier transforms of finite measures. The resulting isometry extends $P(z)$ to complex arguments by using the same exponential. Exponential moments justify derivatives in norm and give $\|P(z)\|_2^2\le \int e^{2|\Im z||q|}d\nu$. The bound depends only on imaginary displacement.
2. **Slide any loop.** For $k\ge2$ take $L(t)=\operatorname{tr}\prod_{j=1}^k P(x_j+t u)$ in fixed real direction u. The trace is continuous multilinear on these factors by the Hilbert–Schmidt bound. Thus L is entire of finite order and bounded on each horizontal line. On the real axis its modulus is constant by the pair law. If nonzero there, $L(t)\overline{L(\bar t)}$ is a nonzero constant everywhere by analytic continuation. Hence L has no zeros. [Hadamard factorization](bandtime-protocol.md) makes it the exponential of a polynomial. Its real-axis modulus forces all nonconstant coefficients to be imaginary. A degree above one would give unbounded modulus on at least one of the horizontal lines at imaginary parts $+1,-1$, from the leading term in the real part. So $L(t)=L(0)e^{i\lambda t}$ for some real $\lambda$.
3. **Why the rate is zero.** Here frequencies are continuous, so the finite argument about a discrete list does not suffice. Let the whole tuple of $x_j$ become complex near the coincident origin. There $L(0)\ne0$. For real tuples $L(t)=L(0)\exp(tL'(0)/L(0))$. For each fixed t the identity extends holomorphically in the tuple to that neighborhood, by applying the identity theorem one coordinate at a time. For every such complex tuple, L is bounded on the whole real t axis by step 1. Therefore the holomorphic function $L'(0)/L(0)$ has purely imaginary values throughout a complex open set. It is constant, and at coincidence its value is zero. By analyticity the loop identity extends to all real tuples, even those with vanishing products.
4. **Lift the shifts.** The [path rephasing argument](turnloops.md) uses only nonzero neighbor overlaps and invariant cycles. It identifies translated Gram vectors up to phases, giving an isometry on finite combinations, then a unitary on the closure since translation is onto. The projective unitary is unique by connectedness. To see continuity and remove phases on a line, the vectors $P(x)v/\|P(x)v\|$ give smooth local representatives near any point with nonzero numerator. Along $tu$ choose a global smooth lift with $\langle\psi,\dot\psi\rangle=0$ by integrating away the local phase derivatives. Fix each translating unitary to take $\psi(0)$ to $\psi(t)$. It then maps $\psi(s)$ to $\psi(s+t)$, since both are parallel lifts with the same initial vector. This fixes the group law even on the larger span by projective uniqueness. Continuous action on the base vector implies strong continuity on nearby rays by choosing representatives whose overlap with the base is positive. Continue along a finite chain of nonorthogonal neighbors to reach any ray, then use density. Stone's theorem gives the generator. Products along coordinate axes give a continuous projective action.

## Why a hard cutoff is stronger

Suppose the projection of the support of $\nu$ on u is in $[-B,B]$. The spectral probability of the base vector for the corresponding H has difference law equal to that projection, by the spectral theorem and Fourier uniqueness. Its support has diameter at most B because the difference of any two support points lies in the difference support. The same argument for **each ray in the family** gives compact spectral intervals of diameter at most B.

For clarity, common boundedness requires one more step. Take another coordinate translation $V(s)$. Its commutator with $U(t)=e^{-itH}$ is scalar by projective uniqueness. For fixed s, conjugation therefore changes H by a real scalar, additive and continuous in s by the continuous commutator character. The spectral support of $V(s)\psi(0)$ translates by that scalar. If its slope were nonzero, the base and translated supports would be disjoint for all sufficiently large s. Then $\langle\psi(0),V(s)\psi(0)\rangle$ vanishes on an interval, impossible since its squared modulus is analytic and one at zero. So the coordinate groups commute. Now every orbit vector has the same spectral support along u, and density gives bounded H on the entire span. The joint spectral theorem gives the formula for $\mu$. Conversely any such measure produces the specified kernel by multiplication on $L^2(\mu)$.

## Controls, experiment and meaning

* Uniform frequencies in $[-1,1]$ give $K(t)=(\sin t/t)^2$. A standard normal frequency gives $e^{-t^2}$. Uniform directions of unit wave number in the plane give $J_0(|h|)^2$. Independent quadrature refinements reproduce all three. In the [70C oscillator counterexample](clocklift.md) the logarithm of the signed moment is $(\cosh r+\cosh 2r-2)/4$. All exponential moments exist, but this grows faster than any polynomial. Analyticity alone fails.
* For $(x,y)$ use either two real coherent displacements or the single complex displacement $x+iy$. Both give $e^{-|h|^2}$. By the [oscillator overlap](cloudloop.md), the oriented square of side a has cyclic product $e^{-2a^2}$ or $e^{-2a^2+2ia^2}$. Translation preserves the latter phase too. Its nonzero value is compatible with projective translations. Commuting translations always give a real nonnegative product on a parallelogram, since opposite edges are conjugates in the translation gauge.
* At $a=.5$ the ideal imaginary contrast is .29079. In a four-input controlled cycle comparison use the imaginary quadrature, calibrated by known complex product states. Randomize misses to fair signs and keep all blocks. At .8 joint efficiency and .01 aggregate bias, reject zero imaginary part at 890 positive signs in 1,600 independent blocks. [Binomial bounds](bandtime-trials.csv) are below .000023 and .0000033. Check phase conventions by path reversal and inspect joint efficiency, reference drift, product preparation and analyzer leakage. A nonzero result challenges the commuting model under the specified readout. It does not imply noncommuting laboratory positions.
* [Code](bandtime.py), seed 70006. Independent quadrature to 128 nodes, oscillator number cutoffs to 18, tensor permutations at small cutoffs, 100 rotated and translated squares, random phase gauges and independent joint-frequency controls. The final algebra and quadrature checks meet $10^{-9}$. Count means use 50,000 simulated batches.

**Decision.** Band-limited match geometry allows a continuum of states governed by joint wave frequencies. This removes a dimensional obstacle to a spatial model of light. It does not select a dispersion relation, a propagation speed, a quantum of action or a detector event. The displacement comparison distinguishes a geometric phase from ordinary translations within standard physics.
