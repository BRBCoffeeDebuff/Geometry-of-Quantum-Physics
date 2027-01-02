# 69T · One right angle with the sign retained

[Index](README.md) · [Prior work and test design](rightsign-protocol.md) · [Program](rightsign.py) · [Data](rightsign-data.csv) · [Mixtures](rightsign-mix.csv) · [Rotations](rightsign-angles.csv) · [Bias](rightsign-bias.csv) · [Trials](rightsign-trials.csv) · [Replay](README.md#replay)

**A right-angle turn has a sign that intensity alone misses.** Two receivers can each pass one quarter of the signal through a filter matched at 90°. One returns an amplitude of +½ and the other −½. Recombine the alternatives instead. With 80% total detection efficiency, that difference means **60% versus 20%** of launches reach the bright output.

Rotate the whole right-angle arrangement at random between launches. Under the assumptions below the largest possible mean signed overlap is +½. Achieving that maximum selects precisely the [three-component response](slowbend.md), with no minimization premise and no requirement that the receiver itself be symmetric. The nearest competing angular sector has mean +⅜.

![The first two angular sectors have identical squared right-angle overlaps and opposite signs. The fourth is the closest competitor in signed overlap](rightsign.png)

## What has to be coherent

Fix one circular handedness, frequency and reference point. Let R be an oriented orthonormal frame, with its third axis the beam direction. The first two axes set the incident phase. The complete unit response $v(R)$, after any independently calibrated positive gain equalization, satisfies

$$
v(RR_z(\phi))=e^{-i\phi}v(R).
$$

This follows from linearity on the incident circular field and the convention in [69Q](skyturn.md). Use the conjugate convention for the other helicity. Additional phases depending on direction belong in v. This is stronger information than a collection of output rays. Random untracked phases destroy the comparison.

Prepare two coherent paths with frames R and $RR_y(\beta)$, retaining the separate path labels until the final mixer. The latter frame is carried along the shorter great circle. Use the same receiver law in both paths, including every hidden response, and equalize ordinary propagation phases. Measure the plus port of the path mixer unconditionally. For uniform rotations R define
$$
K(\beta)=\mathbb E_R\operatorname{Re}\langle v(R),v(RR_y(\beta))\rangle.
$$
With total efficiency G the plus rate is $G(1+K)/2$. This is a controlled comparison with two coherent arms. It does not grant an arbitrary many-to-one lossless map of different directions to the same mode. Classical waves yield the same normalized mean power. Quantum single-excitation readout supplies the binomial sampling model.

## Decomposing the angle dependence

First suppose rotations act by a single unitary representation on the receiver, $v(R)=U(R)v(I)$. Rotations about z force magnetic index 1. Angular momentum j can be any integer at least one, so symmetry alone does **not** select $j=1$. By the orthogonal decomposition into rotation representations,
$$
K(\beta)=\sum_{j\ge1}p_j d^j_{11}(\beta),\qquad p_j\ge0,\qquad \sum_j p_j=1,
$$
where $d^j_{11}$ is the diagonal matrix element of a rotation about y. The weights are squared norms.

Now drop covariance. Regard $f:R\mapsto v(R)$ as a unit vector in the space of square-integrable functions of frames with normalized Haar measure, including the output coordinates. Right translation $U(S)f(R)=f(RS)$ is unitary. It has the same z character on f. The same argument gives the expansion, now for the orientation average. These are the [standard rotation harmonics](rightsign-protocol.md). In particular, $p_1$ is the mean squared norm of the projection onto functions $R\mapsto A u(R)$ for a **fixed** linear A, with $u(R)=R(1,i,0)^T/\sqrt2$. Indeed the three spin-one matrix entries with the specified right character are exactly the components of u. Thus $1-p_1$ is the least mean squared amplitude error of such a fit. It is not a fraction of clicks assigned to a hidden cause.

## The gap at one angle

Use the polynomial model of spin j, the symmetric power of $2j$ two-component factors. Index 1 has $j+1$ up and $j-1$ down. At $\pi/2$ the two factors rotate into $(1+t)/\sqrt2$ and $(t-1)/\sqrt2$ in a polynomial coordinate t. The diagonal coefficient uses the same basis normalization on both sides, hence
$$
d^j_{11}(\pi/2)=2^{-j}[t^{j-1}]\, (t^2-1)^{j-1}(1+t)^2.
$$
For $B_k={2k\choose k}/4^k$ this is $(-1)^k B_k$ for $j=2k$ and $(-1)^k B_k/(2k+2)$ for $j=2k+1$. Since $B_{k+1}/B_k=(2k+1)/(2k+2)$, the largest entry is $1/2$ at $j=1$ and the largest outside it is $3/8$ at $j=4$. Consequently

$$
1-p_1\le 8\,[1/2-K(\pi/2)].
$$

The factor eight is sharp. Put the spin-one and spin-four responses into orthogonal outputs with amplitudes $\sqrt{1-\epsilon}$ and $\sqrt\epsilon$. Every input still has unit norm. For example at $K=.49$ at most 8% of the squared response lies outside the first sector.

At exact equality $K=.5$ we have $v(R)=A u(R)$ almost everywhere, hence everywhere for continuous v. Unit norm for every direction implies $A^\dagger A=I$ by the [twelve-direction inversion](skyport.md). This proves the ordinary response up to an output isometry. For an imperfect score the stated bound is a mean error to a **linear** fit. It is not pointwise control or a bound on the fastest angular variation. If raw gains vary and one normalizes only the global mean, equality permits a nonscalar $A^\dagger A$.

## What failed and how to test it

* [An intensity-only match](rightsign-data.csv) fails at $j=2$. The amplitude changes sign. Measuring just one fixed orientation without symmetry fails too. A direction-dependent phase can be zero on the tested pair and change elsewhere. A smooth phase can likewise evade any prescribed finite grid unless regularity is controlled.
* [A direction-dependent phase](rightsign-angles.csv) $e^{ib n_z}$ on the ordinary vector leaves all ray matches intact but gives $K=.5\,\sin(\sqrt2 b)/(\sqrt2 b)$. The difference of two perpendicular directions has length $\sqrt2$ and isotropic orientation. Direct random frames on 100,000 pairs agree within five standard errors. Separate quadrature computes $p_1=3\|\int e^{ib n_z}u u^\dagger\,dn\|_{\rm F}^2$ with normalized area measure. This follows from $\int uu^\dagger\,dn=I/3$.
* [Direct generator exponentials](rightsign-data.csv) agree with the polynomial coefficients and Jacobi formula to $10^{-9}$ through selected orders up to 150. [Mixtures](rightsign-mix.csv) attain the bound. Seed 69020. No numerical cutoff is needed in the proof.
* [Angle bias](rightsign-bias.csv) can overwhelm the signal. A sufficient error allocation with a trusted cutoff J is $0.4(J|\delta\beta|+|\delta\phi|)$ for angle and phase together, by the generator norm and the chord bound. Add efficiency and orientation errors, including departure from uniform sampling. Without a cutoff or equivalent sensitivity calibration a bound on the setting error alone cannot simply be treated as the same bound on the probabilities.

The [registered comparison](rightsign-trials.csv) tests $1-p_1\ge.20$. At efficiency .8 the null gives at most .59 bright rate and the ordinary alternative .60. Reject at 178,500 or more bright reports from 300,000 independent uniform orientations with one fresh launch each. All losses and dark-port records count as nonbright. Allow .0015 total absolute bias. Worst null and alternative error probabilities are respectively .0000482 and .0000460 or smaller by binomial tails. Simulated means from 50,000 batches agree within five sampling standard errors. Without the stated calibration there is no such guarantee.

**Decision.** Keep the phase-sensitive comparison. Rotating the experiment in software after observing a fixed set of directions is insufficient. Exact saturation recovers angular geometry by measurement in place of the least-change postulate. This still assumes the circular input, coherent control and ordinary interference. No action scale or individual event follows. Averaging over separations as well may simplify the test.
