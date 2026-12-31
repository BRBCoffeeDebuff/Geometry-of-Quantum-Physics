# 42V · Discrete scaling, one filter and a spectral classification

[Guide](doubler.md) · [Sources](doubler-protocol.md) · [Checks](doubler-check.md)

## 1. The law and what it allows

Take a centered stationary real random linear field on Schwartz tests, continuous into $L^2$ of probability. Assume the characteristic functional $\Phi$ is invariant under $D_2h(t)=h(t/2)$ and a single $R_c$ as in [42U §1](onefilter-proof.md). Assume the same distant clustering of exponential readings. **No covariance formula is prescribed.**

Then the process is Gaussian. Its variance is
$$
 V(h)=\int |\widehat h(\omega)|^2\,d\nu(\omega)
$$
where $\nu$ is an even positive tempered measure with $\nu(2B)=4\nu(B)$ and with the Fourier transform of each localization $|\widehat h|^2\nu$ vanishing at infinity. Conversely each such measure gives a law of this type. Include the trivial zero field. No absolute continuity assumption is necessary.

Indeed the stationary continuous form gives this measure by the [33Y spectral argument](../ActionScale/boost-proof.md). Scaling the tests gives the measure identity and excludes a zero atom. Clustering of bounded exponentials for all real multiples implies convergence in distribution of $(Y(h),Y(T_bh))$ to independent copies. Pass to covariance by truncation. The errors are uniformly small by Cauchy–Schwarz and the common square-integrable marginals. Thus the transform of $|\widehat h|^2\nu$ tends to zero. It follows that the measure is atomless. For instance, average the transform against a matching exponential on $[-B,B]$ and let $B\to\infty$ to isolate any atom by bounded convergence. One Schwartz Gaussian with nowhere vanishing transform suffices for this exclusion. For the Gaussian converse, polarization and translation of tests give decay of cross terms. Explicitly, a finite measure with decaying transform retains that property on multiplying by any integrable density, by approximation in $L^1$ by linear combinations of exponentials. These are dense by uniqueness of Fourier transforms and duality. Apply to a fixed nowhere vanishing Gaussian test and use Cauchy–Schwarz for the desired cross density.

## 2. A discrete set of rates suffices

Schwartz Fourier transforms are dense in $L^2(d\nu)$, using conjugate symmetry for real tests. All operators extend to isometries there. The inverse scaling is a symmetry, and conjugation yields $R_d$ at every $d=2^k c$ for integer $k$. Work on a compact positive frequency interval $K$ bounded away from zero, with negative frequencies reflected as before. The phase is
$$
 \theta_d(\omega)=-2\arctan(\omega/d)
 =\sum_{j\ge0}\frac{-2(-1)^j}{2j+1}(\omega/d)^{2j+1}
$$
for $d>\max K$.

By induction suppose all rotations by arbitrary real multiples of the odd powers below $p$ are symmetries on this interval. Subtract the known lower terms of $\theta_d$ by composition. The remaining rotation has phase $b_p\omega^p/d^p+O_K(d^{-p-2})$ with nonzero $b_p$. Raise it to the nearest integer to $t d^p/b_p$. The phase tends uniformly to $t\omega^p$ as $k\to\infty$. Negative powers are justified by statistical invariance of an invertible map. For $p=1$ no subtraction is needed. This proves the induction. Odd polynomials are dense on $K$ by approximating $F(\sqrt{x})/\sqrt{x}$ on $K^2=\{\omega^2:\omega\in K\}$.

The rest of [42U §§3–4](onefilter-proof.md) uses only atomless variance, continuity in the variance norm and the resulting phase freedom. In particular sharp changes between bands can be approximated because the finitely many interval endpoints have zero mass. Independence of bands, positivity of $\Phi$ by fine partition and the circle mean argument force the Gaussian law with variance $V$. Exhaust the positive half-line. Neither the integer rate ratio nor a broadband physical cascade is needed for the abstract induction. Any single fixed stretch factor larger than one supplies an unbounded sequence of rates.

## 3. Where the harmonic filling enters

On the positive half-line write $x=\log(\omega/\omega_*)$ with an arbitrary reference angular frequency. The pushforward of $\omega^{-2}d\nu(\omega)$ is periodic under $x\mapsto x+\log 2$. The full class includes measures described this way subject to the Fourier decay above. In the absolutely continuous case
$$
 d\nu(\omega)=|\omega|\,w(\log(|\omega|/\omega_*))\,d\omega/(2\pi),
 \qquad w(x+\log2)=w(x).
$$
Any nonnegative periodic integrable weight on one period works. The Riemann–Lebesgue lemma gives the required decay. For instance $w=1+.3\cos(2\pi x/\log2)$ works and every phase-only response leaves this Gaussian field invariant. Thus the filter premise, even strengthened to all such responses, cannot by itself fix the spectrum. Replacing the dispersive filter with a pure delay permits the non-Gaussian [time pairs](chords-proof.md). Without clustering, a hidden fixed random gain again defeats the theorem.

Adding $D_3$ gives another period $\log 3$. Their ratio is irrational by prime factorization, so the logarithmic measure is translation invariant by density and continuity against compactly supported tests. It must be a constant multiple of Lebesgue measure. As in [33Y](../ActionScale/boost-proof.md), $V=\gamma A$ follows. This identification by symmetries leaves $\gamma$ undetermined. The [usual harmonic bulk](../ActionScale/boundary-proof.md) then supplies an efficient computation of the norm. For a guided signal a change of clock units alone does not physically stretch a source. These are candidate laws of preparation under real changes of scale.
