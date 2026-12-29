# 37U · What do changes at every time cut measure?

29 December 2026 UTC · [Source 72d465f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/72d465f1f5d800baad86c19b91a0fdb747e76a05) · [Single cut](seam.md) · [Spectral continuation](turning.md)

## Question before calculation

Use real changes of the reflected response under opening a gap. Integrate over all locations of that gap for (i) odd, (ii) centered even and (iii) past-only differences. Test whether these operations give the [least boundary action](../ActionScale/boundary-proof.md) and the full signed pairing, without a complex continuation. Does a causal implementation reach the [sharp safe cumulative action](../ActionScale/credit-proof.md) at each deadline?

## Prior work and scope

* The spectral calculus already gives the relevant family of scale integrals. [Bonito et al., Eq. 1.11](https://arxiv.org/pdf/1707.01566#page=3) represent an inverse fractional power by resolvents. Use $s=1/2$, the full-line spectral measure and the differentiated input, taking care at zero. [Continuous wavelets, Eqs. 3–4](https://arxiv.org/pdf/0811.4440#page=2) integrate scaled squares of functions of a positive operator. [33Z](../ActionScale/bend-proof.md) used a different isometry with the same affine covariance.
* [Diffusive representation, Eqs. 14–17](https://arxiv.org/pdf/1207.0292#page=7) decomposes a shifted fractional response into exponential memories. See its earlier references 9, 17, 18 and 35 and later [Lombard & Matignon, Eqs. 2.12–2.18 and App. B](https://arxiv.org/pdf/1602.07205#page=5). A coherent sum of memories followed by squaring and a sum of their squares are distinct. [33H](../ActionScale/credit-proof.md) fixes the best possible deadline value with arbitrary extensions.
* [37T](turning-protocol.md) records the current pairing, [37S](seam-proof.md) the sign of the reflection. Treat general fractional filters, wavelet formulas, the target phase and optical comparison as existing work. Residual question is the **normalization, orientation and timing of this particular cut procedure**. Locations refer to arXiv versions. Searches covered older and later wavelets, extension theorems, fractional circuits, acoustics and reflected Sobolev forms. Limited access to some abstracts and excerpts. No priority claim.

## Fixed tests

1. Work in the units and Fourier convention of 37S. Differentiate with respect to the total inserted gap. Include tails and dimensions. Fix odd and even scales by unit slope of recovered cost against reference action, then test their equally weighted complex combination against $B-i\sigma$ with $\sigma(f,g)=\int f g'$. Try reversing orientation and removing the centering. Check a Gaussian primitive of width one and its odd partner $t\exp(-t^2/2)$, zero, equality, finite rate interval, a held-out change of width or frequency. Require exact identities to $10^{-9}$, with truncation tested separately. Compare with a direct real-space integral or time evolution.
2. Input for causal test is $v=+1$ for one time unit then $-1$ for one then zero. Compare at the end of the second interval. Also check earlier and later deadlines, full action, and a changed duration. Compare independent integrations and refine rate and time separately.
3. A conventional field computer with the specified filters can implement either score. Ordinary calibrated coherent blank probability for the complete mode is $e^{-\mathcal A/a}$. It alone specifies no intermediate detector. For an engineered comparison only, fix $a$ by independent full-pulse calibration to the reference action. Map each causal score to a cumulative Poisson mean by division by $a$. Primary is the fraction with zero events through time two, independent launches, midpoint decision, combined absolute probability bias at most .001 under either law, .01 tail risk. If indistinguishable, keep that failure. All other checks diagnostic. Account for latency, finite memory, bandwidth and incomplete trials.

## Search ledger

~~~text
n9367  fractional Sobolev H1/2 norm square function exponential differences continuous wavelet centered second differences half Laplacian integral over scales
n9368  heat kernel resolvent square function |D| half derivative difference quotients exponential convolution semigroup Balakrishnan Sobolev energy approximation
n9369  diffusive representation fractional integral order half continuum first order exponential filter passivity energy norms causal dissipation representation
n9370  site:arxiv.org fractional Laplacian resolvent quadratic form integral H^s norm extension sharp Balakrishnan formula k2/(k2+lambda2) square functions
n9371  site:arxiv.org diffusive representation fractional integrator half order energy passivity exponential storage measure real time filter bank
n9372  site:arxiv.org Calderon formula wavelet generalized exponential smoothing kernel Sobolev norm phase space Hilbert transform even odd pair analytic wavelets
n9373  site:arxiv.org H^{1/2} norm via reflected differences half space Dirichlet form Hardy inequality Hankel kernel trace identities exponential
n9374  'fractional derivative' 'energy' diffusive representation first order low pass frequencies half order constant phase element dissipative RC ladder
n9375  site:arxiv.org Sobolev norm square function wavelet transform characterization Besov spaces integrals exponential kernel resolvent
n9376  site:arxiv.org 'Balakrishnan formula' positive self adjoint operator resolvent fractional powers sin pi s formula Bonito Pasciak
n9377  site:arxiv.org diffusive representations Lombard Mercier arxiv half order derivatives acoustic waves tubes memory variables extension 1207.0292 references
n9378  site:arxiv.org reflected pulses reconstruction Hankel Sobolev energy reflection positivity Laplace differences Calderon reproducing formula translations phase wavelet
~~~
