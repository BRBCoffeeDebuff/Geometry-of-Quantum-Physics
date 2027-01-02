# 70A · When intensity symmetry forces phase symmetry

[Index](README.md) · [Prior work and test design](turnloops-protocol.md) · [Program](turnloops.py) · [Data](turnloops-data.csv) · [Curvature](turnloops-small.csv) · [Rotations](turnloops-rotations.csv) · [Trials](turnloops-trials.csv) · [Replay](README.md#replay)

**Does the orientation of a triangle matter?** Move three beam directions together without changing the angles between them. Suppose every pair of complete output states still matches just as well in an intensity test. Could the phase around the triangle change?

For a continuous family of pure responses with **finitely many independent amplitudes**, exact agreement for all pairs forbids that change. We can deduce a rotation law for the amplitudes without assuming one. For the hidden [reversal response](fivesky.md) this forces at least five dimensions even with no fixed dipoles. It still permits different predictions. At right angles the simplest allowed response gives a match probability of $1/16$. A seven-dimensional one gives $1/4$.

![The allowed angular laws differ despite a common twist. Turning a fixed right angle exposes responses with a preferred orientation](turnloops.png)

## Why the phases must follow

Let $P(n)$ be a continuous rank-one orthogonal projector in a finite-dimensional complex space, indexed by the unit sphere. Only the span of its ranges matters. Assume $\operatorname{tr}P(n)P(m)$ depends only on $n\cdot m$. This concerns **complete normalized states**, possibly inaccessible. It makes no assumption about a particular phase choice, gains, generators or the size of the span. The following argument uses [standard results](turnloops-protocol.md) about compact groups and cyclic products. The family can be a small subset of projective space, so applying Wigner's theorem to the full space would leave a gap.

1. On the real span of the projectors the rule $P(n)\mapsto P(Rn)$ defines a continuous orthogonal representation of rotations. Indeed every squared norm of a real linear combination is preserved by the pair hypothesis, including zero. Continuity follows by choosing a finite basis. As a finite-dimensional continuous Lie group representation it is analytic. The sphere is a rotation orbit, hence P is real analytic by using local analytic rotation sections.
2. Fix a rotation axis. Each entry of $P(R_t n)$ is a finite Fourier sum in the angle t, by diagonalizing this circle action over the complex numbers. For any fixed length k, so is
$$
L(t)=\operatorname{tr}P(R_t n_1)\cdots P(R_t n_k).
$$
Its modulus squared is the product of successive pair probabilities, with the last point joined to the first. Thus its modulus is constant. A finite Fourier sum of constant modulus has at most one nonzero coefficient. Otherwise the outermost frequency difference in its squared modulus would have a nonzero coefficient.
3. At coincident points $L=1$. On an open neighborhood the constant coefficient stays nonzero, so every other coefficient vanishes. These coefficients are analytic functions of the entire tuple by step 1 and the fixed finite spectrum. They therefore vanish everywhere on the connected product of spheres. This deals also with loops crossing overlap zeros. Every cyclic product is rotation invariant, including its phase whenever nonzero.
4. Choose representatives of the rays before and after rotation. For each nonzero overlap take the ratio of the new overlap to the old one. The ratios have modulus one and multiply to one around any cycle by step 3. Nonorthogonal neighbors connect the whole sphere by subdividing paths. Starting at a base point, multiply ratios along a path to each vertex. This gives path-independent phases. Rephase the new representatives to cancel the ratios. All complex Gram entries now agree, zeros included. Identical Gram matrices induce a unitary on the span by linearity. Two choices differ only by a common phase, since nonorthogonal eigenvectors of a unitary have the same eigenvalue.
5. This gives a homomorphism into the projective unitary group. It is continuous by compactness and uniqueness of the projective limit along any convergent sequence of rotations. Pull it back to simply connected $SU(2)$ and lift through the covering $SU(d)\to PU(d)$, taking the identity to itself. Uniqueness of lifts makes this a representation. A one-dimensional span is trivial.

The finite Fourier step is the restrictive one. A general function of constant modulus can have many frequencies.

## Which representations survive the twist?

At the north pole a unit vector on the ray must have a single magnetic number m since axial rotations preserve that ray. In the convention $U_z(t)=e^{-itJ_z}$ the northern gauge is $e^{im\phi}U_z(\phi)U_y(\theta)v_0$. Its connection $i\langle v,dv\rangle=m(\cos\theta-1)d\phi$ follows by rotation of the generators and zero transverse expectation in a weight state. The Chern number is $-2m$. The nonvanishing hidden reversal line has number $-4$, hence $m=2$. The sign is fixed here by the input helicity. Conjugation leaves every pair probability unchanged and reverses the sign.

In each spin j sector the weight space contributes a fixed vector of multiplicities. Only one combination of those copies occurs in the orbit. Thus, up to a fixed isometry, every possibility has form
$$
v(n)=\bigoplus_{j\ge2}\sqrt{a_j}\,|j,2;n\rangle,\qquad \sum a_j=1,\quad a_j\ge0
$$
with finite support and the same local rotation section in every term. Orthogonality of inequivalent representations or the group average projects out each occupied spin. Its full $2j+1$ dimensions occur. No pointwise electric law entered.

**Predictions.** Put $z=n\cdot n'$. The real signed overlap in the shortest-rotation convention is
$$
F(z)=\sum a_j\left(\frac{1+z}{2}\right)^2 P_{j-2}^{(0,4)}(z),
$$
by the standard diagonal Wigner rotation matrix formula, where the final P is a Jacobi polynomial. The shortest rotation has zero connection along that meridian in the rotated frame. For three nonantipodal points the cyclic product is $e^{2i\Omega}\prod F(z_{\rm edge})$ for oriented spherical area $\Omega$, by integrating the connection with the overlap-product sign. Real negative factors add half turns. At zeros use the product itself. The full pair law $F^2$ fixes the polynomial F since $F(1)=1$. Thus with the winding fixed it fixes the phase prediction. Merely assuming isotropy leaves the weights undetermined.

A uniform average of the projectors has blocks $a_j I/(2j+1)$ by rotation invariance, so two independent uniform directions have mean squared match
$$
M=\sum_j a_j^2/(2j+1)\le 1/5.
$$
Only spin two alone reaches $1/5$. This is also the unique minimum dimension case. For $a_2\le.95$, convexity gives $M\le\max_{t=0,.95}[t^2/5+(1-t)^2/7]=.180857143$ to the shown precision. This is a way to test the simplest response without postulating minimization. If rotations on the response space are merely inferred transformations, their generator is dimensionless. Identifying it with a torque on a particular component and choosing an action scale both need physics beyond the overlap law.

## Attempts to break the argument

The [code](turnloops.py) rotates weight vectors by independent matrix exponentials. Random rotations, arbitrary output isometries, phase choices, conjugation and five response families reproduce the three-edge rule within $1.3\times10^{-15}$ over 800 triangles. A spin-three overlap vanishes at $z=2/3$. Loop phases divided by area give two on shrinking triangles. Sixteen- and 32-node integration agree with the analytic purity within $10^{-9}$.

A two-component normalization with the right winding fails pair isotropy. A smooth phase distortion of only one component vanishes on all six coordinate directions yet spoils generic right-angle matches. Discrete checks cannot certify the continuum premise. The [sample comparisons](turnloops-rotations.csv) are diagnostics.

**Experimental reach.** A programmable analogue can expose the whole response and apply one matched filter. Choose each direction independently and uniformly. Calibrate the filter against orthogonal standards, gains across directions, phase mixing and losses. At total efficiency .8 the null match probability is at most .144686 versus .16 for spin two. Keep every miss. The [initial design](turnloops-protocol.md) failed its .001 error target, with .00120019 miss risk including .002 aggregate bias. The [amended design](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3ae150412366d7858eaca993a0b2e542aef91d4d) uses fresh data only. Reject at 22,875 matches in 150,000 independent launches. Exact false rejection and miss bounds are $1.25\times10^{-10}$ and $2.17\times10^{-9}$. Seed 70001. The batch diagnostic initially reused the old threshold for its rejection column. It was corrected and cross-checked against the binomial probabilities before saving.

**Decision.** Pair symmetry can do the work of an assumed unitary rotation action on this finite family. Exact symmetry, the complex pure-state overlap rule and finite span are substantial premises. The result concerns geometry in response space. It supplies neither a route through spacetime nor a rule choosing an individual detector.
