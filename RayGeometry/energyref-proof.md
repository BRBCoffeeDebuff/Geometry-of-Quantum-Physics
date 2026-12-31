# 34O · A spectral obstruction to recognizing a translated wave

[Reader explanation](energyref.md) · [Screening and protocol](energyref-protocol.md) · [Simulation](energyref.py)

## 1. Total energy as the conditioning variable

Let $X$ be the nonnegative signal energy in units of a fixed action, $Y$ the independent reference energy in the same units. Write their laws as $\mu,\rho$. All spectra and degeneracies are allowed. The initial vector is a product of **pure** states with a known relative phase convention. The alternative applies $e^{-itH_S}$ to the signal alone. Set $Z=X+Y$, $g(x)=e^{-itx}$ and $k=\mathbb E g(X)$. The accessible acceptance effect commutes with every spectral projection of $H_S+H_R$. Assume arbitrary such effects are allowed to compute an optimum. Every more restricted receiver satisfies its lower bound.

Work in the two cyclic spectral representations generated from the prepared states. Their tensor product identifies the original with the function 1 on $L^2(\mu\times\rho)$ and the alternative with $g(X)$. The smallest closed subspace containing the original and reducing total energy is precisely the functions of $Z$, by the spectral theorem. If an effect accepts the original with certainty, it is the identity there by positivity and commutation. Projection onto this subspace is itself allowed. Thus the smallest false acceptance probability is
$$
P(\rho)=\mathbb E\,|\mathbb E[g(X)\mid Z]|^2
       =|k|^2+\operatorname{Var}(\mathbb E[g(X)\mid Z]) . \tag{1}
$$
Complex variance means mean squared modulus about the mean. No average against a uniform probability on all real time shifts exists or is needed. The formula is valid for mixtures as a **lower bound** by purifying an independent reference using an extra zero-energy memory. This cannot reduce the set of possible tests. The optimal conditional projection is not asserted to be easy to implement.

If the receiver may reject the original with probability $\delta$, any such effect must still have shifted acceptance at least
$$
(\sqrt{P(\rho)}-\sqrt\delta)_+^2. \tag{2}
$$
Decompose both vectors over total energy. They have identical sector norms. For normalized fibers $u,v$, the estimate $|\langle u,v\rangle|\le\sqrt{\langle v,Mv\rangle}+\sqrt{\langle u,(I-M)u\rangle}$ follows by splitting the identity and applying Cauchy–Schwarz to each positive term. Take $L^2$ norms over $Z$ as in [34N](reference-proof.md).

## 2. A sharp floor for singular reference measures

Suppose $\mu=p\delta_0+f(x)dx$ with $0<p<1$ and no further singular part. If $\rho$ is singular relative to Lebesgue measure, let $S$ be a measurable null set carrying $\rho$. This includes discrete and singular continuous laws. When $X=0$, $Z\in S$ almost surely. When $X>0$, $Z$ has an absolutely continuous law because convolution with a density is absolutely continuous. Thus $\{X=0\}$ is determined by $Z$ up to null sets. Projecting onto just this binary event and its complement yields
$$
P(\rho)\ge p+\frac{|k-p|^2}{1-p}
= |k|^2+\frac{p|1-k|^2}{1-p} . \tag{3}
$$
This is information unavoidably retained about whether the signal was vacuum. More information in $Z$ can only increase (1). If the initial signal were already separately dephased between these components, (3) would apply even with an unrestricted external clock.

**Sharpness as an infimum.** Fix width $W$ and approximate a uniform reference on $[0,W]$ by equal masses at $jW/m$, $0\le j\le m$. The atom's contribution remains $p$. On the positive part, let $h_m$ and $a_m$ be the convolutions of $f$ and $g f$ with this discrete law. The excess term from this part uses $\int |a_m|^2/h_m$, zero at empty points. Both convolutions converge in $L^1$ to the uniform-reference versions by norm continuity of translations of $L^1$ functions and Riemann sums. The integrals converge too. On $|a|\le h$ the function $|a|^2/h$ has change bounded by $2|\Delta a|+|\Delta h|$, by differentiation on segments and extension at zero.

Now let $W$ grow. For a uniform random $Y_W$ on $[0,W]$, the total variation distance between its law and that of $Y_W+x$ is $\min(1,|x|/W)$. The joint law of $(X,X+Y_W)$ approaches the product of $\mu$ and the law of $Y_W$ in variation by dominated convergence, even with atoms. Thus the conditional average of $g$ approaches its ordinary mean in the integrated squared sense. Explicitly the variation norm of the signed measure $\int(g(x)-k)\Pr(Y_W+x\in dz)\mu(dx)$ is at most $4\mathbb E\min(1,X/W)$ by subtracting the unshifted law. Its density relative to the total law is bounded by 2, so its squared integral tends to zero. For the positive part use $\mu$ conditioned on $X>0$. This proves (3) is approached by **finite discrete** laws in a suitable sequence. With an actual continuous uniform reference the same argument applied to the entire signal gives the unrestricted infimum $|k|^2$. The two limits differ despite weak convergence of the reference energy laws.

