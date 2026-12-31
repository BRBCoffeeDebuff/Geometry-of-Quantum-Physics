# 70S · What a local curl explains

[Index](README.md) · [Prior work and test design](curlcontact-protocol.md) · [Program](curlcontact.py) · [Data](curlcontact-data.csv) · [Rank](curlcontact-rank.csv) · [Grid](curlcontact-grid.csv) · [Controls](curlcontact-controls.csv) · [Trials](curlcontact-trials.csv) · [Replay](README.md#replay)

**Faraday induction supplies part of what we had been assuming.** A magnetic response measures a spatial twist. In a source-free model the electric and magnetic contacts can each contribute one factor of wave number. This explains why the raw magnetic response shrinks so quickly at long wavelengths. It also explains why its normalized value can stay almost unchanged for a fixed observation time.

The derivation requires an explicit limit on the spatial derivatives in a local response. It leaves the overall calibration free. Even a perfect realization can contain two different propagation speeds.

![All magnetic changes become small at long wavelengths. A longitudinal massive mode changes the leading behavior after normalization](curlcontact.png)

## Assumptions and conventions

Take stationary translation-invariant real vector fields E and B in three dimensions. Let $C=i k\times$, a Hermitian curl symbol with $C^2=|k|^2I-kk^T$. Use the constraints
$$
 k^T E=k^T B=0,\qquad \dot B=-C E .
$$
Assume the field brackets are cone supported in space and time, with finite equal-time restrictions for the mixed bracket and first time derivatives of the self brackets. This is a condition on the actual contacts. Locality of an underlying theory need not guarantee such restrictions after arbitrary detector filtering.

For specificity in the quantum convention set $K(k)=\langle[E(k),B(-k)^T]\rangle/i$ at equal times, suppressing the translation delta. Assume this nonzero contact involves at most first spatial derivatives of a delta. For either field F take the even part in t of
$$
 i\,\partial_t\langle[F(t,k),F(0,-k)^T]\rangle
 =\text{response before taking the even part}.
$$
Write that even part as $G_F(t,k)=\int\cos(t\omega)dM_F(k,\omega)$ with finite positive matrix measures at nonnegative magnitudes, and $A_F=G_F(0,k)$. For a ground state, inserting intermediate states gives weights equal to the squared transition matrices times the transition angular frequency, summed over the two momentum signs with the reversed ordering transposed. Assume those sums exist. An analogous positive oscillator response can be imposed classically with Poisson brackets. This is additional physical structure beyond phase geometry. No assumption about the electric time derivative or a common dispersion is needed.

## The mixed bracket and the leading power

**One coefficient.** Each index of K is transverse, so $k^TK=Kk=0$. The constant coefficient vanishes. In the linear term $i T_{ij\ell} k_\ell$, contraction on either side forces antisymmetry between the contracted index and the third one. These swaps generate all permutations, so T is totally antisymmetric. In three dimensions this gives $K=a C$ for a real scalar a with the sign convention fixed by C. Faraday induction now gives
$$
 A_B=C K=a C^2,\qquad a>0
$$
by positivity and the nonzero contact. No rotational covariance had to be specified for K. The mixed bracket familiar from [field quantization](curlcontact-protocol.md) has been reduced to a single scale under a derivative-order restriction.

**Why the normalized uniform limit stays still.** The electric contact $A_E$ has point support in space at equal time and is thus polynomial in k. Its constant part vanishes by transversality. For each fixed vector w the scalar polynomial $w^\dagger A_E(k)w$ is nonnegative with a minimum at zero. Its linear part vanishes, so $A_E=O(|k|^2)$. On each transition Faraday gives the moment relation
$$
 \int \omega^2\,dM_B=C A_E C .
$$
Indeed for time dependence $e^{-i\omega t}$ one has $C E=i\omega B$. Squaring cancels the phase and summing gives the identity, with the same sign for the reversed contribution. For fixed time, in positive matrix order,
$$
 0\le A_B-G_B(t,k)\le \tfrac12 t^2 C A_E C=O(t^2|k|^4).
$$
Consequently $B_t=G_B/a$ satisfies the normalization and leading-term requirements of [70Q](fourrays.md). The result is about signed response measured via a reference. It does not make the projector $\Pi$ alone a local object. In particular one cannot replace response weights by an arbitrary power spectrum.

## Removing assumptions one at a time

* **Allow longitudinal electric motion.** With $r=|k|$ use $A_B=C^2$, $A_E=C^2+\mu^2I$ and one temporal frequency $\sqrt{r^2+\mu^2}$, the massive-vector weights in units c one. They obey $C A_E C=(r^2+\mu^2)C^2$. The transverse electric weight is $r^2+\mu^2$, with an additional longitudinal weight $\mu^2$ making the matrix polynomial. The normalized magnetic return tends to $\cos(\mu t)$ rather than one. These weights follow by taking three local massive oscillators for a vector potential, B its curl, and transverse E the negative time derivative. For the longitudinal electric part a mode of weight $\mu^2$ suffices (as in the Proca field). The self responses are polynomials multiplying the causal massive cosine. The longitudinal change does not affect the mixed curl. This violates the electric divergence constraint.
* **Remove the derivative restriction.** Apply the same local differential filter $1-\ell^2\nabla^2$ to each field. The equations and support persist, but K is multiplied by $(1+\ell^2r^2)^2$. The linear contact is a substantive assumption. [26B](../Fields/light.md) used a different premise about the generator, with Maxwell motion given.
* **Keep everything.** Superpose two independent source-free waves at speeds 1 and .5 with field coefficients $\sqrt{.6}$ and $\sqrt{.4}$ in units a one for each. Each can be built from a transverse vector oscillator with velocity $-E$ and curl B. The self contacts are $A_B=C^2$, $A_E=v^2 C^2$ for speed v and each mixed contact is C. They propagate locally by their two-sign wave equations. The combined front is one and the common bracket remains C, but the visible frequencies split. At wave number one the quarter-period return is $.4/\sqrt2$. This is why front speed, Faraday and both divergence conditions alone do not force saturation.

## Independent tests and calibration

[Program](curlcontact.py), seed 70019, uses 36 independent constant and linear coefficients. The contraction constraints on 12 generic vectors have rank 35. Held-out vectors check the remaining curl. Matrix exponential evolution of canonical oscillator pairs and the positive-frequency covariance calculation agree for magnetic returns. The oscillator check uses all three potential components before curling. The separate electric moment calculation uses the transverse or massive longitudinal completion above. Angular quadrature checks $E C^2=2r^2 I/3$ and algebra meets $10^{-9}$. Synthetic counting batches at two sizes satisfy five-standard-error checks.

In the [proposed test](curlcontact-protocol.md) prepare the magnetic spectral weights coherently and compare with a reference at wave number .1 and delay $\pi/2$. The normalized return predicts worst bright rates .785075 and .406866 for zero and unit rest frequency after gain .8 and absolute bias .01. Reject zero gap below 300 of 500 independent launches including misses. Exact false alarm and miss risks are below $3\times10^{-21}$ and $2.71\times10^{-18}$. The nominal magnetic weight is only .01, so verify absolute source response, polarization, timing and noise after normalization independently. The comparison is conditional on this demanding bias specification. Ordinary quantum and classical waves produce the same normalized figures. No laboratory data.

The argument moves two response assumptions into local laws and a contact restriction. Multiplying both fields by a constant rescales a by its square. The calculation supplies no universal action increment, and does not choose an outcome.