## 3. A bound with known finite widths

Let $S$ have Lebesgue measure at most $d$ and $\rho(S)\ge1-\epsilon$. Assume $0\le f\le M$. Then
$$
q=\Pr(Z\in S)=p\rho(S)+b,\qquad 0\le b\le Md .
$$
The bound follows by integrating $f$ over $S-y$ and then averaging over the reference. The projection of $g(X)-k$ on the centered indicator of $Z\in S$ gives
$$
P\ge |k|^2+
\frac{\big[p(1-\epsilon)|1-k|-(1+|k|)Md\big]_+^2}
{q_*(1-q_*)},\qquad
q_*=\min(1/2,p+Md) . \tag{4}
$$
Indeed the vacuum contributes $p\rho(S)(1-k)$ to this covariance and the rest contributes at most $(1+|k|)Md$ in modulus. The denominator bounds $q(1-q)$ from above. Use the trivial bound if the indicator is constant. At $d=0,\epsilon=0$ use $q=p$ directly, in particular if $p>1/2$.

For the [unit pulse](budget-proof.md) the law is compound Poisson with count mean one and individual gamma energies of shape 2 and rate 2. Thus
$$
p=e^{-1},\qquad
f(x)=e^{-1}\sum_{j\ge1}\frac{2^{2j}x^{2j-1}e^{-2x}}{j!(2j-1)!},\qquad
k(t)=\exp[-1+4/(2+it)^2].
$$
The individual density has maximum $2/e$. Convolution with a probability does not increase its supremum. Hence $M=(1-p)2/e$ suffices. At unit delay $|k|^2=.35345468$, (3) gives .58608815, and (2) at .001 gives .53866964. For $d=.01,\epsilon=.01$ the corresponding conservative [width bounds](energyref-width.csv) are .56590588 and .51932833. The concentration is on the **entire** active reference in the experiment. A clock driven by another field is not a closed discrete reference.

## 4. Numerical and broken controls

For uniform $[0,W]$ the original total density is $\mu([z-W,z])/W$, with cross density given by the same window integral of $g\,d\mu$. Integrate the squared cross modulus divided by the original density. The [quadrature](energyref-grid.csv) uses finite gamma series for these window integrals and splits at $z=W$ to retain the atom. The [independent check](energyref-check.csv) integrates the continuous density directly at each moving window and uses adaptive outer quadrature. At 96 inner nodes all four values agree with the analytic-window quadrature to better than $10^{-6}$. At zero delay they reduce to one. The [window table](energyref-window.csv) is a diagnostic on the first interval only.

For the comb, separate the exact atom contribution and sum shifted densities by cumulative addition in cells between the teeth. In the first check eight nodes per cell missed the $10^{-8}$ refinement target at unit spacing (about $2.64\cdot10^{-7}$ at width two). The [table](energyref-data.csv) retains this error and compares 16 and 32 nodes. Spacing is varied separately. Mixture truncation above count 17 loses less than $7\cdot10^{-17}$. Signals above energy 32 have probability at most $\exp(3-32)$ by Markov at exponent one. A tail of mass $a$ perturbs the acceptance integral by at most $3a$ by the same segment bound as in §2. The small denominator guard at $10^{-14}$ and floating point cancellation are numerical approximations. Cross checks, not interval certification, support the stated precision.

The [deliberately coarsened control](energyref-bin.csv) conditions on a binned total instead of exact $Z$. This permits arbitrary off-diagonal couplings inside each bin. Equation (1) can only decrease by conditional projection. At width 32 and spacing $1/16$, one bin per spacing gives .382771, compared with .604074 under exact conservation. As bin width shrinks for a fixed comb the finer dyadic partitions generate the exact total sigma algebra and the conditional means converge in $L^2$. If instead the spacing shrinks with a single bin per spacing, this operation also bins the *signal* and mixes its vacuum with positive-energy amplitudes in many totals. An instrument that respects the exact symmetry but reports rounded readings cannot use these extra operations.

## 5. One proposed rejection rule

Allow .005 risk for the original error bound and .005 for the lower tail on shifted launches. Zero failures on $n_0=\lceil\log(.005)/\log(.999)\rceil$ independent originals gives an exact upper rejection limit of at most .001, assuming correct classification or conservative failure counting. Then (2) is the population floor. On $n_1=\lceil\log(200)/(2\cdot .015^2)\rceil$ independent shifted trials subtract .015 for sampling and .005 for calibrated adverse bias. Use the unrounded [table](energyref-test.csv). Both populations must use the same device and timing resources. The bound is conditional on independently verified physical limits including the pulse law and clock spectra. If calibrations are statistical, include them in the simultaneous coverage calculation. A failed assumption about timing or a source-receiver correlation can mimic a violation. These tests constrain a receiver implementation inside quantum mechanics.
